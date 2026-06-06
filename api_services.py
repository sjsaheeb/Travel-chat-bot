import os

import requests

# =========================
# WEATHER API
# =========================

API_KEY = os.getenv("OPENWEATHER_API_KEY", "")


def get_weather(city):

    try:

        if not API_KEY:

            return (
                "Weather API key is not set. "
                "Set OPENWEATHER_API_KEY to use weather."
            )

        url = (
            f"https://api.openweathermap.org/data/2.5/weather?"
            f"q={city}&appid={API_KEY}&units=metric"
        )

        response = requests.get(url, timeout=10)

        data = response.json()

        if data["cod"] != 200:

            return "Weather data not found."

        weather = data["weather"][0]["description"]

        temperature = data["main"]["temp"]

        humidity = data["main"]["humidity"]

        return (
            f"🌤 Weather in {city}\n\n"
            f"🌡 Temperature: {temperature}°C\n"
            f"☁ Condition: {weather}\n"
            f"💧 Humidity: {humidity}%"
        )

    except Exception as e:

        return f"Weather Error: {str(e)}"


# =========================
# CURRENCY CONVERTER
# =========================

def convert_currency(amount, from_currency, to_currency):

    try:

        url = (
            f"https://open.er-api.com/v6/latest/"
            f"{from_currency}"
        )

        response = requests.get(url, timeout=10)

        data = response.json()

        if data.get("result") != "success":

            return "Currency data not found."

        rate = data.get("rates", {}).get(to_currency)

        if rate is None:

            return "Currency data not found."

        result = amount * rate

        return (
            f"💱 Currency Conversion\n\n"
            f"{amount} {from_currency} = "
            f"{round(result, 2)} {to_currency}"
        )

    except Exception as e:

        return f"Currency Error: {str(e)}"


# =========================
# TRAVEL TIPS
# =========================

def get_travel_tip():

    tips = [

        "Always keep digital copies of your passport.",

        "Carry local currency when traveling abroad.",

        "Travel insurance is highly recommended.",

        "Keep emergency contacts saved offline.",

        "Arrive at the airport at least 2 hours early.",

        "Always check weather conditions before travel."
    ]

    import random

    return (
        "✈️ Travel Tip\n\n"
        f"{random.choice(tips)}"
    )


# =========================
# OPENROUTER AI RESPONSE
# =========================

def get_ai_response(user_input):

    api_key = os.getenv("OPENROUTER_API_KEY", "").strip().strip("\"'")

    if api_key.lower().startswith("bearer "):

        api_key = api_key[7:].strip()

    if not api_key:

        return None

    try:

        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {api_key}",
                "Content-Type": "application/json",
            },
            json={
                "model": "nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
                "messages": [
                    {
                        "role": "system",
                        "content": (
                            "You are a helpful AI travel assistant. "
                            "Answer clearly and briefly. "
                            "For travel questions, give practical travel advice."
                        )
                    },
                    {
                        "role": "user",
                        "content": user_input
                    }
                ],
                "reasoning": {
                    "enabled": True
                }
            },
            timeout=30
        )

        if response.status_code == 401:

            return (
                "AI key is not authorized. Please check your "
                "OPENROUTER_API_KEY and make sure it starts with sk-or-v1."
            )

        if response.status_code == 429:

            return "AI service is rate limited. Please try again later."

        if response.status_code >= 400:

            return (
                "AI service could not answer right now. "
                f"Status code: {response.status_code}"
            )

        data = response.json()

        message = data["choices"][0]["message"]

        content = (message.get("content") or "").strip()

        if content:

            return content

        return "AI response did not include displayable text."

    except Exception as e:

        return f"AI service error: {str(e)}"


# =========================
# GOOGLE MAPS LINK
# =========================

def get_map_link(destination):

    query = destination.replace(" ", "+")

    return (
        f"🗺 Google Maps Link:\n\n"
        f"https://www.google.com/maps/search/{query}"
    )
