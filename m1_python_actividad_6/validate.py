from colors import red,reset

def validate_number(message, data_type):
    while True:
        try:
            number = data_type(input(message))

            if number > 0:
                return number
            else:
                print("El número ingresado debe ser positivo, vuelve a intentarlo")

        except ValueError:
            print(f"{red}Número invalido, vuelve a intentarlo")

