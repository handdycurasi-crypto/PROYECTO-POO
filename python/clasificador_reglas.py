import sys  # Importa sys para recibir texto desde la consola o desde C++.

def limpiar_texto(texto):  # Define una funcion para limpiar el texto recibido.
    texto = texto.lower()  # Convierte todo el texto a minusculas.
    texto = texto.replace("á", "a")  # Reemplaza la vocal con tilde por vocal simple.
    texto = texto.replace("é", "e")  # Reemplaza la vocal con tilde por vocal simple.
    texto = texto.replace("í", "i")  # Reemplaza la vocal con tilde por vocal simple.
    texto = texto.replace("ó", "o")  # Reemplaza la vocal con tilde por vocal simple.
    texto = texto.replace("ú", "u")  # Reemplaza la vocal con tilde por vocal simple.
    texto = texto.replace("ñ", "n")  # Reemplaza la letra ñ por n para evitar problemas de comparacion.
    return texto  # Devuelve el texto limpio.

def contiene(texto, palabras):  # Define una funcion para revisar si el texto contiene alguna palabra de una lista.
    for palabra in palabras:  # Recorre cada palabra o frase de la lista.
        if palabra in texto:  # Verifica si la palabra aparece dentro del texto.
            return True  # Devuelve verdadero si encuentra una coincidencia.
    return False  # Devuelve falso si no encuentra ninguna coincidencia.

def clasificar_categoria(texto):  # Define una funcion para clasificar el tipo de problema.
    if contiene(texto, ["agua turbia", "agua sucia", "agua contaminada", "mal olor en el agua", "agua sale con mal olor", "agua sale turbia", "no se puede consumir"]):  # Detecta problemas de calidad del agua.
        return "Agua contaminada"  # Devuelve la categoria de agua contaminada.

    if contiene(texto, ["fuga", "tuberia rota", "tuberia esta rota", "se desperdicia", "se desperdicia agua", "rotura de tuberia", "arreglar la fuga"]):  # Detecta fugas o tuberias rotas.
        return "Fuga de agua"  # Devuelve la categoria de fuga de agua.

    if contiene(texto, ["baja presion", "presion del agua es muy baja", "poca presion", "apenas sale", "agua apenas sale", "sale poco", "llega muy poco", "poco tiempo"]):  # Detecta baja presion o poca llegada de agua.
        return "Baja presion de agua"  # Devuelve la categoria de baja presion.

    if contiene(texto, ["no hay agua", "sin agua", "corte de agua", "corta el agua", "se corta", "no hubo agua", "servicio de agua se corta", "agua se corta", "horario de corte", "servicio de agua", "llega limpia", "agua estuvo normal"]):  # Detecta cortes o consultas del servicio de agua.
        return "Falta de agua"  # Devuelve la categoria de falta de agua.

    if contiene(texto, ["cobra de mas", "cobro mas", "cobrando pasaje abusivo", "pasaje abusivo", "cobro excesivo", "doble pasaje", "pasaje subio", "cobraron doble"]):  # Detecta cobros excesivos.
        return "Cobro excesivo"  # Devuelve la categoria de cobro excesivo.

    if contiene(texto, ["maltrato", "grito", "grito a", "trato mal", "insulto", "cobrador grito", "chofer trato mal"]):  # Detecta maltrato al pasajero.
        return "Maltrato al pasajero"  # Devuelve la categoria de maltrato.

    if contiene(texto, ["no respeta paraderos", "no respeto los paraderos", "paran en cualquier lugar", "paradero", "no se detienen", "no se detiene"]):  # Detecta problemas con paraderos.
        return "No respeta paraderos"  # Devuelve la categoria de paraderos.

    if contiene(texto, ["microbus", "microbuses", "combi", "transporte", "ruta", "rutas", "carros", "conductor", "chofer", "transportistas", "manejo de forma peligrosa"]):  # Detecta problemas de transporte.
        return "Microbus irregular"  # Devuelve la categoria de microbus irregular.

    if contiene(texto, ["no recogen la basura", "camion de basura no paso", "recojo de basura", "basura no paso", "pasara el camion de basura", "servicio de limpieza", "limpieza mejoro"]):  # Detecta falta de recojo de basura.
        return "Falta de recojo de basura"  # Devuelve la categoria de falta de recojo.

    if contiene(texto, ["basura acumulada", "basura esta acumulada", "basura sigue acumulada", "basura sigue tirada", "basura tirada", "basura en la calle", "bolsas de basura", "acumulada en la esquina", "acumulada desde hace dias"]):  # Detecta basura acumulada.
        return "Basura acumulada"  # Devuelve la categoria de basura acumulada.

    if contiene(texto, ["contaminacion", "residuos", "mal olor", "calle sucia", "via publica", "pista sucia", "residuos en la pista", "puede causar accidentes"]):  # Detecta contaminacion en espacios publicos.
        return "Contaminacion en via publica"  # Devuelve la categoria de contaminacion.

    return "Otro problema"  # Devuelve otro problema si no encuentra coincidencias.

