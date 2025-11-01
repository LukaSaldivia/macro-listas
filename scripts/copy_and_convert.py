import os
import shutil
from dbfread import DBF
import csv

def copiar_archivo(origen, destino):
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    shutil.copy(origen, destino)
    print(f"Archivo copiado a: {destino}")

def convertir_a_csv(dbf_path, csv_path):
    print(f"Convirtiendo {os.path.basename(dbf_path)} a CSV...")
    tabla = DBF(dbf_path, load=True)
    os.makedirs(os.path.dirname(csv_path), exist_ok=True)
    with open(csv_path, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(tabla.field_names)
        for record in tabla:
            writer.writerow([record[campo] for campo in tabla.field_names])
    print(f"Archivo convertido: {csv_path}")
