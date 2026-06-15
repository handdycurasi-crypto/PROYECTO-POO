# SACQ - Sistema de Análisis y Clasificación de Quejas Ciudadanas

## Descripción del proyecto

SACQ es un sistema desarrollado para analizar y clasificar quejas ciudadanas relacionadas con servicios públicos, como agua, transporte y limpieza.

El sistema permite registrar comentarios ciudadanos y clasificarlos según:

* Categoría del problema
* Sentimiento
* Nivel de urgencia
* Área responsable
* Recomendación

El proyecto utiliza C++ como programa principal y Python como módulo de análisis de texto.

---

## Tema del proyecto

**Análisis de sentimientos en quejas ciudadanas sobre servicios públicos**

El proyecto busca apoyar la organización de quejas ciudadanas que podrían recibirse por redes sociales o medios digitales, permitiendo identificar rápidamente el tipo de problema, la urgencia y el área responsable.

---

## Tecnologías utilizadas

* C++
* Python
* Scikit-learn
* Pandas
* Joblib
* CSV
* PlantUML
* Code::Blocks
* CMD de Windows

---

## Estructura del proyecto

```text
SACQ_PROYECTO_FINAL/
│
├── cpp/
│   └── main.cpp
│
├── python/
│   ├── clasificador_reglas.py
│   ├── analizar_queja.py
│   ├── analizar_modelo.py
│   ├── analizar_csv.py
│   ├── entrenar_modelo.py
│   └── comparar_reglas_modelo.py
│
├── data/
│   └── quejas_servicios_publicos.csv
│
├── modelos/
│   ├── modelo_categoria.pkl
│   ├── modelo_sentimiento.pkl
│   ├── modelo_urgencia.pkl
│   └── modelo_area.pkl
│
├── resultados/
│   ├── entrada_python.txt
│   ├── salida_python.txt
│   ├── salida_modelo.txt
│   ├── historial_quejas.txt
│   ├── system.log
│   ├── reporte_csv.txt
│   ├── reporte_modelo.txt
│   └── reporte_comparacion.txt
│
├── diagramas/
│   ├── diagrama_clases_sacq.puml
│   ├── diagrama_clases_sacq.png
│   ├── diagrama_actividades_sacq.puml
│   ├── diagrama_actividades_sacq.png
│   ├── diagrama_arquitectura_sacq.puml
│   └── diagrama_arquitectura_sacq.png
│
├── informe/
│
└── README.md
```

---

## Funcionamiento general

El sistema trabaja con una arquitectura dividida en dos partes:

### C++

C++ funciona como programa principal. Se encarga de:

* Mostrar el menú principal
* Recibir comentarios ciudadanos
* Crear objetos de queja
* Llamar a los scripts de Python
* Mostrar resultados
* Guardar historial
* Registrar eventos en el log

### Python

Python se encarga del análisis de texto. Permite:

* Clasificar por reglas
* Analizar el dataset CSV
* Entrenar modelos con Scikit-learn
* Clasificar usando modelos entrenados
* Comparar reglas contra modelo

---

## Menú principal del sistema

El programa en C++ muestra el siguiente menú:

```text
1. Registrar y analizar queja manual por reglas
2. Mostrar historial de esta ejecucion
3. Analizar dataset CSV
4. Analizar queja con modelo Scikit-learn
5. Entrenar modelos Scikit-learn
6. Comparar reglas vs modelo
7. Salir
```

---

## Clasificación por reglas

La clasificación por reglas utiliza palabras clave para identificar el tipo de queja.

Ejemplo:

```text
Comentario:
No hay agua desde ayer en mi barrio nadie responde
```

Resultado esperado:

```text
Categoría: Falta de agua
Sentimiento: Negativo
Urgencia: Alta
Área: Agua
```

---

## Clasificación con Scikit-learn

El sistema también permite clasificar comentarios usando modelos entrenados con Scikit-learn.

