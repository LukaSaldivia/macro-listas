def generate_config_grupos_json(grupos):
    """
    Si no hay creado un grupos.json en web/config, crearlo con la siguiente estructura

    {
      "Nombre del grupo": {
        "sin_tacc": false,
        "color": false,
        "img": false
      }
    }

    """
    import os
    import json

    ruta_config = "./web/config/grupos.json"

    # Verificar si el archivo ya existe
    if os.path.exists(ruta_config):
        print(f"El archivo {ruta_config} ya existe. No se sobrescribirá.")
        return

    # Crear la estructura del JSON
    grupos_config = {}
    for grupo in grupos:
      nombre_grupo = grupos[grupo]
      grupos_config[nombre_grupo] = {
        "sin_tacc": False,
        "color": False,
        "img": False
      }

    # Guardar el JSON en el archivo
    with open(ruta_config, 'w', encoding='utf-8') as f:
        json.dump(grupos_config, f, ensure_ascii=False, indent=4)

    print(f"Archivo {ruta_config} creado con éxito.")

def generate_config_articulos_json(articulos):
    """
    Si no hay creado un articulos.json en web/config, crearlo con la siguiente estructura

    {
      "Código del artículo:Nombre del articulo": {
        "sin_tacc": false,
        "color": false,
        "img": false
      }
    }

    """
    import os
    import json

    ruta_config = "./web/config/articulos.json"

    # Verificar si el archivo ya existe
    if os.path.exists(ruta_config):
        print(f"El archivo {ruta_config} ya existe. No se sobrescribirá.")
        return

    # Crear la estructura del JSON
    articulos_config = {}
    for codigo_articulo, data in articulos.items():
      nombre_articulo = data.get("nombre", "Desconocido")
      articulos_config[f"{codigo_articulo}:{nombre_articulo}"] = {
        "sin_tacc": False,
        "img": False
      }

    # Guardar el JSON en el archivo
    with open(ruta_config, 'w', encoding='utf-8') as f:
        json.dump(articulos_config, f, ensure_ascii=False, indent=4)

    print(f"Archivo {ruta_config} creado con éxito.")