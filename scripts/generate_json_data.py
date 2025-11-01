import csv
from collections import defaultdict
from utils.dates import generar_fecha_actual, generar_fecha_anterior, esta_dentro_de_fecha

def cargar_precios(csv_lispr1):
    """
    Carga los articulos y sus precios desde LISPR1.csv
    Devuelve un diccionario:
        id_articulo -> { 
            fecha_modificacion: dd-mm-yyyy,
            precios: {
                lista_codigo: precio,
                ...
            }
           }

    "LISPCOD" -> identificador de lista de precios
    "LISPARTICO" -> código de artículo
    "LISPPREC" -> precio
    "LISPFECMOD" -> fecha de modificación

    1: Lista Mayorista
    2: Lista Minorista
    91: Precio de costo

    """
    articulos = {}

    with open(csv_lispr1, newline='', encoding='utf-8') as f:
        lector = csv.DictReader(f)
        for fila in lector:
            lista = fila.get('LISPCOD', '').strip()
            id_articulo = fila.get('LISPARTICO', '').strip()
            precio = fila.get('LISPPREC', '').strip()
            fechaMod = fila.get('LISPFECMOD', '').strip()


            if not articulos.get(id_articulo):
                articulos[id_articulo] = {
                    "fecha_modificacion": fechaMod,
                    "precios": {}
                }

            if lista and id_articulo and precio:
                articulos[id_articulo]["precios"][lista] = precio

    return articulos


    """
    Genera un diccionario:
        nombre_articulo -> { "Cliente:id_cliente": cantidad_total }
    """

    articulo_clientes = defaultdict(lambda: defaultdict(int))

    for id_pedido, cliente in pedidos.items():
        for id_articulo, cantidad in relacion.get(id_pedido, []):
            nombre_articulo = articulos.get(id_articulo)
            if nombre_articulo:
                clave_cliente = cliente
                articulo_clientes[nombre_articulo][clave_cliente] += cantidad

    return {articulo: dict(clientes) for articulo, clientes in articulo_clientes.items()}

def cargar_articulos(csv_articu):
    """
    Carga los artículos desde articu.csv con información básica
    - Identificador (ARTICOD)
    - Nombre (ARTIDESC)
    - Grupo de venta (ARTIGRUVTA)
    - Por unidad o por kilo (ARTIUNKG)
    - Factor (ARTIFACTOR)
    - [Tolerancia minima] (ARTIKGRMIN)
    - [Tolerancia maxima] (ARTIKGRMAX)
    """

    articulos = {}

    with open(csv_articu, newline='', encoding='utf-8') as f:
        lector = csv.DictReader(f)
        for fila in lector:
            id_articulo = fila.get('ARTICOD', '').strip()
            nombre = fila.get('ARTIDESC', '').strip()
            grupo_venta = fila.get('ARTIGRUVTA', '').strip()
            unidad_kilo = fila.get('ARTIUNKG', '').strip()
            factor = fila.get('ARTIFACTOR', '').strip()
            tolerancia_min = fila.get('ARTIKGRMIN', '').strip()
            tolerancia_max = fila.get('ARTIKGRMAX', '').strip()

            ids_prohibidos = ["2"]

            if id_articulo in ids_prohibidos:
                continue
            articulos[id_articulo] = {
                "nombre": nombre,
                "grupo_venta": grupo_venta,
                "unidad_kilo": unidad_kilo,
                "factor": factor,
                "tolerancia_min": tolerancia_min,
                "tolerancia_max": tolerancia_max
            }

    return articulos

def cargar_grupos(csv_grupos):
    """
    Carga los grupos de venta desde gruvta.csv
    Devuelve un diccionario:
        codigo_grupo -> descripcion_grupo
    """
    grupos = {}

    with open(csv_grupos, newline='', encoding='utf-8') as f:
        lector = csv.DictReader(f)
        for fila in lector:
            codigo = fila.get('GRUVTACOD', '').strip()
            descripcion = fila.get('GRUVTATXT', '').strip()
            if codigo:
                grupos[codigo] = descripcion

    return grupos

def generar_listas(precios, articulos, grupos, dias):
    """
    Genera un diccionario de listas de precios
    
    listas = {
    
    "1" : {
        "nombre_grupo" : {
            "id_articulo" : {
                "precio": precio,
                "modificado": True || False,
                "factor" : factor,
                "unidad_kilo": unidad_kilo,
                "peso_promedio": (tolerancia_min+tolerancia_max)/2
            },
            ...
        },
        ...
    },
    "2" : {
        ...
        },

        ...
    }

    
    Usar parámetro 'dias' para determinar si el artículo fue modificado en los últimos 'dias' días.

    """

    listas = {}

    for id_articulo, datos in precios.items():
        fecha_modificacion = datos.get("fecha_modificacion", "")
        precios_articulo = datos.get("precios", {})

        articulo_info = articulos.get(id_articulo, {})
        factor = articulo_info.get("factor", 1)
        unidad_kilo = articulo_info.get("unidad_kilo", "U")
        tolerancia_min = articulo_info.get("tolerancia_min", 0)
        tolerancia_max = articulo_info.get("tolerancia_max", 0)
        grupo_venta = articulo_info.get("grupo_venta", "")
        nombre_articulo = articulo_info.get("nombre", "")

        nombre_grupo = grupos.get(grupo_venta, "Sin Grupo")



        for lista_codigo, precio in precios_articulo.items():
            if lista_codigo not in listas:
                listas[lista_codigo] = {}

            if nombre_grupo not in listas[lista_codigo]:
                listas[lista_codigo][nombre_grupo] = {}

            listas[lista_codigo][nombre_grupo][id_articulo] = {
                "nombre_articulo": nombre_articulo,
                "precio": precio,
                "modificado": esta_dentro_de_fecha(generar_fecha_actual(), fecha_modificacion, dias),
                "factor": factor,
                "unidad_kilo": unidad_kilo,
                "peso_promedio": round((float(tolerancia_min)+float(tolerancia_max))/2, 1)
            }



    return listas