from pathlib import Path  # Importa Path para manejar rutas de carpetas y archivos.

import sys  # Importa sys para recibir texto desde la consola.

import joblib  # Importa joblib para cargar los modelos entrenados.


def obtener_ruta_base():  # Define una funcion para obtener la carpeta principal del proyecto.
    return Path(__file__).resolve().parent.parent  # Devuelve la ruta de SACQ_PROYECTO_FINAL.


def obtener_carpeta_modelos():  # Define una funcion para obtener la carpeta modelos.
    return obtener_ruta_base() / "modelos"  # Devuelve la ruta de la carpeta modelos.


def obtener_ruta_resultados():  # Define una funcion para obtener la carpeta resultados.
    return obtener_ruta_base() / "resultados"  # Devuelve la ruta de la carpeta resultados.


def obtener_ruta_entrada():  # Define una funcion para obtener la ruta de entrada_python.txt.
    return obtener_ruta_resultados() / "entrada_python.txt"  # Devuelve la ruta del archivo de entrada.


def obtener_ruta_salida_modelo():  # Define una funcion para obtener la ruta de salida_modelo.txt.
    return obtener_ruta_resultados() / "salida_modelo.txt"  # Devuelve la ruta del archivo de salida del modelo.


def cargar_modelo(nombre_archivo):  # Define una funcion para cargar un modelo entrenado.
    ruta_modelo = obtener_carpeta_modelos() / nombre_archivo  # Crea la ruta completa del modelo.

    if not ruta_modelo.exists():  # Verifica si el archivo del modelo no existe.
        raise FileNotFoundError("No se encontro el modelo: " + str(ruta_modelo))  # Lanza error si falta el modelo.

    modelo = joblib.load(ruta_modelo)  # Carga el modelo entrenado desde el archivo .pkl.
    return modelo  # Devuelve el modelo cargado.


def leer_comentario_desde_archivo():  # Define una funcion para leer el comentario desde entrada_python.txt.
    ruta_entrada = obtener_ruta_entrada()  # Obtiene la ruta del archivo de entrada.

    if ruta_entrada.exists():  # Verifica si el archivo existe.
        return ruta_entrada.read_text(encoding="utf-8").strip()  # Lee y devuelve el comentario.

    return ""  # Devuelve texto vacio si no existe el archivo.


def generar_recomendacion(area, categoria, urgencia):  # Define una funcion para generar una recomendacion.
    if urgencia == "Alta" and area == "Agua":  # Verifica si la urgencia es alta y el area es agua.
        return "Priorizar revision del servicio de agua y registrar atencion inmediata."  # Devuelve recomendacion para agua.

    if urgencia == "Alta" and area == "Limpieza":  # Verifica si la urgencia es alta y el area es limpieza.
        return "Priorizar recojo o limpieza de la zona reportada."  # Devuelve recomendacion para limpieza.

    if urgencia == "Alta" and area == "Transporte":  # Verifica si la urgencia es alta y el area es transporte.
        return "Derivar el caso al area de fiscalizacion de transporte."  # Devuelve recomendacion para transporte.

    if area == "Agua":  # Verifica si el area es agua.
        return "Registrar la queja y verificar el estado del servicio de agua."  # Devuelve recomendacion general de agua.

    if area == "Transporte":  # Verifica si el area es transporte.
        return "Registrar la queja y revisar el cumplimiento de rutas y tarifas."  # Devuelve recomendacion general de transporte.

    if area == "Limpieza":  # Verifica si el area es limpieza.
        return "Registrar la queja y programar revision del servicio de limpieza."  # Devuelve recomendacion general de limpieza.

    return "Registrar la queja y derivarla al area correspondiente."  # Devuelve recomendacion general.


def analizar_con_modelo(comentario):  # Define una funcion para analizar un comentario usando modelos entrenados.
    modelo_categoria = cargar_modelo("modelo_categoria.pkl")  # Carga el modelo de categoria.
    modelo_sentimiento = cargar_modelo("modelo_sentimiento.pkl")  # Carga el modelo de sentimiento.
    modelo_urgencia = cargar_modelo("modelo_urgencia.pkl")  # Carga el modelo de urgencia.
    modelo_area = cargar_modelo("modelo_area.pkl")  # Carga el modelo de area.

    textos = [comentario]  # Coloca el comentario dentro de una lista porque sklearn espera una lista de textos.

    categoria = modelo_categoria.predict(textos)[0]  # Predice la categoria del comentario.
    sentimiento = modelo_sentimiento.predict(textos)[0]  # Predice el sentimiento del comentario.
    urgencia = modelo_urgencia.predict(textos)[0]  # Predice la urgencia del comentario.
    area = modelo_area.predict(textos)[0]  # Predice el area responsable del comentario.

    recomendacion = generar_recomendacion(area, categoria, urgencia)  # Genera una recomendacion segun el resultado.

    return categoria, sentimiento, urgencia, area, recomendacion  # Devuelve todos los resultados.


def guardar_salida(resultado):  # Define una funcion para guardar la salida del modelo.
    ruta_salida = obtener_ruta_salida_modelo()  # Obtiene la ruta de salida_modelo.txt.
    ruta_salida.parent.mkdir(exist_ok=True)  # Crea la carpeta resultados si no existe.
    ruta_salida.write_text(resultado, encoding="utf-8")  # Escribe el resultado en el archivo.


def preparar_resultado(comentario):  # Define una funcion para preparar el resultado final.
    if comentario.strip() == "":  # Verifica si el comentario esta vacio.
        return "Error|Error|Error|Error|No se recibio comentario para analizar."  # Devuelve mensaje de error.

    categoria, sentimiento, urgencia, area, recomendacion = analizar_con_modelo(comentario)  # Analiza el comentario con modelos.

    resultado = categoria + "|" + sentimiento + "|" + urgencia + "|" + area + "|" + recomendacion  # Une el resultado con separadores.
    return resultado  # Devuelve el resultado final.


if __name__ == "__main__":  # Verifica si el archivo se ejecuta directamente.
    if len(sys.argv) > 1:  # Verifica si se envio comentario por consola.
        comentario = " ".join(sys.argv[1:])  # Une las palabras enviadas por consola.
    else:  # Si no se envio comentario por consola.
        comentario = leer_comentario_desde_archivo()  # Lee el comentario desde entrada_python.txt.

    salida = preparar_resultado(comentario)  # Prepara el resultado del analisis.
    guardar_salida(salida)  # Guarda el resultado en salida_modelo.txt.
    print(salida)  # Muestra el resultado en consola.