from pathlib import Path  # Importa Path para manejar rutas de carpetas y archivos.

import csv  # Importa csv para leer el archivo CSV aunque tenga comillas o separadores.

import pandas as pd  # Importa pandas para guardar los datos en forma de tabla.

import joblib  # Importa joblib para guardar modelos entrenados.

from sklearn.feature_extraction.text import TfidfVectorizer  # Importa TF-IDF para convertir texto en números.

from sklearn.naive_bayes import MultinomialNB  # Importa Naive Bayes para clasificar texto.

from sklearn.pipeline import Pipeline  # Importa Pipeline para unir TF-IDF y el clasificador.

from sklearn.model_selection import train_test_split  # Importa train_test_split para separar entrenamiento y prueba.

from sklearn.metrics import accuracy_score  # Importa accuracy_score para medir la precisión del modelo.

from sklearn.metrics import classification_report  # Importa classification_report para generar un reporte del modelo.


def obtener_ruta_base():  # Define una función para obtener la carpeta principal del proyecto.
    return Path(__file__).resolve().parent.parent  # Devuelve la ruta de SACQ_PROYECTO_FINAL.


def obtener_ruta_csv():  # Define una función para obtener la ruta del archivo CSV.
    return obtener_ruta_base() / "data" / "quejas_servicios_publicos.csv"  # Devuelve la ruta del dataset.


def obtener_carpeta_modelos():  # Define una función para obtener la carpeta donde se guardarán los modelos.
    return obtener_ruta_base() / "modelos"  # Devuelve la ruta de la carpeta modelos.


def obtener_ruta_reporte_modelo():  # Define una función para obtener la ruta del reporte del entrenamiento.
    return obtener_ruta_base() / "resultados" / "reporte_modelo.txt"  # Devuelve la ruta del reporte.


def leer_contenido_csv():  # Define una función para leer el contenido del CSV.
    ruta_csv = obtener_ruta_csv()  # Guarda la ruta del archivo CSV.

    if not ruta_csv.exists():  # Verifica si el archivo CSV no existe.
        print("Error: no se encontro el archivo quejas_servicios_publicos.csv")  # Muestra mensaje de error.
        return ""  # Devuelve texto vacío.

    try:  # Intenta leer el archivo con codificación UTF-8.
        return ruta_csv.read_text(encoding="utf-8-sig")  # Lee el contenido del archivo.
    except UnicodeDecodeError:  # Captura error si el archivo tiene otra codificación.
        return ruta_csv.read_text(encoding="latin-1", errors="ignore")  # Lee el archivo usando latin-1.


def limpiar_linea(linea):  # Define una función para limpiar cada línea del CSV.
    linea = linea.strip()  # Quita espacios al inicio y al final.
    linea = linea.replace("\t", "")  # Quita tabulaciones si existen.

    if linea.startswith('"') and linea.endswith('"'):  # Verifica si toda la línea está encerrada entre comillas.
        linea = linea[1:-1]  # Quita las comillas externas.

    linea = linea.replace('""', '"')  # Reemplaza comillas dobles repetidas por comillas normales.
    return linea  # Devuelve la línea limpia.


def leer_dataset():  # Define una función para leer el dataset y convertirlo en tabla.
    contenido = leer_contenido_csv()  # Lee todo el contenido del archivo CSV.
    filas_limpias = []  # Crea una lista para guardar las filas procesadas.
    lineas = contenido.splitlines()  # Divide el contenido en líneas.

    for numero_linea, linea in enumerate(lineas):  # Recorre cada línea del archivo con su número.
        if numero_linea == 0:  # Verifica si la línea es el encabezado.
            continue  # Salta el encabezado.

        if linea.strip() == "":  # Verifica si la línea está vacía.
            continue  # Salta la línea vacía.

        linea_limpia = limpiar_linea(linea)  # Limpia la línea actual.

        try:  # Intenta leer la línea como CSV.
            fila = next(csv.reader([linea_limpia], delimiter=",", quotechar='"'))  # Separa la línea por comas respetando comillas.

            if len(fila) >= 6:  # Verifica si la fila tiene las seis columnas necesarias.
                registro = {  # Crea un diccionario para guardar la fila.
                    "id": fila[0].strip(),  # Guarda el id.
                    "comentario": fila[1].strip(),  # Guarda el comentario.
                    "categoria": fila[2].strip(),  # Guarda la categoría.
                    "sentimiento": fila[3].strip(),  # Guarda el sentimiento.
                    "urgencia": fila[4].strip(),  # Guarda la urgencia.
                    "area": fila[5].strip()  # Guarda el área.
                }  # Termina el diccionario.

                filas_limpias.append(registro)  # Agrega el registro a la lista.
        except Exception as error:  # Captura cualquier error al leer una fila.
            print("No se pudo leer una fila del CSV.")  # Muestra mensaje de error.
            print("Linea:", linea_limpia)  # Muestra la línea que causó el error.
            print("Error:", error)  # Muestra el error.

    datos = pd.DataFrame(filas_limpias)  # Convierte la lista de registros en una tabla de pandas.
    return datos  # Devuelve la tabla.


