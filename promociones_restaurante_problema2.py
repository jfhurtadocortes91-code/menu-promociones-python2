# ============================================
# SISTEMA DE PROMOCIONES - MENÚ RESTAURANTE
# ============================================

# CONSTANTES
DESCUENTO = 0.15
CATEGORIA_OBJETIVO = "Comida"
UMBRAL_PRECIO = 20000

# MATRIZ (ARREGLO BIDIMENSIONAL)
# [Nombre del Producto, Categoría, Precio Base]

menu_restaurante = [
    ["Hamburguesa Especial", "Comida", 25000],
    ["Pizza Personal", "Comida", 30000],
    ["Jugo Natural", "Bebida", 12000],
    ["Café Latte", "Bebida", 18000],
    ["Helado", "Postre", 15000],
    ["Bandeja Paisa", "Comida", 35000]
]

# ============================================
# FUNCIÓN
# Calcula el precio final aplicando descuento
# ============================================

def calcular_precio_final(categoria, precio_base):
    
    # ESTRUCTURA DE CONTROL
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        
        descuento_aplicado = precio_base * DESCUENTO
        precio_final = precio_base - descuento_aplicado
        
    else:
        precio_final = precio_base

    return precio_final


# ============================================
# PROCEDIMIENTO
# Muestra la información del menú
# ============================================

def mostrar_menu():

    print("==============================================")
    print("     MENÚ DEL RESTAURANTE CON PROMOCIÓN")
    print("==============================================")

    # ESTRUCTURA REPETITIVA
    for producto in menu_restaurante:

        # VARIABLES
        nombre = producto[0]
        categoria = producto[1]
        precio_base = producto[2]

        # LLAMADO A LA FUNCIÓN
        precio_final = calcular_precio_final(categoria, precio_base)

        # SALIDA DE DATOS
        print("\nProducto:", nombre)
        print("Categoría:", categoria)
        print("Precio Base: $", precio_base)
        print("Precio Final: $", round(precio_final))


# ============================================
# PROGRAMA PRINCIPAL
# ============================================

mostrar_menu()