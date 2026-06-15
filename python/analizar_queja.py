import sys  # Importa sys para recibir argumentos enviados desde la consola o desde C++.
from pathlib import Path  # Importa Path para manejar rutas de archivos de forma ordenada.
from clasificador_reglas import analizar_queja as analizar_por_reglas  # Importa la funcion principal del clasificador por reglas.

def obtener_ruta_base():  # Define una funcion para obtener la carpeta principal del proyecto.
    return Path(__file__).resolve().parent.parent  # Devuelve la ruta de SACQ_PROYECTO_FINAL.

def leer_comentario_desde_archivo():  # Define una funcion para leer el comentario desde un archivo temporal.
    ruta_base = obtener_ruta_base()  # Obtiene la ruta principal del proyecto.
    ruta_entrada = ruta_base / "resultados" / "entrada_python.txt"  # Crea la ruta del archivo de entrada.
    if ruta_entrada.exists():  # Verifica si el archivo de entrada existe.
        return ruta_entrada.read_text(encoding="utf-8").strip()  # Lee el comentario y elimina espacios sobrantes.
    return ""  # Devuelve texto vacio si el archivo no existe.

def guardar_salida(resultado):  # Define una funcion para guardar el resultado en un archivo.
    ruta_base = obtener_ruta_base()  # Obtiene la ruta principal del proyecto.
    ruta_salida = ruta_base / "resultados" / "salida_python.txt"  # Crea la ruta del archivo de salida.
    ruta_salida.parent.mkdir(exist_ok=True)  # Crea la carpeta resultados si no existe.
    ruta_salida.write_text(resultado, encoding="utf-8")  # Guarda el resultado en el archivo de salida.

def preparar_resultado(comentario):  # Define una funcion para analizar el comentario y preparar el texto final.
    if comentario.strip() == "":  # Verifica si el comentario esta vacio.
        return "Error|Error|Error|Error|No se recibio comentario para analizar."  # Devuelve un mensaje de error.
    categoria, sentimiento, urgencia, area, recomendacion = analizar_por_reglas(comentario)  # Analiza la queja usando reglas.
    resultado = categoria + "|" + sentimiento + "|" + urgencia + "|" + area + "|" + recomendacion  # Une los resultados con barras.
    return resultado  # Devuelve el resultado final.

if __name__ == "__main__":  # Verifica si este archivo se esta ejecutando directamente.
    if len(sys.argv) > 1:  # Verifica si el comentario fue enviado por consola.
        comentario = " ".join(sys.argv[1:])  # Une todas las palabras recibidas como comentario.
    else:  # Se ejecuta si no se envio comentario por consola.
        comentario = leer_comentario_desde_archivo()  # Lee el comentario desde el archivo de entrada.
    salida = preparar_resultado(comentario)  # Analiza el comentario y prepara la salida.
    guardar_salida(salida)  # Guarda la salida en resultados/salida_python.txt.
    print(salida)  # Imprime la salida para verla en consola o capturarla desde C++.