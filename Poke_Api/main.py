from Paquete1 import modulo1
from Paquete1 import modulo2 as jsonUtils
from Paquete2.modulo2 import printColoredMessage, logger, logger_w
from Paquete2.modulo2 import DatosPokemonError


def main():
    try:
        resultado = modulo1.obtener_datos("https://pokeapi.co/api/v2/pokemon/1")

        if resultado:
            printColoredMessage("Datos obtenidos exitosamente: ", color='green')
            printColoredMessage(f"Pokemon: {resultado['name']}", color='yellow')
            printColoredMessage(f"Altura: {resultado['height']}", color='yellow')
            printColoredMessage(f"Peso: {resultado['weight']}", color='yellow')

            jsonUtils.saveDataJson(resultado, 'data.json')

        loadData = jsonUtils.loadDataJson('data.json')

        if loadData:
            printColoredMessage("Datos cargados del archivo Json", "blue")
            printColoredMessage(f"URL habilidades: {loadData['abilities'][0]['ability']['url']}", color = 'magenta')

        logger("La ejecucion fue correcta")
        logger_w("Cuidado!")
    except DatosPokemonError as e:
        printColoredMessage(f"Error: {e}", color="red")

if __name__ == "__main__":
    main()