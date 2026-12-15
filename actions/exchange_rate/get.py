import os

import requests

from actions.exchange_rate.post import post


class ExchangeRateError(Exception):
    """Raised when exchange rates cannot be fetched."""


def get(
    currency="PHP",
):
    APP_ID = os.getenv("OPEN_EXCHANGE_RATES_APP_ID")
    APP_BACKUP_ID = os.getenv("OPEN_EXCHANGE_RATES_APP_BACKUP_ID")

    response = requests.get(f"https://openexchangerates.org/api/latest.json?app_id={APP_ID}&symbols={currency}")
    if response.status_code == 200:
        data = response.json()
        rates = data.get("rates", {})

        if not rates:
            raise ExchangeRateError("No rates found in the response.")

        exact_rate = rates.get(currency)
        rate = round(rates.get(currency), 2)

        # Post rate to database
        post(rate)

        return exact_rate
    elif APP_BACKUP_ID:
        response = requests.get(
            f"https://openexchangerates.org/api/latest.json?app_id={APP_BACKUP_ID}&symbols={currency}"
        )
        if response.status_code == 200:
            data = response.json()
            return data.get("rates", {})

    raise ExchangeRateError(f"Failed to fetch exchange rates: {response.status_code}")
