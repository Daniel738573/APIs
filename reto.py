import requests

print("╔" + "═" * 45 + "╗")
nombre = input("🤔 ¿Cuál es tu nombre?: ")
print("╚" + "═" * 45 + "╝")
print(f" 👋 Hola {nombre}, bienvenido al servicio de clima.")


def clima_ciudad():

    API_KEY = input(
        "🔑 - Ingresa tu API Key de OpenWeatherMap para poder obtener los datos: "
    )

    ciudad = input(
        "🏙️ - Ingresa el nombre de la ciudad de la cual quiere obtener los datos: "
    ).capitalize()

    url = f"http://api.openweathermap.org/data/2.5/weather?q={ciudad}&appid={API_KEY}&units=metric&lang=es"

    response = requests.get(url)

    if response.status_code == 200:
        datos = response.json()

        temperatura = datos["main"]["temp"]
        humedad = datos["main"]["humidity"]
        descripcion = datos["weather"][0]["description"]
        pais = datos["sys"]["country"]
        latitud = datos["coord"]["lat"]
        longitud = datos["coord"]["lon"]
        hora = datos["dt"]

        print("-" * 100)
        print("╔" + "═" * 45 + "╗")
        print(f"{nombre}, aquí están los datos del clima:")
        print(f"🌤️ Clima en {ciudad}")
        print(f"🌡️ Temperatura: {temperatura}°C")
        print(f"💦 Humedad: {humedad}%")
        print(f"☁️ Descripción: {descripcion}")
        print(f"🌎 País: {pais}")
        print(f"📍 Latitud: {latitud}")
        print(f"📍 Longitud: {longitud}")
        print(f"⏰ Hora de la medición (timestamp): {hora}")
        print("╚" + "═" * 45 + "╝")
        print("-" * 100)

    else:
        print("╔" + "═" * 30 + "╗")
        print("❎ Error al obtener datos")
        print("╚" + "═" * 30 + "╝")

    while True:
        opcion = input("¿Desea obtener otro clima? (s/n): ").lower()
        if opcion == "s":
            clima_ciudad()
        elif opcion == "n":
            print("╔" + "═" * 55 + "╗")
            print(" Gracias por usar el servicio de clima ❤️. ¡Hasta luego!")
            print("╚" + "═" * 55 + "╝")
            break


clima_ciudad()
