import requests

base_url = "https://jsonplaceholder.typicode.com"

# Endpoint GET : consultar Usuarios
# response_get = requests.get(f"{base_url}/users")
# print("GET USERS")
# print("codigo de estado:", response_get.status_code)
# print("respuesta JSON:", response_get.json())

# Endpoint POST : crear un nuevo Usuario
# new_user = {
#     "name": "Daniel Uscategui",
#     "username": "Daniel",
#     "email": "danielyounglife73@gmail.com",
# }

# response_post = requests.post(f"{base_url}/users", json=new_user)
# print("\nPOST USERS")
# print("codigo de estado:", response_post.status_code)
# print("respuesta JSON:", response_post.json())

# Endpoint PUT : actualizar un Usuario
# update_user = {
#     "name": "Andres Sandoval",
#     "username": "Andres",
#     "email": "andres.sandoval@gmail.com",
# }

# response_put = requests.put(f"{base_url}/users/1", json=update_user)
# print("\nPUT USERS")
# print("codigo de estado:", response_put.status_code)
# print("respuesta JSON:", response_put.json())

# Endpoint DELETE : eliminar un Usuario
response_delete = requests.delete(f"{base_url}/users/2")
print("\nDELETE USERS")
print("codigo de estado:", response_delete.status_code)
print("respuesta JSON:", response_delete.json())
