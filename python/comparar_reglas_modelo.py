from pathlib import Path  # Importa Path para trabajar con rutas de archivos y carpetas.

import csv  # Importa csv para leer el archivo CSV.

from clasificador_reglas import analizar_queja  # Importa el clasificador por reglas.

from analizar_modelo import analizar_con_modelo  # Importa el clasificador con modelo entrenado.


def obtener_ruta_base():  # Define una funcion para obtener la carpeta principal del proyecto.
    return Path(__file__).resolve().parent.parent  # Devuelve la ruta de SACQ_PROYECTO_FINAL.


def obtener_ruta_csv():  # Define una funcion para obtener la ruta del CSV.
    return obtener_ruta_base() / "data" / "quejas_servicios_publicos.csv"  # Devuelve la ruta del dataset.


def obtener_ruta_reporte():  # Define una funcion para obtener la ruta del reporte de comparacion.
    return obtener_ruta_base() / "resultados" / "reporte_comparacion.txt"  # Devuelve la ruta del reporte.


def leer_contenido_csv():  # Define una funcion para leer el contenido del CSV.
    ruta_csv = obtener_ruta_csv()  # Obtiene la ruta del archivo CSV.

    if not ruta_csv.exists():  # Verifica si el archivo CSV no existe.
        print("Error: no se encontro el archivo CSV.")  # Muestra mensaje de error.
        return ""  # Devuelve texto vacio.

    try:  # Intenta leer el archivo con UTF-8.
        return ruta_csv.read_text(encoding="utf-8-sig")  # Lee y devuelve el contenido.
    except UnicodeDecodeError:  # Captura error si el archivo tiene otra codificacion.
        return ruta_csv.read_text(encoding="latin-1", errors="ignore")  # Lee usando latin-1.


def limpiar_linea(linea):  # Define una funcion para limpiar una linea del CSV.
    linea = linea.strip()  # Quita espacios al inicio y final.
    linea = linea.replace("\t", "")  # Quita tabulaciones.

    if linea.startswith('"') and linea.endswith('"'):  # Verifica si la linea completa esta entre comillas.
        linea = linea[1:-1]  # Quita las comillas externas.

    linea = linea.replace('""', '"')  # Corrige comillas dobles internas.
    return linea  # Devuelve la linea limpia.


def leer_dataset():  # Define una funcion para leer el dataset.
    contenido = leer_contenido_csv()  # Lee el contenido del CSV.
    registros = []  # Crea una lista para guardar registros.
    lineas = contenido.splitlines()  # Divide el archivo en lineas.

    for numero_linea, linea in enumerate(lineas):  # Recorre cada linea con su numero.
        if numero_linea == 0:  # Verifica si es el encabezado.
            continue  # Salta el encabezado.

        if linea.strip() == "":  # Verifica si la linea esta vacia.
            continue  # Salta la linea vacia.

        linea_limpia = limpiar_linea(linea)  # Limpia la linea actual.

        try:  # Intenta leer la linea como CSV.
            fila = next(csv.reader([linea_limpia], delimiter=",", quotechar='"'))  # Separa la linea respetando comillas.

            if len(fila) >= 6:  # Verifica que la fila tenga seis columnas.
                registro = {  # Crea un diccionario para guardar los datos.
                    "id": fila[0].strip(),  # Guarda el id.
                    "comentario": fila[1].strip(),  # Guarda el comentario.
                    "categoria": fila[2].strip(),  # Guarda la categoria real.
                    "sentimiento": fila[3].strip(),  # Guarda el sentimiento real.
                    "urgencia": fila[4].strip(),  # Guarda la urgencia real.
                    "area": fila[5].strip()  # Guarda el area real.
                }  # Termina el diccionario.

                registros.append(registro)  # Agrega el registro a la lista.
        except Exception as error:  # Captura errores al leer una fila.
            print("No se pudo leer una fila.")  # Muestra mensaje.
            print("Error:", error)  # Muestra el error.

    return registros  # Devuelve los registros leidos.


