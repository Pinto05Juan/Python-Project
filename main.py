print("Bienvenido al Sistema de Gestion Basica de Productos")
fin = False
productos = [] # Lista de los productos
NOMBRE = 0 # Indice para el nombre
CATEGORIA = 1 # Indice para la categorio
PRECIO = 2 # Indice para  el precio
while(not fin):
    print("1 - Agregar Producto \n2 - Mostrar Productos \n3 - Buscar Producto \n4 - Eliminar Producto \n5 - Salir")
    opcion = int(input("Ingrese una opcion: "))
    producto = [] # lista para almacenar un producto (nombre, categoria, precio)
    match opcion:
        case 1:
            nombre = input("Ingrese el nombre del producto: ").capitalize()
            categoria = input("Ingrese una categoria: ").capitalize()
            precio = int(input("Ingrese un precio: "))
            if(nombre.strip() != "" and categoria.strip() and "" and precio >= 0):
                producto.append(nombre)
                producto.append(categoria)
                producto.append(precio)
                productos.append(producto)
            else:
                print("INCORRECTO. COMPLETE LOS DATOS CORRECTAMENTE")
        case 2:
            if(productos):
                for i in range(len(productos)):
                    print("------------------------------")
                    print(f"Producto N ° {i}")
                    print(f"Nombre: {productos[i][NOMBRE]}")
                    print(f"Categoria: {productos[i][CATEGORIA]}")
                    print(f"Precio: {productos[i][PRECIO]}")
                    print("------------------------------")
            else:
                print("No hay productos para mostrar")
        case 3:
            nombre_producto = input("Ingrese el nombre del producto a buscar: ").capitalize()
            i = 0
            encontrado = False
            while(i < len(productos) and not encontrado):
                if(nombre_producto == productos[i][NOMBRE]):
                    print("------------------------------")
                    print(f"Producto N ° {i}")
                    print(f"Nombre: {productos[i][NOMBRE]}")
                    print(f"Categoria: {productos[i][CATEGORIA]}")
                    print(f"Precio: {productos[i][PRECIO]}")
                    print("------------------------------")
                    encontrado = True
                i += 1    
            if(not encontrado):
                print("No se encontraron resultados")
        case 4:
            #codigo para eliminar un producto
            nombre_producto_eliminar = input("Ingrese el nombre del producto a eliminar: ").capitalize()
            i = 0
            encontrado = False
            while(i < len(productos) and not encontrado):
                if(nombre_producto_eliminar == productos[i][NOMBRE]):
                    productos.pop(i)
                    encontrado = True
                i += 1    
            if(not encontrado):
                print("No se encontraron resultados")
            pass
        case 5:
            fin = True
            print("Gracias por usar nuestro servicio")