def crear_modelo():  # Define una función para crear el modelo de clasificación.
    modelo = Pipeline([  # Crea un flujo de trabajo para texto.
        ("tfidf", TfidfVectorizer(lowercase=True, strip_accents="unicode", ngram_range=(1, 2))),  # Convierte texto en números usando palabras y pares de palabras.
        ("clasificador", MultinomialNB())  # Clasifica el texto usando Naive Bayes.
    ])  # Termina el pipeline.

    return modelo  # Devuelve el modelo creado.


def entrenar_un_modelo(datos, columna_objetivo, nombre_archivo, reporte):  # Define una función para entrenar un modelo específico.
    textos = datos["comentario"].astype(str)  # Toma los comentarios como datos de entrada.
    etiquetas = datos[columna_objetivo].astype(str)  # Toma la columna objetivo como etiquetas.

    x_entrenamiento, x_prueba, y_entrenamiento, y_prueba = train_test_split(  # Divide los datos en entrenamiento y prueba.
        textos,  # Envía los comentarios.
        etiquetas,  # Envía las etiquetas.
        test_size=0.25,  # Usa el 25% de datos para prueba.
        random_state=42  # Fija la semilla para que el resultado sea repetible.
    )  # Termina la división de datos.

    modelo = crear_modelo()  # Crea un modelo nuevo.
    modelo.fit(x_entrenamiento, y_entrenamiento)  # Entrena el modelo con los datos de entrenamiento.

    predicciones = modelo.predict(x_prueba)  # Predice las etiquetas de los datos de prueba.
    precision = accuracy_score(y_prueba, predicciones)  # Calcula la precisión del modelo.

    carpeta_modelos = obtener_carpeta_modelos()  # Obtiene la carpeta donde se guardarán los modelos.
    carpeta_modelos.mkdir(exist_ok=True)  # Crea la carpeta modelos si no existe.

    ruta_modelo = carpeta_modelos / nombre_archivo  # Crea la ruta completa del modelo.
    joblib.dump(modelo, ruta_modelo)  # Guarda el modelo entrenado en un archivo.

    reporte.append("========================================")  # Agrega separador al reporte.
    reporte.append("Modelo entrenado para: " + columna_objetivo)  # Agrega el nombre de la columna entrenada.
    reporte.append("Archivo generado: " + str(ruta_modelo))  # Agrega la ruta del modelo guardado.
    reporte.append("Cantidad de datos usados: " + str(len(datos)))  # Agrega la cantidad total de datos.
    reporte.append("Datos de entrenamiento: " + str(len(x_entrenamiento)))  # Agrega la cantidad de entrenamiento.
    reporte.append("Datos de prueba: " + str(len(x_prueba)))  # Agrega la cantidad de prueba.
    reporte.append("Precision del modelo: " + str(round(precision, 4)))  # Agrega la precisión.
    reporte.append("")  # Agrega una línea vacía.
    reporte.append("Reporte de clasificacion:")  # Agrega título del reporte de clasificación.
    reporte.append(classification_report(y_prueba, predicciones, zero_division=0))  # Agrega el reporte de clasificación.
    reporte.append("")  # Agrega una línea vacía.

    print("Modelo guardado:", ruta_modelo)  # Muestra la ruta del modelo guardado.
    print("Precision", columna_objetivo + ":", round(precision, 4))  # Muestra la precisión obtenida.


def guardar_reporte(reporte):  # Define una función para guardar el reporte del entrenamiento.
    ruta_reporte = obtener_ruta_reporte_modelo()  # Obtiene la ruta del reporte.
    ruta_reporte.parent.mkdir(exist_ok=True)  # Crea la carpeta resultados si no existe.
    ruta_reporte.write_text("\n".join(reporte), encoding="utf-8")  # Guarda el reporte como texto.


def entrenar_modelos():  # Define la función principal para entrenar todos los modelos.
    datos = leer_dataset()  # Lee el dataset completo.

    if datos.empty:  # Verifica si el dataset está vacío.
        print("Error: el dataset esta vacio o no se pudo leer.")  # Muestra error.
        return  # Termina la función.

    reporte = []  # Crea una lista para guardar el contenido del reporte.
    reporte.append("REPORTE DE ENTRENAMIENTO DE MODELOS SACQ")  # Agrega el título del reporte.
    reporte.append("========================================")  # Agrega separador.
    reporte.append("Total de registros leidos: " + str(len(datos)))  # Agrega total de registros.
    reporte.append("Modelo usado: TfidfVectorizer + MultinomialNB")  # Agrega el tipo de modelo usado.
    reporte.append("")  # Agrega una línea vacía.

    entrenar_un_modelo(datos, "categoria", "modelo_categoria.pkl", reporte)  # Entrena modelo para categoría.
    entrenar_un_modelo(datos, "sentimiento", "modelo_sentimiento.pkl", reporte)  # Entrena modelo para sentimiento.
    entrenar_un_modelo(datos, "urgencia", "modelo_urgencia.pkl", reporte)  # Entrena modelo para urgencia.
    entrenar_un_modelo(datos, "area", "modelo_area.pkl", reporte)  # Entrena modelo para área.

    guardar_reporte(reporte)  # Guarda el reporte del entrenamiento.

    print("Entrenamiento finalizado correctamente.")  # Muestra mensaje final.
    print("Reporte generado en resultados/reporte_modelo.txt")  # Muestra ubicación del reporte.


if __name__ == "__main__":  # Verifica si el archivo se ejecuta directamente.
    entrenar_modelos()  # Ejecuta el entrenamiento de todos los modelos.