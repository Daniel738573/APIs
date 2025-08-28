import requests

base_url = "https://api.escuelajs.co/api/v1/"

print("╔" + "═" * 45 + "╗")
nombre = input("🤔 ¿Cuál es tu nombre?: ")
print("╚" + "═" * 45 + "╝")


def listar_productos():
    response = requests.get(f"{base_url}products/")
    if response.status_code == 200:
        productos = response.json()
        print("═" * 75)
        print(f"🔎 Productos encontrados: {len(productos)}")
        print("\n📦 Lista de productos disponibles:")

        try:
            cantidad = int(input("✍️ ¿Cuántos productos deseas ver?: "))
        except ValueError:
            print("⚠️ Ingresa un número válido.")
            return

        if cantidad > len(productos):
            print(f"⚠️ Solo hay {len(productos)} productos disponibles.")
            cantidad = len(productos)

        for p in productos[:cantidad]:
            print("═" * 75)
            print(f"🆔 ID: {p['id']}")
            print(f"🏷️ TÍTULO: {p['title']}")
            print(f"💰 PRECIO: ${p['price']}")
            print(f"🖼️ Imagen: {p['images'][0] if p['images'] else '❌ Sin imagen'}")
            print(f"📂 CATEGORÍA: {p['category']['name']}")
        print("═" * 75)
    else:
        print("❌ Error al listar productos")


def crear_producto():
    print("\n📝 Crear nuevo producto")
    title = input("🏷️ Título: ")
    price = int(input("💰 Precio: "))
    description = input("📖 Descripción: ")
    categoryId = int(input("📂 ID de categoría: "))
    image = input("🖼️ URL de imagen: ")

    new_product = {
        "title": title,
        "price": price,
        "description": description,
        "categoryId": categoryId,
        "images": [image],
    }

    response = requests.post(f"{base_url}products/", json=new_product)
    if response.status_code == 201:
        print("✅ Producto creado:", response.json())
    else:
        print("❌ Error al crear producto:", response.text)


def actualizar_producto():
    product_id = input("\n🔄 Ingresa el ID del producto a actualizar: ")
    print("✍️ Introduce los nuevos datos del producto")
    title = input("🏷️ Nuevo título: ")
    price = int(input("💰 Nuevo precio: "))
    description = input("📖 Nueva descripción: ")
    image = input("🖼️ Nueva URL de imagen: ")

    updated_product = {
        "title": title,
        "price": price,
        "description": description,
        "images": [image],
    }

    response = requests.put(f"{base_url}products/{product_id}", json=updated_product)
    if response.status_code == 200:
        print("✅ Producto actualizado:", response.json())
    else:
        print("❌ Error al actualizar:", response.text)


def eliminar_producto():
    product_id = input("\n🗑️ Ingresa el ID del producto a eliminar: ")
    response = requests.delete(f"{base_url}products/{product_id}")
    if response.status_code == 200:
        print("✅ Producto eliminado correctamente")
    else:
        print("❌ Error al eliminar:", response.text)


# Menú interactivo
def menu():
    print(" 📦 Menú CRUD de Productos ✨")
    print("Hola, " + nombre + " !!! 👋")
    while True:
        print("\n--- 📦 Menú CRUD de Productos ---")
        print("1️⃣ - Listar productos")
        print("2️⃣ - Crear producto")
        print("3️⃣ - Actualizar producto")
        print("4️⃣ - Eliminar producto")
        print("5️⃣ - Salir")

        opcion = input("👉 Selecciona una opción: ")

        if opcion == "1":
            listar_productos()
        elif opcion == "2":
            crear_producto()
        elif opcion == "3":
            actualizar_producto()
        elif opcion == "4":
            eliminar_producto()
        elif opcion == "5":
            print("👋 Gracias por usar el CRUD de productos. ¡Hasta luego!")
            break
        else:
            print("❌ Opción no válida, intenta de nuevo.")


# Ejecutar programa
menu()
