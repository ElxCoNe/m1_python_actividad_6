from colors import red, green, yellow, reset
from validate import validate_number
from functions import *




def menu_crud():
    while True:
        print("Bienvenid@\n1.Crear usuario\n2.Listar usuarios\n3.Actualizar usuario por correo\n4.Eliminar usuario\n5.Buscar usuario por correo\n6.salir")

        option = validate_number("Seleccione la opción a realizar: ", int)

        match option:
            case 1:
                create_user()
            case 2:
                list_users()
            case 3:
                update_user()
            case 4:
                remove_user()
            case 5:
                search_user()
            case 6:
                print("Saliendo...")
                return
            case _:
                print("Opcion no existe")
            

