import requests

lat = 55.94
lon = 98.00

url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,wind_speed_10m"
response = requests.get(url)
data = response.json()

temp = data['current']['temperature_2m']
wind = data['current']['wind_speed_10m']

print(f"🌡️ Температура в Тайшете сейчас: {temp}°C")
print(f"💨 Скорость ветра: {wind} км/ч")