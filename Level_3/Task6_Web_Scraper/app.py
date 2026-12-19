from urllib.parse import urlparse

import pandas as pd
import streamlit as st

from scraper import (
    REQUEST_TIMEOUT,
    ScraperError,
    build_combined_dataframe,
    scrape_website,
)


def init_session_state() -> None:
    """Initialize required Streamlit session state keys."""
    if "current_result" not in st.session_state:
        st.session_state["current_result"] = None
    if "last_error" not in st.session_state:
        st.session_state["last_error"] = None
    if "history" not in st.session_state:
        st.session_state["history"] = []


def make_csv_filename(url: str, suffix: str) -> str:
    """Build a clean filename from the scraped domain and section name."""
    domain = urlparse(url).netloc.replace(":", "_") or "website"
    return f"{domain}_{suffix}.csv"


def render_headings_section(result: dict) -> None:
    """Display extracted H1, H2, and H3 headings in a filterable table."""
    st.subheader("Main Headings (H1, H2, H3)")
    headings = result["headings"]

    if not headings:
        st.info("No H1, H2, or H3 headings were found on this page.")
        return

    df = pd.DataFrame(headings)
    levels = st.multiselect(
        "Filter heading levels",
        options=["H1", "H2", "H3"],
        default=["H1", "H2", "H3"],
        key="heading_level_filter",
    )
    filtered_df = df[df["Level"].isin(levels)] if levels else df.iloc[0:0]

    st.dataframe(filtered_df, width="stretch", hide_index=True)
    st.download_button(
        label="Download Headings CSV",
        data=filtered_df.to_csv(index=False).encode("utf-8"),
        file_name=make_csv_filename(result["url"], "headings"),
        mime="text/csv",
        key="download_headings_csv",
    )


def render_paragraphs_section(result: dict) -> None:
    """Display extracted paragraph text in a searchable table."""
    st.subheader("Paragraph Content")
    paragraphs = result["paragraphs"]

    if not paragraphs:
        st.info("No non-empty paragraph elements (<p>) were found on this page.")
        return

    df = pd.DataFrame(paragraphs)
    keyword = st.text_input(
        "Search paragraphs by keyword",
        placeholder="Type a keyword to filter paragraphs...",
        key="paragraph_search",
    ).strip()

    if keyword:
        filtered_df = df[df["Content"].str.contains(keyword, case=False, na=False)]
    else:
        filtered_df = df

    st.dataframe(filtered_df, width="stretch", hide_index=True)
    st.download_button(
        label="Download Paragraphs CSV",
        data=filtered_df.to_csv(index=False).encode("utf-8"),
        file_name=make_csv_filename(result["url"], "paragraphs"),
        mime="text/csv",
        key="download_paragraphs_csv",
    )


def render_hyperlinks_section(result: dict) -> None:
    """Display extracted hyperlinks in an organized, filterable table."""
    st.subheader("Hyperlinks")
    links = result["links"]

    if not links:
        st.info("No hyperlinks were found on this page.")
        return

    df = pd.DataFrame(links)
    available_types = ["All"] + sorted(df["Type"].unique().tolist())
    selected_type = st.selectbox(
        "Filter by link type",
        options=available_types,
        key="link_type_filter",
    )

    if selected_type != "All":
        filtered_df = df[df["Type"] == selected_type]
    else:
        filtered_df = df

    st.dataframe(
        filtered_df,
        width="stretch",
        hide_index=True,
        column_config={
            "URL": st.column_config.LinkColumn("URL"),
        },
    )
    st.download_button(
        label="Download Hyperlinks CSV",
        data=filtered_df.to_csv(index=False).encode("utf-8"),
        file_name=make_csv_filename(result["url"], "hyperlinks"),
        mime="text/csv",
        key="download_links_csv",
    )


def render_images_section(result: dict) -> None:
    """Display extracted image URLs and alt text."""
    st.subheader("Image URLs")
    images = result["images"]

    if not images:
        st.info("No image URLs were found on this page.")
        return

    df = pd.DataFrame(images)
    st.dataframe(
        df,
        width="stretch",
        hide_index=True,
        column_config={
            "Image URL": st.column_config.LinkColumn("Image URL"),
        },
    )
    st.download_button(
        label="Download Images CSV",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name=make_csv_filename(result["url"], "images"),
        mime="text/csv",
        key="download_images_csv",
    )


def render_history_section() -> None:
    """Display scraping activity history for the current session."""
    st.subheader("Session Scraping History")
    history = st.session_state["history"]

    if not history:
        st.info("No websites have been scraped during this session yet.")
        return

    history_df = pd.DataFrame(history)
    st.dataframe(history_df, width="stretch", hide_index=True)

    if st.button("Clear History", key="clear_history_btn"):
        st.session_state["history"] = []
        st.rerun()


