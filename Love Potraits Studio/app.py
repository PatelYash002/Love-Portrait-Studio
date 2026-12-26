"""
Love Letter Portrait · Reel Studio — Streamlit Wrapper
Created by Yash Patel

Runs the single-file HTML5 Canvas studio (`love_letter_portrait_reel.html`)
full-screen inside Streamlit with zero margins or default Streamlit chrome.
"""

from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

# ---------------------------------------------------------------------------
# 1. Page Configuration
# ---------------------------------------------------------------------------
st.set_page_config(
    page_title="Love Letter Portrait · Reel Studio",
    page_icon="💌",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ---------------------------------------------------------------------------
# 2. Full-Screen Obsidian Styling (removes Streamlit padding, header & footer)
# ---------------------------------------------------------------------------
FULLSCREEN_CSS = """
<style>
    /* Match the studio's obsidian velvet backdrop */
    html, body, [data-testid="stAppViewContainer"], [data-testid="stApp"] {
        margin: 0 !important;
        padding: 0 !important;
        background-color: #050307 !important;
        overflow: hidden !important;
    }

    /* Hide Streamlit top header, menu, toolbar, and footer */
    header[data-testid="stHeader"],
    [data-testid="stToolbar"],
    [data-testid="stDecoration"],
    footer,
    #MainMenu {
        display: none !important;
        visibility: hidden !important;
    }

    /* Remove block container padding */
    .block-container,
    [data-testid="stMainBlockContainer"] {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
    }

    /* Pin the embedded HTML5 Canvas studio to the full viewport */
    iframe {
        position: fixed !important;
        inset: 0 !important;
        width: 100vw !important;
        height: 100vh !important;
        border: none !important;
        margin: 0 !important;
        padding: 0 !important;
        display: block !important;
    }
</style>
"""
st.markdown(FULLSCREEN_CSS, unsafe_allow_html=True)


# ---------------------------------------------------------------------------
# 3. Load and Render the HTML5 Canvas Studio
# ---------------------------------------------------------------------------
def load_studio_html() -> str:
    """Locate and read the single-file HTML studio from the project folder."""
    base_dir = Path(__file__).resolve().parent
    candidates = [
        base_dir / "love_portrait.html",
        base_dir / "index.html",
    ]

    for html_path in candidates:
        if html_path.is_file():
            return html_path.read_text(encoding="utf-8")

    raise FileNotFoundError(
        "Could not find 'love_portrait.html' or 'index.html' "
        f"in {base_dir}."
    )


def main() -> None:
    """Entry point for rendering the full-screen Streamlit app."""
    try:
        html_content = load_studio_html()
        # Height is overridden to 100vh by FULLSCREEN_CSS for true responsiveness
        components.html(html_content, height=900, scrolling=False)
    except FileNotFoundError as exc:
        st.error(f"📄 Missing HTML file: {exc}")
        st.info(
            "Place `love_portrait.html` (or `index.html`) in the same "
            "folder as `streamlit_app.py` and refresh."
        )
    except Exception as exc:
        st.error(f"⚠️ Failed to launch Love Letter Portrait Studio: {exc}")


if __name__ == "__main__":
    main()