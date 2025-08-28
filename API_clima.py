import requests

API_KEY = "40351d8137723e583304a74dbb9b0e97"

ciudad = "Niigata"

url = f"http://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={API_KEY}&units=metric&lang=es"

response = requests.get(url)

if response.status_code == 200:
    datos = response.json()

    temperatura = datos["main"]["temp"]
    humedad = datos["main"]["humidity"]
    descripcion = datos["weather"][0]["description"]

    print(f"🌍 Clima en {ciudad}")
    print(f"🌡️ Temperatura: {temperatura}°C")
    print(f"💦 Humedad: {humedad}%")
    print(f"☁️ Descripción: {descripcion}")
else:
    print("❎ Error al obtener datos")
