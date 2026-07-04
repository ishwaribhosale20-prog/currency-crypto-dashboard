import requests



CURRENCY_API = "https://open.er-api.com/v6/latest/"
CRYPTO_API = "https://api.coingecko.com/api/v3/simple/price"


def get_currency_rate(base="USD", target="INR"):
    """
    Returns exchange rate between two currencies.

    Example:
    USD -> INR
    EUR -> GBP
    """

    try:
        response = requests.get(
            CURRENCY_API + base,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        if "rates" in data:
            return data["rates"].get(target)

    except Exception as e:
        print("Currency API Error:", e)

    return None



def get_multiple_currency_rates(base="USD"):
    """
    Returns all available exchange rates
    for the selected base currency.
    """

    try:
        response = requests.get(
            CURRENCY_API + base,
            timeout=10
        )

        response.raise_for_status()

        data = response.json()

        return data.get("rates", {})

    except Exception as e:
        print("Currency List Error:", e)

    return {}



def get_crypto_prices():

    """
    Returns prices of major cryptocurrencies.
    """

    params = {
        "ids": "bitcoin,ethereum,solana,dogecoin,cardano,ripple",
        "vs_currencies": "usd",
        "include_24hr_change": "true"
    }

    try:

        response = requests.get(
            CRYPTO_API,
            params=params,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

    except Exception as e:

        print("Crypto API Error:", e)

    return {}



def get_single_crypto(coin="bitcoin"):

    data = get_crypto_prices()

    if coin in data:
        return data[coin].get("usd")

    return None




def get_top_cryptos():

    data = get_crypto_prices()

    crypto_dict = {}

    for coin in data:

        crypto_dict[coin.title()] = {
            "Price": data[coin]["usd"],
            "24H Change": data[coin].get(
                "usd_24h_change",
                0
            )
        }

    return crypto_dict