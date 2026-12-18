# Se cran variables basicas de un producto
nombre_producto = "jabon"
precio = 20.00
stock = 5
descuento_disponible = True


#Se imprimipe el prodcuto creado
print(f"""Resumen Prodcuto: 
Nombre: {nombre_producto}
Precio: ${precio}
Stock: {stock}
Descuento: {descuento_disponible}""")


#La variable almacena una lista de precios
precios = [20.00, 130.00, 140.00, 50.00,170.00]

#Se recorre cada precio para saber si es caro o económico
for precio in precios:
    if precio > 100:
        print(f"{precio} es Caro")
    else:
        print(f"{precio} es Económico")

#Se creo una lista para almacenar diccionarios que contienen productos

almacen = {
    "Suavitel": 5,
    "Jabon": 10
}

# Se agrega un producto al diccionario almacen
producto = "Carne"
almacen[producto] = 4

# Imprime la información del producto usando la variable
print(f"El Stock de {producto} es de {almacen["Carne"]}")



#Funcion dedicada a retornar suma total de los productos
# La cantidad de elementos recibidos y el promedio de los mismos
def resumen_estadistico(numeros):
    total = 0

    cantidad_elementos = len(numeros)

    for numero in numeros:
        total += numero

    promedio = total / cantidad_elementos

    return {"Suma_total":total, "Promedio":promedio, "Cantidad":cantidad_elementos}

#Se llama a la función y a la vez la varible almacena la respeusta
#devuelta por la función
resultado = resumen_estadistico([10, 20, 30])
print(resultado)
