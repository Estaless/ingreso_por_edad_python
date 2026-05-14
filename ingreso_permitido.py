# Paso1: Solicitar al usuario que ingrese la edad del cliente

edad = int(input("Por favor, ingrese la edad del cliente: "))

# Paso2: Verificar si la edad ingresada cumple con el requisito para ingresar a la discoteca

permitido = True if edad >=18 else False  #ternario

# Paso3: Mostrar al usuario si su cliente puede o no ingresar a la discoteca


if permitido:
    print("El cliente puede ingresar a la discoteca")
else:
    print("Lo sentimos, no puede ingresar a la discoteca siendo menor de edad")