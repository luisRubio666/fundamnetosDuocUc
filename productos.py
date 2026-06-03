productos ={}


def agregar_productos():
    nombre_producto = input("Ingrese el nombre del producto: ").strip()
    if nombre_producto  == " ":
        print("El nobre del producto no puede estar vacio")
        return
    if nombre_producto in productos:
        print("el producto ya existe")
        return
    


while True:
    print ("---Menú---")
    print("1. Agregar producto")
    print("2. Mostrar producto")
    print("3. Buscar producto")
    print("4. Producto más caro")


    try:
        opcion = int(input("Ingrese una opción: "))
    except ValueError:
        print ("error, ingrese un numero: ")

    if opcion == 1:
        print("Producto agregado")
    elif opcion == 2:
        print("mostrar producto")
    elif opcion == 3:
        print("Buscando..")
    elif opcion == 4:
        print("Producto caro")
    elif opcion == 5:
        print("Saliendo..")
        break
    else:
        print("ingrese una opción valida ")