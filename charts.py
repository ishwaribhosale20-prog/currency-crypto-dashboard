import plotly.graph_objects as go
import plotly.express as px
import pandas as pd


def currency_chart(base, target, rate):

    df = pd.DataFrame(
        {
            "Currency Pair": [f"{base} → {target}"],
            "Rate": [rate]
        }
    )

    fig = px.bar(
        df,
        x="Currency Pair",
        y="Rate",
        text="Rate"
    )

    fig.update_traces(
        textposition="outside"
    )

    fig.update_layout(
        height=400,
        template="plotly_white",
        showlegend=False,
        title="Exchange Rate"
    )

    return fig


def crypto_price_chart(crypto_data):

    coins = []
    prices = []

    for coin, value in crypto_data.items():
        coins.append(coin.title())
        prices.append(value["usd"])

    df = pd.DataFrame(
        {
            "Cryptocurrency": coins,
            "Price": prices
        }
    )

    fig = px.bar(
        df,
        x="Cryptocurrency",
        y="Price",
        text="Price"
    )

    fig.update_traces(
        textposition="outside"
    )

    fig.update_layout(
        height=450,
        template="plotly_dark",
        title="Live Cryptocurrency Prices"
    )

    return fig


def crypto_pie_chart(crypto_data):

    coins = []
    prices = []

    for coin, value in crypto_data.items():
        coins.append(coin.title())
        prices.append(value["usd"])

    fig = px.pie(
        names=coins,
        values=prices,
        hole=0.5
    )

    fig.update_layout(
        height=450,
        template="plotly_dark",
        title="Crypto Market Distribution"
    )

    return fig


def crypto_table(crypto_data):

    rows = []

    for coin, value in crypto_data.items():

        rows.append(
            {
                "Coin": coin.title(),
                "Price ($)": value["usd"],
                "24H Change (%)": round(
                    value.get("usd_24h_change", 0),
                    2
                )
            }
        )

    return pd.DataFrame(rows)