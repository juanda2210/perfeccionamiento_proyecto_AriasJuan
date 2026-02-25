import json

RUTA = "data/database.json"

def load_data():
    try:
        with open(RUTA, "r") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        return {}

def save_data(data):
    with open(RUTA, "w") as archivo:
        json.dump(data, archivo, indent=4)