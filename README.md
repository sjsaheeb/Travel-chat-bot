# AI Travel Assistant

A Python desktop travel chatbot with package search, bookings, weather, maps, currency conversion, voice input, and optional OpenRouter AI fallback.

## Setup

```powershell
cd "C:\Users\Asus Vivo\Desktop\travel_chatbot"
pip install -r requirements.txt
```

Optional API keys:

```powershell
$env:OPENROUTER_API_KEY="your_openrouter_key"
$env:OPENWEATHER_API_KEY="your_openweather_key"
```

## Run

```powershell
python main.py
```

## Rebuild Database

```powershell
python create_db.py
```
