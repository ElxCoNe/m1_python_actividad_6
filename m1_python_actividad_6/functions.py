from colors import red, reset, green, yellow
from validate import validate_number
import csv
import os

def read_csv(path):
    if not os.path.exists(path):
        return []

    with open(path, newline="", encoding="utf-8") as archive:
        return list(csv.DictReader(archive))


def write_csv(path, data, fieldnames):

    with open(path, "w", encoding="utf-8", newline="") as archive:
        writer = csv.DictWriter(archive, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

def add_csv(path, row, fieldname):

    file = os.path.exists(path)

    with open(path, "a", newline="", encoding="utf-8") as archive:
        writer = csv.DictWriter(archive, fieldnames=fieldname)

        if not file:
            writer.writeheader()
        
        writer.writerow(row)




def login():
    print("Benvenido a nuestro sistema local, por favor ingrese la credenciales para acceder")
    users = read_csv("login.csv")
    while True:
        email = input("\nIngresa el correo para ingresar: ")
        passw = input("Ingresa la contraseña: ")
        for user in users:
            if user["email"] == email and user["password"] == passw:
                print(f"{green}Acceso exitoso, bienvenid@{reset}")
                return
        print(f"{red}Acceso denegado, por favor ingrese las credenciales correctas...{reset}")


#Para adelante son funciones del CRUD

def create_user():
    name = input("Ingrese su nombre: ")
    lastname = input("Ingese su apellido: ")
    email = input("Ingese su correo eletrónico: ")

    for user in read_csv("usuarios.csv"):
        if user["email"] == email:
            print(f"{red}El correo ya encuentra registrado, ingrese uno nuevo {reset}")
            return
    
    add_csv("usuarios.csv",{"name":name, "lastname":lastname, "email":email},["name", "lastname", "email"])

    print(f"{green}El usuario ha sido creado con exito{reset}")


def list_users():
    for user in read_csv("usuarios.csv"):
        print(f"Nombre: {user['name']} | Apellido: {user['lastname']} | Correo: {user['email']}")



def update_user():
    users = read_csv("usuarios.csv")

    email_to_search = input("Ingrese el correo del usuario a actualizar: ")

    for user in users:
        if user["email"] == email_to_search:

            print("1. Actualizar correo")
            print("2. Actualizar nombre")
            print("3. Actualizar apellido")

            option = validate_number("Ingrese la opción a realizar: ")

            match option:
                case 1:
                    new_email = input("Nuevo correo: ")

                    for u in users:
                        if u["email"] == new_email:
                            print("Ese correo ya existe.")
                            return

                    user["email"] = new_email

                case 2:
                    user["name"] = input("Nuevo nombre: ")

                case 3:
                    user["lastname"] = input("Nuevo apellido: ")

                case _:
                    print("Opción incorrecta")
                    return

            write_csv("usuarios.csv", users, ["name","lastname","email"])
            print(f"{green}Usuario actualizado con éxito{reset}")
            return

    print(f"{red}Usuario no encontrado por favor verificar{reset}")



def remove_user():
    users = read_csv("usuarios.csv")
    user_to_remove = input("Correo del usuario a eliminar: ")

    found = False

    new_list = []

    for user in users:
        if user["email"].strip()== user_to_remove.strip():
            found = True
        else:
            new_list.append(user)

    if not found:
        print("El usuario no existe.")
        return

    write_csv("usuarios.csv", new_list, ["name", "lastname", "email"])
    print(f"{green}Usuario eliminado con exitosamente{reset}")

        
def search_user():
    email = input("Correo del usuario a buscar: ")
    for user in read_csv("usuarios.csv"):
        if user["email"] == email:
            print(user)
            return
    print("El usuario no se encuentra")