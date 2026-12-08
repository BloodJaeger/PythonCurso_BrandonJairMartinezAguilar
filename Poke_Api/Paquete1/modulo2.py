import json

def saveDataJson(data: dict, filename: str) -> None:
    try:
        path = f"{filename}"
        with open(path, 'w') as jsonFile:
            json.dump(data, jsonFile, indent=4)
            print(f"Datos guardados en el archivo: {filename}")
    except IOError as e:
        print("Error al guardar los datos: {e}")

def loadDataJson(filename: str) -> dict | None:
    try:
        path = f"{filename}"
        with open(path, 'r') as jsonFile:
            data = json.load(jsonFile)
            return data
    except FileNotFoundError as e:
        print(f"No existe el archivo {filename}")
    except json.JSONDecodeError as e:
        print(f"JSON invalido en {filename}")
    except OSError as e:
        print(f"Error de E/S en {filename}: {e}")
        return None