def render_overview_and_metrics(result: dict) -> None:
    """Display website metadata, summary metrics, and full CSV export."""
    st.subheader("Website Overview")
    st.markdown(f"**Website Title:** {result['title']}")
    st.markdown(
        f"**Scraped URL:** {result['url']}  \n"
        f"**HTTP Status:** {result['status_code']} | **Scraped At:** {result['scraped_at']}"
    )

    summary = result["summary"]
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Total Headings", summary["total_headings"])
    col2.metric("Total Paragraphs", summary["total_paragraphs"])
    col3.metric("Total Hyperlinks", summary["total_links"])
    col4.metric("Total Images", summary["total_images"])

    combined_df = build_combined_dataframe(result)
    st.download_button(
        label="Download All Scraped Data (CSV)",
        data=combined_df.to_csv(index=False).encode("utf-8"),
        file_name=make_csv_filename(result["url"], "all_data"),
        mime="text/csv",
        type="primary",
        key="download_all_csv",
    )


def main() -> None:
    st.set_page_config(
        page_title="Interactive Website Data Scraper",
        layout="wide",
        initial_sidebar_state="expanded",
    )
    init_session_state()

    with st.sidebar:
        st.title("Navigation")
        selected_section = st.radio(
            "Choose Dashboard Section",
            options=[
                "All Sections",
                "Headings (H1-H3)",
                "Paragraphs",
                "Hyperlinks",
                "Images",
                "Scraping History",
            ],
        )

        st.divider()
        st.subheader("Request Settings")
        timeout_seconds = st.slider(
            "Request Timeout (seconds)",
            min_value=5,
            max_value=30,
            value=REQUEST_TIMEOUT,
        )

        st.divider()
        st.caption(
            "Ethical Scraping Policy: Respects robots.txt, avoids bypassing "
            "authentication or CAPTCHAs, and enforces polite request intervals."
        )
        st.caption(f"Session Scrapes Recorded: {len(st.session_state['history'])}")

    st.title("Interactive Website Data Scraper")
    st.write(
        "Fetch publicly accessible webpage content using **Requests** and **BeautifulSoup**, "
        "inspect structured results, and export data to CSV."
    )

    url_input = st.text_input(
        "Website URL",
        placeholder="https://example.com",
        help="Enter a publicly accessible URL starting with http:// or https://",
    )

    btn_col1, btn_col2 = st.columns([1, 1])
    with btn_col1:
        start_clicked = st.button("Start Scraping", type="primary", width="stretch")
    with btn_col2:
        clear_clicked = st.button("Clear Results", width="stretch")

    if clear_clicked:
        st.session_state["current_result"] = None
        st.session_state["last_error"] = None
        st.rerun()

    if start_clicked:
        st.session_state["last_error"] = None
        with st.spinner("Checking robots.txt and fetching webpage data..."):
            try:
                result = scrape_website(url_input, check_robots=True, timeout=timeout_seconds)
                st.session_state["current_result"] = result
                st.session_state["history"].insert(
                    0,
                    {
                        "Scraped At": result["scraped_at"],
                        "URL": result["url"],
                        "Website Title": result["title"],
                        "Status": f"Success ({result['status_code']})",
                        "Headings": result["summary"]["total_headings"],
                        "Paragraphs": result["summary"]["total_paragraphs"],
                        "Hyperlinks": result["summary"]["total_links"],
                        "Images": result["summary"]["total_images"],
                    },
                )
            except ScraperError as error:
                st.session_state["current_result"] = None
                st.session_state["last_error"] = (error.error_type, error.message)
                st.session_state["history"].insert(
                    0,
                    {
                        "Scraped At": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S"),
                        "URL": (url_input or "").strip() or "(Empty)",
                        "Website Title": "-",
                        "Status": f"Error: {error.error_type}",
                        "Headings": 0,
                        "Paragraphs": 0,
                        "Hyperlinks": 0,
                        "Images": 0,
                    },
                )

    if st.session_state["last_error"] is not None:
        err_type, err_msg = st.session_state["last_error"]
        st.error(f"**{err_type}:** {err_msg}")

    result = st.session_state["current_result"]

    if selected_section == "Scraping History":
        render_history_section()
        return

    if result is None:
        st.info(
            "Enter a public website URL above (for example, `https://example.com`) "
            "and click **Start Scraping** to view extracted data."
        )
        if st.session_state["history"]:
            st.divider()
            render_history_section()
        return

    render_overview_and_metrics(result)
    st.divider()

    if selected_section == "All Sections":
        render_headings_section(result)
        st.divider()
        render_paragraphs_section(result)
        st.divider()
        render_hyperlinks_section(result)
        st.divider()
        render_images_section(result)
        st.divider()
        render_history_section()
    elif selected_section == "Headings (H1-H3)":
        render_headings_section(result)
    elif selected_section == "Paragraphs":
        render_paragraphs_section(result)
    elif selected_section == "Hyperlinks":
        render_hyperlinks_section(result)
    elif selected_section == "Images":
        render_images_section(result)


if __name__ == "__main__":
    main()
