import streamlit as st
from datetime import datetime


def format_currency(value):

    if value is None:
        return "Unavailable"

    return f"{value:,.2f}"


def format_crypto_price(value):

    if value is None:
        return "Unavailable"

    return f"${value:,.2f}"


def format_percentage(value):

    if value is None:
        return "0.00%"

    return f"{value:.2f}%"


def get_current_time():

    return datetime.now().strftime("%d %b %Y | %I:%M:%S %p")


def load_css():

    st.markdown(
        """
        <style>

        .main{
            padding-top:1rem;
        }

        .block-container{
            padding-top:1rem;
            padding-bottom:2rem;
        }

        div[data-testid="metric-container"]{
            background:white;
            border-radius:18px;
            padding:18px;
            box-shadow:0 8px 20px rgba(0,0,0,0.08);
            border:1px solid #eeeeee;
        }

        div[data-testid="metric-container"]:hover{
            transform:translateY(-5px);
            transition:.3s;
        }

        .stButton>button{
            width:100%;
            border-radius:10px;
            font-weight:bold;
        }

        .stSidebar{
            background:#f8fafc;
        }

        footer{
            visibility:hidden;
        }

        header{
            visibility:hidden;
        }

        </style>
        """,
        unsafe_allow_html=True
    )


def dashboard_title():

    st.title("💰 Currency & Crypto Dashboard")

    st.caption(
        "Track live exchange rates and cryptocurrency prices in one beautiful dashboard."
    )

    st.write(
        f"**Last Updated:** {get_current_time()}"
    )


def show_footer():

    st.markdown("---")

    st.markdown(
        "<center>Made with ❤️ using Python, Streamlit & Plotly</center>",
        unsafe_allow_html=True
    )