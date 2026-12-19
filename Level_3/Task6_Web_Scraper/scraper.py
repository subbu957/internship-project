from datetime import datetime
import time
from urllib.parse import urljoin, urlparse
from urllib.robotparser import RobotFileParser

from bs4 import BeautifulSoup
import pandas as pd
import requests

REQUEST_TIMEOUT = 10
RATE_LIMIT_SECONDS = 1.0
USER_AGENT = "InteractiveWebsiteDataScraper/1.0 (+https://example.org/cognifyz-internship)"

# Tracks last request timestamp per domain to enforce polite rate limiting
_last_request_times: dict[str, float] = {}


class ScraperError(Exception):
    """Custom exception carrying an error category and user-friendly message."""

    def __init__(self, error_type: str, message: str):
        self.error_type = error_type
        self.message = message
        super().__init__(f"{error_type}: {message}")


def validate_url(url: str) -> str:
    """Validate that the input is a properly formatted http or https URL."""
    cleaned = (url or "").strip()
    if not cleaned:
        raise ScraperError(
            "Invalid URL",
            "Please enter a website URL before starting.",
        )

    if any(ch.isspace() for ch in cleaned):
        raise ScraperError(
            "Invalid URL",
            "URLs cannot contain spaces. Please enter a valid URL such as https://example.com.",
        )

    parsed = urlparse(cleaned)
    if parsed.scheme not in ("http", "https") or not parsed.netloc or not parsed.hostname:
        raise ScraperError(
            "Invalid URL",
            "Please enter a valid URL starting with http:// or https:// (for example, https://example.com).",
        )

    hostname = parsed.hostname
    if "." not in hostname and hostname not in ("localhost", "127.0.0.1", "::1"):
        raise ScraperError(
            "Invalid URL",
            "The URL hostname does not look valid. Example: https://example.com",
        )

    try:
        _ = parsed.port
    except ValueError:
        raise ScraperError("Invalid URL", "The port number in the URL is invalid.")

    return cleaned


def enforce_rate_limit(domain: str, min_interval: float = RATE_LIMIT_SECONDS) -> None:
    """Wait briefly if consecutive requests target the same domain too quickly."""
    now = time.monotonic()
    last_time = _last_request_times.get(domain)
    if last_time is not None:
        elapsed = now - last_time
        if elapsed < min_interval:
            time.sleep(min_interval - elapsed)
    _last_request_times[domain] = time.monotonic()


def check_robots_txt(url: str, headers: dict, timeout: int = REQUEST_TIMEOUT) -> None:
    """Check the target site's robots.txt and raise ScraperError if disallowed."""
    parsed = urlparse(url)
    robots_url = f"{parsed.scheme}://{parsed.netloc}/robots.txt"

    try:
        response = requests.get(robots_url, headers=headers, timeout=min(timeout, 5))
    except requests.exceptions.RequestException:
        # If robots.txt cannot be fetched, let the main page request report connectivity/timeouts
        return

    if response.status_code in (401, 403):
        raise ScraperError(
            "Access Restricted",
            f"Server returned HTTP {response.status_code} when checking {robots_url}. "
            "Respecting site access restrictions.",
        )

    if response.status_code != 200:
        return

    parser = RobotFileParser()
    parser.parse(response.text.splitlines())
    if not parser.can_fetch(USER_AGENT, url):
        raise ScraperError(
            "Robots.txt Policy",
            f"Scraping this path is disallowed by the site's robots.txt ({robots_url}).",
        )


def fetch_html(
    url: str, check_robots: bool = True, timeout: int = REQUEST_TIMEOUT
) -> tuple[str, str, int]:
    """Fetch HTML content from a publicly accessible webpage."""
    clean_url = validate_url(url)
    parsed = urlparse(clean_url)
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
    }

    if check_robots:
        check_robots_txt(clean_url, headers, timeout=timeout)

    enforce_rate_limit(parsed.netloc)

    try:
        response = requests.get(clean_url, headers=headers, timeout=timeout)
        response.raise_for_status()
    except requests.exceptions.Timeout:
        raise ScraperError(
            "Request Timeout",
            f"The website did not respond within {timeout} seconds. Please try again later.",
        )
    except requests.exceptions.ConnectionError:
        raise ScraperError(
            "Connection Error",
            "Could not connect to the website. Check the domain name or your internet connection.",
        )
    except requests.exceptions.HTTPError as error:
        status_code = error.response.status_code if error.response is not None else "Unknown"
        reason = error.response.reason if error.response is not None else "HTTP Error"
        raise ScraperError(
            "HTTP Error",
            f"The server returned HTTP {status_code} ({reason}).",
        )
    except (requests.exceptions.InvalidURL, requests.exceptions.MissingSchema):
        raise ScraperError(
            "Invalid URL",
            "The provided URL could not be parsed. Please enter a valid http:// or https:// URL.",
        )
    except requests.exceptions.RequestException as error:
        raise ScraperError("Request Error", f"Failed to fetch webpage: {error}")

    content_type = response.headers.get("Content-Type", "").lower()
    if content_type and not any(
        allowed in content_type for allowed in ("text/html", "application/xhtml+xml", "text/plain")
    ):
        raise ScraperError(
            "Unsupported Content",
            f"Expected an HTML page, but received Content-Type '{content_type}'.",
        )

    if response.encoding is None:
        response.encoding = response.apparent_encoding or "utf-8"

    return response.text, response.url, response.status_code