def comparar_resultados():  # Define la funcion principal de comparacion.
    registros = leer_dataset()  # Lee todos los registros del dataset.

    total = len(registros)  # Guarda el total de registros.

    aciertos_reglas_categoria = 0  # Contador de aciertos de reglas en categoria.
    aciertos_reglas_sentimiento = 0  # Contador de aciertos de reglas en sentimiento.
    aciertos_reglas_urgencia = 0  # Contador de aciertos de reglas en urgencia.
    aciertos_reglas_area = 0  # Contador de aciertos de reglas en area.

    aciertos_modelo_categoria = 0  # Contador de aciertos del modelo en categoria.
    aciertos_modelo_sentimiento = 0  # Contador de aciertos del modelo en sentimiento.
    aciertos_modelo_urgencia = 0  # Contador de aciertos del modelo en urgencia.
    aciertos_modelo_area = 0  # Contador de aciertos del modelo en area.

    lineas_reporte = []  # Crea una lista para guardar el reporte.

    lineas_reporte.append("REPORTE DE COMPARACION: REGLAS VS MODELO")  # Agrega titulo.
    lineas_reporte.append("========================================")  # Agrega separador.
    lineas_reporte.append("Total de comentarios evaluados: " + str(total))  # Agrega total.
    lineas_reporte.append("")  # Agrega linea vacia.

    for registro in registros:  # Recorre cada registro del dataset.
        comentario = registro["comentario"]  # Obtiene el comentario.

        categoria_real = registro["categoria"]  # Obtiene la categoria real.
        sentimiento_real = registro["sentimiento"]  # Obtiene el sentimiento real.
        urgencia_real = registro["urgencia"]  # Obtiene la urgencia real.
        area_real = registro["area"]  # Obtiene el area real.

        categoria_regla, sentimiento_regla, urgencia_regla, area_regla, recomendacion_regla = analizar_queja(comentario)  # Analiza con reglas.
        categoria_modelo, sentimiento_modelo, urgencia_modelo, area_modelo, recomendacion_modelo = analizar_con_modelo(comentario)  # Analiza con modelo.

        if categoria_regla == categoria_real:  # Verifica si la regla acerto categoria.
            aciertos_reglas_categoria = aciertos_reglas_categoria + 1  # Suma acierto.

        if sentimiento_regla == sentimiento_real:  # Verifica si la regla acerto sentimiento.
            aciertos_reglas_sentimiento = aciertos_reglas_sentimiento + 1  # Suma acierto.

        if urgencia_regla == urgencia_real:  # Verifica si la regla acerto urgencia.
            aciertos_reglas_urgencia = aciertos_reglas_urgencia + 1  # Suma acierto.

        if area_regla == area_real:  # Verifica si la regla acerto area.
            aciertos_reglas_area = aciertos_reglas_area + 1  # Suma acierto.

        if categoria_modelo == categoria_real:  # Verifica si el modelo acerto categoria.
            aciertos_modelo_categoria = aciertos_modelo_categoria + 1  # Suma acierto.

        if sentimiento_modelo == sentimiento_real:  # Verifica si el modelo acerto sentimiento.
            aciertos_modelo_sentimiento = aciertos_modelo_sentimiento + 1  # Suma acierto.

        if urgencia_modelo == urgencia_real:  # Verifica si el modelo acerto urgencia.
            aciertos_modelo_urgencia = aciertos_modelo_urgencia + 1  # Suma acierto.

        if area_modelo == area_real:  # Verifica si el modelo acerto area.
            aciertos_modelo_area = aciertos_modelo_area + 1  # Suma acierto.

        lineas_reporte.append("ID: " + registro["id"])  # Agrega id.
        lineas_reporte.append("Comentario: " + comentario)  # Agrega comentario.
        lineas_reporte.append("Real: " + categoria_real + " | " + sentimiento_real + " | " + urgencia_real + " | " + area_real)  # Agrega valores reales.
        lineas_reporte.append("Reglas: " + categoria_regla + " | " + sentimiento_regla + " | " + urgencia_regla + " | " + area_regla)  # Agrega resultado de reglas.
        lineas_reporte.append("Modelo: " + categoria_modelo + " | " + sentimiento_modelo + " | " + urgencia_modelo + " | " + area_modelo)  # Agrega resultado del modelo.
        lineas_reporte.append("----------------------------------------")  # Agrega separador.

    lineas_reporte.insert(4, "Aciertos reglas categoria: " + str(aciertos_reglas_categoria) + "/" + str(total))  # Inserta aciertos reglas categoria.
    lineas_reporte.insert(5, "Aciertos reglas sentimiento: " + str(aciertos_reglas_sentimiento) + "/" + str(total))  # Inserta aciertos reglas sentimiento.
    lineas_reporte.insert(6, "Aciertos reglas urgencia: " + str(aciertos_reglas_urgencia) + "/" + str(total))  # Inserta aciertos reglas urgencia.
    lineas_reporte.insert(7, "Aciertos reglas area: " + str(aciertos_reglas_area) + "/" + str(total))  # Inserta aciertos reglas area.
    lineas_reporte.insert(8, "")  # Inserta linea vacia.
    lineas_reporte.insert(9, "Aciertos modelo categoria: " + str(aciertos_modelo_categoria) + "/" + str(total))  # Inserta aciertos modelo categoria.
    lineas_reporte.insert(10, "Aciertos modelo sentimiento: " + str(aciertos_modelo_sentimiento) + "/" + str(total))  # Inserta aciertos modelo sentimiento.
    lineas_reporte.insert(11, "Aciertos modelo urgencia: " + str(aciertos_modelo_urgencia) + "/" + str(total))  # Inserta aciertos modelo urgencia.
    lineas_reporte.insert(12, "Aciertos modelo area: " + str(aciertos_modelo_area) + "/" + str(total))  # Inserta aciertos modelo area.
    lineas_reporte.insert(13, "")  # Inserta linea vacia.

    ruta_reporte = obtener_ruta_reporte()  # Obtiene la ruta del reporte.
    ruta_reporte.parent.mkdir(exist_ok=True)  # Crea la carpeta resultados si no existe.
    ruta_reporte.write_text("\n".join(lineas_reporte), encoding="utf-8")  # Guarda el reporte.

    print("Comparacion finalizada correctamente.")  # Muestra mensaje final.
    print("Reporte generado en resultados/reporte_comparacion.txt")  # Muestra ubicacion del reporte.


if __name__ == "__main__":  # Verifica si el archivo se ejecuta directamente.
    comparar_resultados()  # Ejecuta la comparacion.