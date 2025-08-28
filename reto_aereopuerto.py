import requests

print("╔" + "═" * 45 + "╗")
nombre = input("🤔 ¿Cuál es tu nombre?: ")
print("╚" + "═" * 45 + "╝")
print(f" 👋 Hola {nombre}, bienvenido al servicio de Airport")


def aeropuerto():
    ciudad = input("🏙️ - Ingresa el código IATA de la primera ciudad: ").upper()
    ciudad2 = input("🏙️ - Ingresa el código IATA de la segunda ciudad: ").upper()

    url = "https://airportgap.com/api/airports/distance"
    data = {"from": ciudad, "to": ciudad2}

    # 🔹 Paso 1: calcular distancia
    response = requests.post(url, data=data)

    if response.status_code == 200:
        datos = response.json()
        atributos = datos["data"]["attributes"]

        desde = atributos["from_airport"]
        hacia = atributos["to_airport"]
        distancia = atributos["kilometers"]

        print("-" * 100)
        print(f"📏 Distancia entre {desde['iata']} y {hacia['iata']}: {distancia} km")
        print("-" * 100)

        id_desde = datos["data"]["attributes"]["from_airport"]["id"]
        nombre_desde = datos["data"]["attributes"]["from_airport"]["name"]
        ciudad_desde = datos["data"]["attributes"]["from_airport"]["city"]
        pais_desde = datos["data"]["attributes"]["from_airport"]["country"]
        timezone_desde = datos["data"]["attributes"]["from_airport"]["timezone"]
        id_hacia = datos["data"]["attributes"]["to_airport"]["id"]
        nombre_hacia = datos["data"]["attributes"]["to_airport"]["name"]
        ciudad_hacia = datos["data"]["attributes"]["to_airport"]["city"]
        pais_hacia = datos["data"]["attributes"]["to_airport"]["country"]
        timezone_hacia = datos["data"]["attributes"]["to_airport"]["timezone"]

        print(f"el id de la primera ciudad es: {id_desde}")
        print(f"el nombre del aerepuerto de la primera ciudad es: {nombre_desde}")
        print(f"la la primera ciudad es: {ciudad_desde}")
        print(f"el pais de la primera ciudad es: {pais_desde}")
        print(f"el timezone de la primera ciudad es: {timezone_desde}")
        print("-" * 100)
        print(f"el id de la segunda ciudad es: {id_hacia}")
        print(f"el nombre del aerepuerto de la segunda ciudad es: {nombre_hacia}")
        print(f"la la segunda ciudad es: {ciudad_hacia}")
        print(f"el pais de la segunda ciudad es: {pais_hacia}")
        print(f"el timezone de la segunda ciudad es: {timezone_hacia}")

        print("-" * 100)

    else:
        print("╔" + "═" * 30 + "╗")
        print("❎ Error al obtener datos")
        print("╚" + "═" * 30 + "╝")

    while True:
        opcion = input("¿Desea calcular otra distancia? (s/n): ").lower()
        if opcion == "s":
            aeropuerto()
        elif opcion == "n":
            print("╔" + "═" * 55 + "╗")
            print(" Gracias por usar el servicio de Airport ❤️. ¡Hasta luego!")
            print("╚" + "═" * 55 + "╝")
            break


aeropuerto()