def clasificar_area(categoria):  # Define una funcion para identificar el area responsable segun la categoria.
    if categoria in ["Falta de agua", "Baja presion de agua", "Fuga de agua", "Agua contaminada"]:  # Verifica si la categoria pertenece al area de agua.
        return "Agua"  # Devuelve el area Agua.
    
    if categoria in ["Microbus irregular", "Cobro excesivo", "Maltrato al pasajero", "No respeta paraderos"]:  # Verifica si la categoria pertenece al area de transporte.
        return "Transporte"  # Devuelve el area Transporte.
    
    if categoria in ["Basura acumulada", "Falta de recojo de basura", "Contaminacion en via publica"]:  # Verifica si la categoria pertenece al area de limpieza.
        return "Limpieza"  # Devuelve el area Limpieza.
    
    return "Otro"  # Devuelve Otro si no pertenece a las areas principales.

def clasificar_sentimiento(texto):  # Define una funcion para clasificar el sentimiento del comentario.
    palabras_positivas = ["mejoro", "mejoró", "bueno", "gracias", "puntual", "normal", "limpio", "limpia", "arreglar", "arreglar la fuga", "solucionado", "ordenado"]  # Lista de palabras positivas.
    palabras_neutrales = ["consulta", "quisiera saber", "alguien sabe", "informacion", "información", "horario", "cuando pasara", "saber cuando"]  # Lista de palabras neutrales.
    palabras_negativas = ["mal", "pesimo", "pésimo", "vergüenza", "verguenza", "nadie", "nunca", "abuso", "problema", "sucia", "sucio", "demora", "demorando", "peligroso", "contaminada", "turbia", "basura", "acumulada", "tirada", "mal olor", "perjudica", "sin aviso", "no hay", "no recogen", "cobra de mas", "cobro mas", "no respeta", "no respeto", "grito", "trato mal", "abusivo", "accidentes"]  # Lista de palabras negativas.

    if contiene(texto, palabras_positivas):  # Verifica si el texto tiene palabras positivas.
        return "Positivo"  # Devuelve sentimiento positivo.

    if contiene(texto, palabras_neutrales):  # Verifica si el texto tiene palabras neutrales.
        return "Neutral"  # Devuelve sentimiento neutral.

    if contiene(texto, palabras_negativas):  # Verifica si el texto tiene palabras negativas.
        return "Negativo"  # Devuelve sentimiento negativo.

    return "Neutral"  # Devuelve neutral si no hay suficiente evidencia.

