productos = {
     "M001": ["Alimento Premium", "comida", "DogPlus", 10, True, False],
     "M002": [ "Arena Aglomerante", "higiene", "CatClean", 8, False, False],
     "M003": ["Snack Dental", "snack", "BiteJoy", 1, True, True],
     "M004": ["Shampoo Suave", 'higiene', 'PetCare', 0.5, False, True],
     "M005": ['Correa Nylon', 'accesorio', 'WalkPro', 0.3, True, False],
     "M006": ['Cama Mediana', 'accesorio', 'CozyPet', 2, False, False],
}
stock = {
     'M001': [32990, 12],
     'M002': [9990, 0],
     'M003': [5490, 25],
     'M004': [7990, 5],
     'M005': [11990, 7],
     'M006': [24990, 3],
}
def leer_opcion():
    while True:
        try:
            op = int(input("Ingrese opción: "))
            if 1 <= op <= 6:
                return op
            else:
                print("Debe seleccionar una opción válida")
        except:
            print("Debe selecionar una opción válida")
def unidades_categoria(categoria):
    total = 0
    for codigo in productos:
        if productos[codigo][1].lower() == categoria.lower():
            total += stock[codigo][1]
    print("El total de unidades disponible es:", total)
def busqueda_precio(p_min, p_max):
    lista =[]
    for codigo in stock:
        precio = stock[codigo][0]
        unidades = stock[codigo][1]
        if p_min <= precio <= p_max and unidades > 0:
            nombre = productos[codigo][0]
            lista.append(nombre + "-" + codigo)
    lista.sort()
    if len(lista) == 0:
        print("No hay productos en ese rango de precios.")
    else:
        for producto in lista:
            print(producto)
def buscar_codigo(codigo):
    return codigo.upper() in productos
def actualizar_precio(codigos, nuevo_precio):
    codigo = codigo.upper()
    if buscar_codigo[codigo][0]:
        stock[codigo][0] = nuevo_precio
        return True
    return False

def agregar_producto(codigo, nombre, categoria, marca, peso, importado, cachorro, precio, unidades):
    codigo = codigo.upper()
    if buscar_codigo(codigo):
        return False
    productos[codigo] = [ nombre, categoria, marca, peso, importado, cachorro]
    stock[codigo] = [precio, unidades]
    return True
def eliminar_producto(codigo):
    codigo = codigo.upper()
    if buscar_codigo(codigo):
        del productos[codigo]
        del stock[codigo]
        return True
    return False
def validar_texto(dato):
    return dato.strip() != ""
def validar_peso(peso):
    return peso > 0
def validar_precio(precio):
    return precio >= 0
def validar_unidades(unidades):
    return unidades >= 0
def validar_sn(valor):
    return valor.lower() == "s" or valor.lower() == "n"
while True:
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")   
    print("2. Búsqueda de productos por rango de precio")   
    print("3. Actualizar precio de producto")   
    print("4. Agregar producto")  
    print("5. Eliminar producto") 
    print("6. Salir")
    print("=====================================")
    opcion = leer_opcion()
    if opcion == 1:
        categoria = input("Ingrese categoría: ")
        unidades_categoria(categoria)
    elif opcion == 2:
        while True:
            try:
                minimo = int(input("Ingrese precio mínimo: "))
                maximo = int(input("Ingrese precio máximo: "))
                break
            except:
                print("Debe ingresar valores enteros")
        busqueda_precio(minimo, maximo)
    elif opcion ==  3:
        codigo = input("Ingrese código: ")
        nuevo = int(input("Ingrese nuevo precio: "))
        if actualizar_precio(codigo, nuevo):
            print("Precio actualizado")
        else:
            print("El código no existe")
    elif opcion == 4:
        codigo = input("Código: ")
        nombre = input("Nombre: ")
        categoria = input("Categoría: ")
        marca = input("Marca: ")
        peso = input("Peso: ")
        importado = input("¿Importado (s/n): ")
        cachorro = input("¿Para cachorro (s/n): ")
        precio = int(input("Precio: "))
        unidades = int(input("Unidades: "))
        if (validar_texto(codigo)
            and validar_texto(nombre)
            and validar_texto(categoria)
            and validar_texto(marca)
            and validar_peso(peso)
            and validar_sn(importado)
            and validar_sn(cachorro)
            and validar_precio(precio)
            and validar_unidades(unidades)):
            importado = importado.lower() == "s"
            cachorro = cachorro.lowerr() == "s"
        if agregar_producto(codigo, nombre, categoria, marca, peso, importado, cachorro, precio, unidades):
            print("Producto agregado. ")
        else:
            print("El código ya existe. ") 
        print("Datos inválidos")
    elif opcion == 5:
        codigo = input("Ingrese código: ")
        if eliminar_producto(codigo):
            print("Producto eliminado")
        else:
            print("El código no existe")
    elif opcion == 6:
        salir = True
        print("Programa finalizado")            





    
                      

            

