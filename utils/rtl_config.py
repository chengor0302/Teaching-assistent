import streamlit as st


def inject_rtl_css():
    """
    Inject comprehensive RTL (Right-to-Left) CSS for Hebrew language support.
    This function should be called at the top of each Streamlit page.
    """
    rtl_css = """
    <style>
    /* Global RTL settings */
    html, body, [class*="css"] {
        direction: rtl !important;
        text-align: right !important;
    }

    /* Main container */
    .main .block-container {
        direction: rtl !important;
        text-align: right !important;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        direction: rtl !important;
        text-align: right !important;
    }

    [data-testid="stSidebar"] > div:first-child {
        direction: rtl !important;
    }

    /* Headers and titles */
    h1, h2, h3, h4, h5, h6 {
        direction: rtl !important;
        text-align: right !important;
    }

    /* Paragraphs and text */
    p, div, span, label {
        direction: rtl !important;
        text-align: right !important;
    }

    /* Text inputs */
    input[type="text"], input[type="number"], input[type="email"] {
        direction: rtl !important;
        text-align: right !important;
    }

    [data-testid="stTextInput"] input {
        direction: rtl !important;
        text-align: right !important;
    }

    /* Text areas */
    textarea {
        direction: rtl !important;
        text-align: right !important;
    }

    [data-testid="stTextArea"] textarea {
        direction: rtl !important;
        text-align: right !important;
    }

    /* Buttons */
    button {
        direction: rtl !important;
    }

    [data-testid="baseButton-secondary"],
    [data-testid="baseButton-primary"] {
        direction: rtl !important;
    }

    button p {
        text-align: center !important;
    }

    /* Download button */
    [data-testid="stDownloadButton"] button {
        direction: rtl !important;
    }

    /* Selectbox and Multiselect */
    [data-testid="stSelectbox"] {
        direction: rtl !important;
        text-align: right !important;
    }

    [data-testid="stMultiSelect"] {
        direction: rtl !important;
        text-align: right !important;
    }

    [data-baseweb="select"] {
        direction: rtl !important;
        text-align: right !important;
    }

    [data-baseweb="popover"] {
        direction: rtl !important;
        text-align: right !important;
    }

    /* Columns */
    [data-testid="column"] {
        direction: rtl !important;
        text-align: right !important;
    }

    /* Expander */
    [data-testid="stExpander"] {
        direction: rtl !important;
        text-align: right !important;
    }

    [data-testid="stExpander"] summary {
        direction: rtl !important;
        text-align: right !important;
    }

    /* Alert boxes (info, warning, success, error) */
    [data-testid="stAlert"] {
        direction: rtl !important;
        text-align: right !important;
    }

    [data-testid="stMarkdownContainer"] {
        direction: rtl !important;
        text-align: right !important;
    }

    /* Spinner */
    [data-testid="stSpinner"] {
        direction: rtl !important;
        text-align: right !important;
    }

    /* Code blocks */
    code, pre {
        direction: ltr !important;
        text-align: left !important;
    }

    /* Markdown lists */
    ul, ol {
        padding-right: 2rem !important;
        padding-left: 0 !important;
    }

    li {
        direction: rtl !important;
        text-align: right !important;
    }

    /* Fix for icons and emojis to appear on the right */
    .stButton button {
        flex-direction: row-reverse !important;
    }

    /* Ensure proper spacing in RTL */
    [data-testid="stVerticalBlock"] > div {
        direction: rtl !important;
    }

    /* Fix for form elements */
    [data-testid="stForm"] {
        direction: rtl !important;
        text-align: right !important;
    }

    /* Dataframe and tables (keep LTR for better data readability) */
    [data-testid="stDataFrame"] {
        direction: ltr !important;
    }

    /* Metric component */
    [data-testid="stMetric"] {
        direction: rtl !important;
        text-align: right !important;
    }

    /* Toast messages */
    [data-testid="toastContainer"] {
        direction: rtl !important;
        text-align: right !important;
    }
    </style>
    """
    st.markdown(rtl_css, unsafe_allow_html=True)