Se utilizaron:

* TfidfVectorizer
* MultinomialNB
* Pipeline
* Joblib

Los modelos entrenados son:

```text
modelo_categoria.pkl
modelo_sentimiento.pkl
modelo_urgencia.pkl
modelo_area.pkl
```

---

## Dataset utilizado

El archivo utilizado como dataset es:

```text
data/quejas_servicios_publicos.csv
```

Este archivo contiene 50 comentarios ciudadanos con las siguientes columnas:

```text
id
comentario
categoria
sentimiento
urgencia
area
```

---

## Reportes generados

El sistema genera diferentes archivos de resultado:

### reporte_csv.txt

Contiene el resumen del análisis del dataset CSV.

### reporte_modelo.txt

Contiene el reporte del entrenamiento de los modelos Scikit-learn.

### reporte_comparacion.txt

Contiene la comparación entre la clasificación por reglas y la clasificación con modelo.

Resultados de comparación obtenidos:

```text
Aciertos reglas categoria: 41/50
Aciertos reglas sentimiento: 32/50
Aciertos reglas urgencia: 32/50
Aciertos reglas area: 47/50

Aciertos modelo categoria: 31/50
Aciertos modelo sentimiento: 38/50
Aciertos modelo urgencia: 42/50
Aciertos modelo area: 43/50
```

---

## Ejecución del proyecto

### 1. Entrar a la carpeta principal

```cmd
cd C:\Users\Vanskort\Desktop\SACQ_PROYECTO_FINAL
```

### 2. Ejecutar pruebas de Python

Analizar una queja por reglas:

```cmd
py python\analizar_queja.py "No hay agua desde ayer en mi barrio nadie responde"
```

Analizar una queja con modelo:

```cmd
py python\analizar_modelo.py "No hay agua desde ayer en mi barrio nadie responde"
```

Entrenar modelos:

```cmd
py python\entrenar_modelo.py
```

Comparar reglas contra modelo:

```cmd
py python\comparar_reglas_modelo.py
```

### 3. Ejecutar C++

Abrir el archivo:

```text
cpp/main.cpp
```

Compilar y ejecutar desde Code::Blocks usando la opción **Build and Run** o la tecla **F9**.

---

## Aplicación de Programación Orientada a Objetos

En el proyecto se aplican los siguientes conceptos:

* Clases y objetos
* Encapsulamiento
* Constructores
* Composición
* Herencia
* Polimorfismo
* Clase abstracta
* Métodos virtuales
* Sobrescritura
* Manejo de archivos
* Excepciones personalizadas
* Uso de punteros
* Integración entre C++ y Python

---

## Diagramas UML

El proyecto incluye los siguientes diagramas:

* Diagrama de clases
* Diagrama de actividades
* Diagrama de arquitectura

Estos diagramas fueron elaborados con PlantUML y se encuentran en la carpeta:

```text
diagramas/
```

---

## Limitaciones

El sistema funciona correctamente como proyecto académico, pero presenta algunas limitaciones:

* El dataset tiene solo 50 comentarios.
* El modelo puede equivocarse si el comentario es muy diferente a los ejemplos entrenados.
* La clasificación por reglas depende de palabras clave.
* No se extraen comentarios automáticamente desde Facebook o TikTok.
* La precisión del modelo puede mejorar si se amplía el dataset.

---

## Próximas mejoras

Como mejoras futuras se podrían realizar las siguientes acciones:

* Ampliar el dataset con más comentarios.
* Agregar comentarios reales anonimizados.
* Probar otros algoritmos como SVM.
* Mejorar la limpieza del texto.
* Agregar una interfaz gráfica.
* Conectar el sistema con una fuente real de comentarios.

---

## Autor

**Handdy Ronald Curasi Zevallos**

Curso: Programación Orientada a Objetos II

Docente: Aldo Hernán Zanabria Gálvez

Universidad Nacional del Altiplano

2026
