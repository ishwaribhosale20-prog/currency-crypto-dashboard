import streamlit as st




def show_header():

    st.title("💰 Currency & Crypto Dashboard")

    st.caption(
        "Track Live Currency Exchange Rates & Cryptocurrency Prices in Real-Time"
    )

    st.divider()




def show_metrics(exchange_rate, base, target, crypto_data):

    col1, col2, col3, col4 = st.columns(4)

    btc_price = crypto_data.get("bitcoin", {}).get("usd")
    eth_price = crypto_data.get("ethereum", {}).get("usd")

    with col1:

        st.metric(
            label=f"{base} → {target}",
            value=f"{exchange_rate:.2f}" if exchange_rate else "Unavailable"
        )

    with col2:

        st.metric(
            label="₿ Bitcoin",
            value=f"${btc_price:,.2f}" if btc_price else "Unavailable"
        )

    with col3:

        st.metric(
            label="⟠ Ethereum",
            value=f"${eth_price:,.2f}" if eth_price else "Unavailable"
        )

    with col4:

        st.metric(
            label="Market",
            value="🟢 LIVE"
        )

    st.divider()




def show_currency_section(exchange_rate, base, target):

    st.subheader("💱 Currency Exchange")

    col1, col2 = st.columns([2, 1])

    with col1:

        if exchange_rate:

            st.success(
                f"1 {base} = {exchange_rate:.2f} {target}"
            )

        else:

            st.error("Unable to fetch exchange rate.")

    with col2:

        st.info("🔄 Refreshes every 30 seconds")

    st.divider()




def show_crypto_section(crypto_data):

    st.subheader("🪙 Top Cryptocurrencies")

    col1, col2, col3 = st.columns(3)

    cryptos = [
        ("bitcoin", "₿ Bitcoin"),
        ("ethereum", "⟠ Ethereum"),
        ("solana", "◎ Solana"),
        ("dogecoin", "🐶 Dogecoin"),
        ("cardano", "🟦 Cardano"),
        ("ripple", "💧 Ripple")
    ]

    columns = [col1, col2, col3]

    for i, (coin, title) in enumerate(cryptos):

        column = columns[i % 3]

        with column:

            price = crypto_data.get(coin, {}).get("usd")

            change = crypto_data.get(coin, {}).get(
                "usd_24h_change",
                0
            )

            st.metric(
                title,
                f"${price:,.2f}" if price else "Unavailable",
                f"{change:.2f}%"
            )

    st.divider()




def show_footer():

    st.caption(
        "Made with ❤️ using Python, Streamlit, Plotly & CoinGecko API"
    )