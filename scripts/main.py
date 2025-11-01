import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Si se pasó un argumento, usarlo; si no, usar 7
dias = int(sys.argv[1]) if len(sys.argv) > 1 else 7

print(f"Días recibidos: {dias}")

import json
from copy_and_convert import copiar_archivo, convertir_a_csv
from generate_json_data import cargar_precios, cargar_articulos, cargar_grupos, generar_listas
from utils.print_json import print_json
from utils.dates import generar_fecha_actual
from utils.generate_json import generate_config_grupos_json, generate_config_articulos_json

def main():
    ruta_articu = r"C:\test\articu.dbf"
    ruta_lispr1 = r"C:\test\LISPR1.DBF"
    ruta_gruvta = r"C:\test\GRUVTA.DBF"


    # Rutas locales dentro del proyecto
    dbf_local_articu = "./data/input/articu.dbf"
    dbf_local_lispr1 = "./data/input/LISPR1.DBF"
    dbf_local_gruvta = "./data/input/GRUVTA.DBF"

    csv_salida_articu = "./data/output/articu.csv"
    csv_salida_lispr1 = "./data/output/LISPR1.csv"
    csv_salida_gruvta = "./data/output/GRUVTA.csv"

    # Procesamiento
    print("Copiando y convirtiendo archivos...")

    copiar_archivo(ruta_articu, dbf_local_articu)
    convertir_a_csv(dbf_local_articu, csv_salida_articu)

    copiar_archivo(ruta_lispr1, dbf_local_lispr1)
    convertir_a_csv(dbf_local_lispr1, csv_salida_lispr1)

    copiar_archivo(ruta_gruvta, dbf_local_gruvta)
    convertir_a_csv(dbf_local_gruvta, csv_salida_gruvta)

    print("\nConversión completada con éxito.")
    print(f"Archivos CSV generados en: ./data/output/")

    precios = cargar_precios(csv_salida_lispr1)

    articulos = cargar_articulos(csv_salida_articu)

    grupos = cargar_grupos(csv_salida_gruvta)

    # Guardar una copia estructurada detallada en utils.grupos_json.py
    generate_config_grupos_json(grupos)

    # Guardar una copia estructurada detallada en utils.articulos_json.py
    generate_config_articulos_json(articulos)

    print("\nDatos JSON generados con éxito.")


    # Generar listas de precios

    listas = generar_listas(precios, articulos, grupos, dias)

    # Ahora hay que guardar las listas generadas la carpeta web/

    # En mayorista, la lista "1" como lista.json dentro de data/ sin el grupo "OTRAS COMPRAS" y otros más

    filtros_grupo = ["OTRAS COMPRAS", "POZZI", "Sierras", "Il Molise", "Buenas Sierras", "Spalen"]
    lista_mayorista = listas.get("1", {})
    lista_filtrada = {"FECHA": generar_fecha_actual("%d-%m-%Y")}

    for grupo_nombre, articulos in lista_mayorista.items():
        if not any(filtro.lower() in grupo_nombre.lower() for filtro in filtros_grupo):
            lista_filtrada[grupo_nombre] = articulos

    with open("./web/mayorista/data/lista.json", "w", encoding="utf-8") as f:
        json.dump(lista_filtrada, f, ensure_ascii=False, indent=4)

    # En minorista, la lista "2" como lista.json dentro de data/

    lista_minorista = listas.get("2", {})
    lista_minorista["FECHA"] = generar_fecha_actual("%d-%m-%Y")

    with open("./web/minorista/data/lista.json", "w", encoding="utf-8") as f:
        json.dump(lista_minorista, f, ensure_ascii=False, indent=4)

    # En ventas_minorista, la lista "2" reducida según un arreglo de filtro como lista.json dentro de data/
    filtros_grupo = ["Peipo", "Quesada", "Emezeta", "Dulcor", "Calchaqui", "Paladini", "Cris Jor", "Don Luis", "Lopardo", "Productos W", "Arrodul"]

    lista_minorista = listas.get("2", {})
    lista_filtrada = {"FECHA": generar_fecha_actual("%d-%m-%Y")}

    for grupo_nombre, articulos in lista_minorista.items():
        if any(filtro.lower() in grupo_nombre.lower() for filtro in filtros_grupo):
            lista_filtrada[grupo_nombre] = articulos

    with open("./web/ventas_minorista/data/lista.json", "w", encoding="utf-8") as f:
        json.dump(lista_filtrada, f, ensure_ascii=False, indent=4)

    

if __name__ == "__main__":
    main()
