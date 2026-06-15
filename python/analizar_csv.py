from pathlib import Path
import csv
from clasificador_reglas import analizar_queja


def obtener_ruta_base():
    return Path(__file__).resolve().parent.parent


def obtener_ruta_csv():
    return obtener_ruta_base() / "data" / "quejas_servicios_publicos.csv"


def obtener_ruta_reporte():
    return obtener_ruta_base() / "resultados" / "reporte_csv.txt"


def leer_contenido_csv():
    ruta_csv = obtener_ruta_csv()

    if not ruta_csv.exists():
        print("No se encontro el archivo CSV.")
        return ""

    try:
        return ruta_csv.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        return ruta_csv.read_text(encoding="latin-1", errors="ignore")


def limpiar_linea(linea):
    linea = linea.strip()
    linea = linea.replace("\t", "")

    if linea.startswith('"') and linea.endswith('"'):
        linea = linea[1:-1]

    linea = linea.replace('""', '"')
    return linea


def obtener_comentarios():
    contenido = leer_contenido_csv()
    comentarios = []
    lineas = contenido.splitlines()

    for numero_linea, linea in enumerate(lineas):
        if numero_linea == 0:
            continue

        if linea.strip() == "":
            continue

        linea_limpia = limpiar_linea(linea)

        try:
            fila = next(csv.reader([linea_limpia], delimiter=",", quotechar='"'))

            if len(fila) >= 2:
                comentario = fila[1].strip()

                if comentario != "":
                    comentarios.append(comentario)

        except Exception as error:
            print("No se pudo leer una fila:", linea_limpia)
            print("Error:", error)

    return comentarios


def contar_resultados(resultados):
    conteo = {
        "Agua": 0,
        "Transporte": 0,
        "Limpieza": 0,
        "Otro": 0,
        "Alta": 0,
        "Media": 0,
        "Baja": 0,
        "Positivo": 0,
        "Neutral": 0,
        "Negativo": 0
    }

    for resultado in resultados:
        area = resultado[4]
        urgencia = resultado[3]
        sentimiento = resultado[2]

        if area in conteo:
            conteo[area] += 1

        if urgencia in conteo:
            conteo[urgencia] += 1

        if sentimiento in conteo:
            conteo[sentimiento] += 1

    return conteo


def escribir_reporte(resultados):
    ruta_reporte = obtener_ruta_reporte()
    conteo = contar_resultados(resultados)

    with open(ruta_reporte, "w", encoding="utf-8") as archivo:
        archivo.write("REPORTE DE ANALISIS DE QUEJAS CIUDADANAS\n")
        archivo.write("========================================\n\n")

        archivo.write("RESUMEN GENERAL\n")
        archivo.write("----------------\n")
        archivo.write(f"Total de quejas analizadas: {len(resultados)}\n")
        archivo.write(f"Area Agua: {conteo['Agua']}\n")
        archivo.write(f"Area Transporte: {conteo['Transporte']}\n")
        archivo.write(f"Area Limpieza: {conteo['Limpieza']}\n")
        archivo.write(f"Area Otro: {conteo['Otro']}\n")
        archivo.write(f"Urgencia Alta: {conteo['Alta']}\n")
        archivo.write(f"Urgencia Media: {conteo['Media']}\n")
        archivo.write(f"Urgencia Baja: {conteo['Baja']}\n")
        archivo.write(f"Sentimiento Positivo: {conteo['Positivo']}\n")
        archivo.write(f"Sentimiento Neutral: {conteo['Neutral']}\n")
        archivo.write(f"Sentimiento Negativo: {conteo['Negativo']}\n\n")

        archivo.write("DETALLE DE QUEJAS ANALIZADAS\n")
        archivo.write("-----------------------------\n\n")

        for i, resultado in enumerate(resultados, start=1):
            comentario = resultado[0]
            categoria = resultado[1]
            sentimiento = resultado[2]
            urgencia = resultado[3]
            area = resultado[4]
            recomendacion = resultado[5]

            archivo.write(f"ID: {i}\n")
            archivo.write(f"Comentario: {comentario}\n")
            archivo.write(f"Categoria: {categoria}\n")
            archivo.write(f"Sentimiento: {sentimiento}\n")
            archivo.write(f"Urgencia: {urgencia}\n")
            archivo.write(f"Area: {area}\n")
            archivo.write(f"Recomendacion: {recomendacion}\n")
            archivo.write("----------------------------------------\n")


def analizar_csv():
    comentarios = obtener_comentarios()
    resultados = []

    print("Comentarios encontrados en CSV:", len(comentarios))

    for comentario in comentarios:
        categoria, sentimiento, urgencia, area, recomendacion = analizar_queja(comentario)
        resultados.append((comentario, categoria, sentimiento, urgencia, area, recomendacion))

    escribir_reporte(resultados)

    print("Reporte generado correctamente en resultados/reporte_csv.txt")


if __name__ == "__main__":
    analizar_csv()