def clasificar_urgencia(texto, categoria, sentimiento):  # Define una funcion para calcular la urgencia.
    palabras_alta = ["tres dias", "varios dias", "desde ayer", "hace dias", "urgente", "peligro", "accidente", "no hay agua", "agua contaminada", "fuga", "mal olor", "nadie responde"]  # Lista de señales de urgencia alta.
    palabras_media = ["todos los dias", "demasiado", "demora", "cobro", "ruta", "paradero", "baja presion"]  # Lista de señales de urgencia media.
    
    if contiene(texto, palabras_alta):  # Verifica si hay señales fuertes de urgencia.
        return "Alta"  # Devuelve urgencia alta.
    
    if categoria in ["Agua contaminada", "Fuga de agua", "Basura acumulada"]:  # Verifica categorias que suelen requerir atencion rapida.
        return "Alta"  # Devuelve urgencia alta.
    
    if contiene(texto, palabras_media):  # Verifica si hay señales de urgencia media.
        return "Media"  # Devuelve urgencia media.
    
    if sentimiento == "Positivo":  # Verifica si el comentario es positivo.
        return "Baja"  # Devuelve urgencia baja.
    
    if sentimiento == "Neutral":  # Verifica si el comentario es neutral.
        return "Baja"  # Devuelve urgencia baja.
    
    return "Media"  # Devuelve urgencia media como valor general para quejas negativas.

def generar_recomendacion(area, categoria, urgencia):  # Define una funcion para generar una recomendacion.
    if urgencia == "Alta" and area == "Agua":  # Verifica si la queja urgente pertenece al area de agua.
        return "Priorizar revision del servicio de agua y registrar atencion inmediata."  # Devuelve recomendacion para agua.
    
    if urgencia == "Alta" and area == "Limpieza":  # Verifica si la queja urgente pertenece al area de limpieza.
        return "Priorizar recojo o limpieza de la zona reportada."  # Devuelve recomendacion para limpieza.
    
    if urgencia == "Alta" and area == "Transporte":  # Verifica si la queja urgente pertenece al area de transporte.
        return "Derivar el caso al area de fiscalizacion de transporte."  # Devuelve recomendacion para transporte.
    
    if area == "Agua":  # Verifica si el area es agua.
        return "Registrar la queja y verificar el estado del servicio de agua."  # Devuelve recomendacion general para agua.
    
    if area == "Transporte":  # Verifica si el area es transporte.
        return "Registrar la queja y revisar el cumplimiento de rutas y tarifas."  # Devuelve recomendacion general para transporte.
    
    if area == "Limpieza":  # Verifica si el area es limpieza.
        return "Registrar la queja y programar revision del servicio de limpieza."  # Devuelve recomendacion general para limpieza.
    
    return "Registrar la queja y derivarla al area correspondiente."  # Devuelve recomendacion general.

def analizar_queja(comentario):  # Define la funcion principal para analizar una queja.
    texto = limpiar_texto(comentario)  # Limpia el comentario recibido.
    categoria = clasificar_categoria(texto)  # Clasifica la categoria de la queja.
    area = clasificar_area(categoria)  # Identifica el area responsable.
    sentimiento = clasificar_sentimiento(texto)  # Clasifica el sentimiento del usuario.
    urgencia = clasificar_urgencia(texto, categoria, sentimiento)  # Clasifica la urgencia de la queja.
    recomendacion = generar_recomendacion(area, categoria, urgencia)  # Genera una recomendacion.
    return categoria, sentimiento, urgencia, area, recomendacion  # Devuelve todos los resultados.

if __name__ == "__main__":  # Verifica si el archivo se esta ejecutando directamente.
    if len(sys.argv) < 2:  # Verifica si no se envio ningun comentario.
        print("Error|Error|Error|Error|No se recibio comentario para analizar.")  # Muestra error si no hay comentario.
    else:  # Se ejecuta si si se envio un comentario.
        comentario = " ".join(sys.argv[1:])  # Une todas las palabras recibidas como argumento.
        categoria, sentimiento, urgencia, area, recomendacion = analizar_queja(comentario)  # Analiza la queja.
        print(categoria + "|" + sentimiento + "|" + urgencia + "|" + area + "|" + recomendacion)  # Imprime el resultado separado por barras.