def _clean_text(text: str) -> str:
    """Normalize internal whitespace in extracted HTML text."""
    return " ".join((text or "").split())


def parse_html(html: str, base_url: str) -> dict:
    """Parse HTML with BeautifulSoup and extract title, headings, paragraphs, links, and images."""
    soup = BeautifulSoup(html, "html.parser")

    raw_title = soup.title.get_text(" ", strip=True) if soup.title else ""
    title = _clean_text(raw_title) or "No title found"

    headings = []
    for tag in soup.find_all(["h1", "h2", "h3"]):
        text = _clean_text(tag.get_text(" ", strip=True))
        if text:
            headings.append({"Level": tag.name.upper(), "Text": text})

    paragraphs = []
    for tag in soup.find_all("p"):
        text = _clean_text(tag.get_text(" ", strip=True))
        if text:
            paragraphs.append(
                {
                    "Paragraph #": len(paragraphs) + 1,
                    "Content": text,
                    "Word Count": len(text.split()),
                }
            )

    base_domain = urlparse(base_url).netloc
    links = []
    for tag in soup.find_all("a", href=True):
        href = (tag.get("href") or "").strip()
        if not href or href.startswith("#") or href.lower().startswith("javascript:"):
            continue

        full_url = urljoin(base_url, href)
        parsed_link = urlparse(full_url)
        if parsed_link.scheme in ("http", "https"):
            link_type = "Internal" if parsed_link.netloc == base_domain else "External"
        elif parsed_link.scheme:
            link_type = parsed_link.scheme.capitalize()
        else:
            link_type = "Other"

        link_text = _clean_text(tag.get_text(" ", strip=True)) or "(No link text)"
        links.append({"Link Text": link_text, "URL": full_url, "Type": link_type})

    images = []
    for tag in soup.find_all("img"):
        src = (tag.get("src") or "").strip()
        if not src or src.lower().startswith("data:"):
            continue

        full_img_url = urljoin(base_url, src)
        alt_text = _clean_text(tag.get("alt", "")) or "(No alt text)"
        images.append({"Alt Text": alt_text, "Image URL": full_img_url})

    return {
        "url": base_url,
        "title": title,
        "headings": headings,
        "paragraphs": paragraphs,
        "links": links,
        "images": images,
        "summary": {
            "total_headings": len(headings),
            "total_paragraphs": len(paragraphs),
            "total_links": len(links),
            "total_images": len(images),
        },
    }


def scrape_website(url: str, check_robots: bool = True, timeout: int = REQUEST_TIMEOUT) -> dict:
    """Validate URL, respect robots.txt, fetch HTML, and parse structured page data."""
    html, final_url, status_code = fetch_html(
        url, check_robots=check_robots, timeout=timeout
    )
    parsed_data = parse_html(html, final_url)
    parsed_data["requested_url"] = url.strip()
    parsed_data["status_code"] = status_code
    parsed_data["scraped_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return parsed_data


def build_combined_dataframe(result: dict) -> pd.DataFrame:
    """Combine all scraped sections into a single DataFrame for CSV export."""
    rows = [
        {
            "Section": "Website Info",
            "Item Type": "Title",
            "Value": result.get("title", ""),
            "Details": result.get("url", ""),
        }
    ]

    for item in result.get("headings", []):
        rows.append(
            {
                "Section": "Headings",
                "Item Type": item["Level"],
                "Value": item["Text"],
                "Details": "",
            }
        )

    for item in result.get("paragraphs", []):
        rows.append(
            {
                "Section": "Paragraphs",
                "Item Type": f"Paragraph {item['Paragraph #']}",
                "Value": item["Content"],
                "Details": f"{item['Word Count']} words",
            }
        )

    for item in result.get("links", []):
        rows.append(
            {
                "Section": "Hyperlinks",
                "Item Type": item["Type"],
                "Value": item["Link Text"],
                "Details": item["URL"],
            }
        )

    for item in result.get("images", []):
        rows.append(
            {
                "Section": "Images",
                "Item Type": "Image",
                "Value": item["Alt Text"],
                "Details": item["Image URL"],
            }
        )

    return pd.DataFrame(rows)
