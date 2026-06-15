#include <iostream> // Permite usar cout y cin para mostrar y recibir datos.
#include <fstream> // Permite trabajar con archivos de texto.
#include <string> // Permite usar variables de tipo string.
#include <vector> // Permite usar vectores para guardar varias quejas.
#include <stdexcept> // Permite usar runtime_error para excepciones.
#include <ctime> // Permite obtener fecha y hora para el log.
#include <sstream> // Permite separar textos usando stringstream.
#include <cstdlib> // Permite usar system para ejecutar Python.
#include <limits> // Permite limpiar la entrada del teclado.
using namespace std; // Permite usar cout, cin, string y vector sin escribir std::.

// ===============================
// EXCEPCIONES PERSONALIZADAS
// ===============================

class TextoVacioException : public runtime_error { // Crea una excepcion para comentario vacio.
public: // Hace publico el constructor.
    TextoVacioException() : runtime_error("Error: la queja esta vacia.") {} // Define el mensaje de error.
}; // Termina la clase TextoVacioException.

class ArchivoException : public runtime_error { // Crea una excepcion para errores de archivos.
public: // Hace publico el constructor.
    ArchivoException() : runtime_error("Error: no se pudo abrir o guardar un archivo.") {} // Define el mensaje de error.
}; // Termina la clase ArchivoException.

class PythonException : public runtime_error { // Crea una excepcion para errores al ejecutar Python.
public: // Hace publico el constructor.
    PythonException() : runtime_error("Error: no se pudo ejecutar correctamente el modulo Python.") {} // Define el mensaje de error.
}; // Termina la clase PythonException.

// ===============================
// LOGGER
// ===============================

class Logger { // Define la clase Logger para registrar eventos.
private: // Indica que el atributo sera privado.
    ofstream archivoLog; // Crea un archivo de salida para escribir logs.

public: // Indica que los metodos seran publicos.
    Logger(const string& rutaArchivo) { // Constructor que recibe la ruta del archivo log.
        archivoLog.open(rutaArchivo, ios::app); // Abre el archivo en modo agregar.
    } // Termina el constructor.

    ~Logger() { // Destructor de la clase Logger.
        if (archivoLog.is_open()) { // Verifica si el archivo esta abierto.
            archivoLog.close(); // Cierra el archivo log.
        } // Termina el if.
    } // Termina el destructor.

    void log(const string& mensaje) { // Metodo para guardar un mensaje en el log.
        if (archivoLog.is_open()) { // Verifica si el archivo esta abierto.
            time_t ahora = time(0); // Obtiene la fecha y hora actual.
            string fecha = ctime(&ahora); // Convierte la fecha a texto.
            if (!fecha.empty() && fecha[fecha.size() - 1] == '\n') { // Verifica si la fecha termina con salto de linea.
                fecha.erase(fecha.size() - 1); // Elimina el salto de linea final.
            } // Termina el if.
            archivoLog << "[" << fecha << "] " << mensaje << endl; // Escribe el mensaje en el archivo log.
        } // Termina el if.
    } // Termina el metodo log.
}; // Termina la clase Logger.

// ===============================
// RESULTADO DEL ANALISIS
// ===============================

class ResultadoAnalisis { // Define la clase que guarda el resultado del analisis.
private: // Indica que los atributos son privados.
    string categoria; // Guarda la categoria de la queja.
    string sentimiento; // Guarda el sentimiento detectado.
    string urgencia; // Guarda el nivel de urgencia.
    string area; // Guarda el area responsable.
    string recomendacion; // Guarda la recomendacion.

public: // Indica que los metodos son publicos.
    ResultadoAnalisis() { // Constructor vacio.
        categoria = "No analizado"; // Inicializa la categoria.
        sentimiento = "No analizado"; // Inicializa el sentimiento.
        urgencia = "No analizado"; // Inicializa la urgencia.
        area = "No analizado"; // Inicializa el area.
        recomendacion = "No analizado"; // Inicializa la recomendacion.
    } // Termina el constructor vacio.

    ResultadoAnalisis(string c, string s, string u, string a, string r) { // Constructor con parametros.
        categoria = c; // Guarda la categoria recibida.
        sentimiento = s; // Guarda el sentimiento recibido.
        urgencia = u; // Guarda la urgencia recibida.
        area = a; // Guarda el area recibida.
        recomendacion = r; // Guarda la recomendacion recibida.
    } // Termina el constructor con parametros.

    string getCategoria() const { // Metodo const para obtener la categoria.
        return categoria; // Devuelve la categoria.
    } // Termina getCategoria.

    string getSentimiento() const { // Metodo const para obtener el sentimiento.
        return sentimiento; // Devuelve el sentimiento.
    } // Termina getSentimiento.

    string getUrgencia() const { // Metodo const para obtener la urgencia.
        return urgencia; // Devuelve la urgencia.
    } // Termina getUrgencia.

    string getArea() const { // Metodo const para obtener el area.
        return area; // Devuelve el area.
    } // Termina getArea.

    string getRecomendacion() const { // Metodo const para obtener la recomendacion.
        return recomendacion; // Devuelve la recomendacion.
    } // Termina getRecomendacion.

    void mostrar() const { // Metodo const para mostrar el resultado.
        cout << "Categoria: " << categoria << endl; // Muestra la categoria.
        cout << "Sentimiento: " << sentimiento << endl; // Muestra el sentimiento.
        cout << "Urgencia: " << urgencia << endl; // Muestra la urgencia.
        cout << "Area responsable: " << area << endl; // Muestra el area responsable.
        cout << "Recomendacion: " << recomendacion << endl; // Muestra la recomendacion.
    } // Termina el metodo mostrar.
}; // Termina la clase ResultadoAnalisis.

// ===============================
// QUEJA
// ===============================

class Queja { // Define la clase Queja.
private: // Indica que los atributos son privados.
    int id; // Guarda el identificador de la queja.
    string comentario; // Guarda el comentario ciudadano.
    ResultadoAnalisis resultado; // Guarda el resultado del analisis.

public: // Indica que los metodos son publicos.
    Queja(int idQueja, string textoQueja) { // Constructor de la clase Queja.
        id = idQueja; // Asigna el id recibido.
        comentario = textoQueja; // Asigna el comentario recibido.
    } // Termina el constructor.

    int getId() const { // Metodo const para obtener el id.
        return id; // Devuelve el id.
    } // Termina getId.

    string getComentario() const { // Metodo const para obtener el comentario.
        return comentario; // Devuelve el comentario.
    } // Termina getComentario.

    ResultadoAnalisis getResultado() const { // Metodo const para obtener el resultado.
        return resultado; // Devuelve el resultado.
    } // Termina getResultado.

    void setResultado(const ResultadoAnalisis& nuevoResultado) { // Metodo para asignar el resultado.
        resultado = nuevoResultado; // Guarda el nuevo resultado.
    } // Termina setResultado.

    void mostrar() const { // Metodo const para mostrar la queja.
        cout << "\nQUEJA ANALIZADA" << endl; // Muestra el titulo.
        cout << "ID: " << id << endl; // Muestra el id.
        cout << "Comentario: " << comentario << endl; // Muestra el comentario.
        resultado.mostrar(); // Muestra el resultado del analisis.
    } // Termina mostrar.
}; // Termina la clase Queja.

// ===============================
// ADAPTADOR PYTHON
// ===============================

class AdaptadorPython { // Define la clase que conecta C++ con Python.
private: // Indica que los atributos son privados.
    Logger& logger; // Guarda una referencia al logger.

public: // Indica que los metodos son publicos.
    AdaptadorPython(Logger& log) : logger(log) {} // Constructor que recibe el logger.

    void guardarEntrada(const string& comentario) { // Metodo para guardar el comentario para Python.
        ofstream archivo("../resultados/entrada_python.txt"); // Abre el archivo de entrada.
        if (!archivo.is_open()) { // Verifica si no se pudo abrir.
            throw ArchivoException(); // Lanza excepcion de archivo.
        } // Termina el if.
        archivo << comentario; // Escribe el comentario en el archivo.
        archivo.close(); // Cierra el archivo.
    } // Termina guardarEntrada.

    string leerSalidaReglas() { // Metodo para leer la salida generada por el clasificador de reglas.
        ifstream archivo("../resultados/salida_python.txt"); // Abre el archivo de salida de reglas.
        if (!archivo.is_open()) { // Verifica si no se pudo abrir.
            throw ArchivoException(); // Lanza excepcion de archivo.
        } // Termina el if.
        string salida; // Crea variable para guardar la salida.
        getline(archivo, salida); // Lee una linea del archivo.
        archivo.close(); // Cierra el archivo.
        return salida; // Devuelve la salida leida.
    } // Termina leerSalidaReglas.

    string leerSalidaModelo() { // Metodo para leer la salida generada por el modelo Scikit-learn.
        ifstream archivo("../resultados/salida_modelo.txt"); // Abre el archivo de salida del modelo.
        if (!archivo.is_open()) { // Verifica si no se pudo abrir.
            throw ArchivoException(); // Lanza excepcion de archivo.
        } // Termina el if.
        string salida; // Crea variable para guardar la salida.
        getline(archivo, salida); // Lee una linea del archivo.
        archivo.close(); // Cierra el archivo.
        return salida; // Devuelve la salida leida.
    } // Termina leerSalidaModelo.

    string ejecutarAnalisisReglas(const string& comentario) { // Metodo para ejecutar el analisis por reglas.
        guardarEntrada(comentario); // Guarda el comentario en entrada_python.txt.
        logger.log("Comentario enviado al modulo Python por reglas."); // Registra el envio al log.
        int codigo = system("py ..\\python\\analizar_queja.py"); // Ejecuta el archivo Python de reglas.
        if (codigo != 0) { // Verifica si Python termino con error.
            throw PythonException(); // Lanza excepcion de Python.
        } // Termina el if.
        string salida = leerSalidaReglas(); // Lee la salida generada por Python.
        logger.log("Resultado recibido desde Python por reglas."); // Registra que se recibio el resultado.
        return salida; // Devuelve la salida.
    } // Termina ejecutarAnalisisReglas.

    string ejecutarAnalisisModelo(const string& comentario) { // Metodo para ejecutar el analisis con modelo Scikit-learn.
        guardarEntrada(comentario); // Guarda el comentario en entrada_python.txt.
        logger.log("Comentario enviado al modulo Python con modelo Scikit-learn."); // Registra el envio al log.
        int codigo = system("py ..\\python\\analizar_modelo.py"); // Ejecuta el archivo Python del modelo.
        if (codigo != 0) { // Verifica si Python termino con error.
            throw PythonException(); // Lanza excepcion de Python.
        } // Termina el if.
        string salida = leerSalidaModelo(); // Lee la salida generada por el modelo.
        logger.log("Resultado recibido desde modelo Scikit-learn."); // Registra que se recibio el resultado.
        return salida; // Devuelve la salida.
    } // Termina ejecutarAnalisisModelo.

    void ejecutarAnalisisCSV() { // Metodo para ejecutar el analisis completo del archivo CSV.
        logger.log("Inicio del analisis del dataset CSV."); // Registra en el log que empezo el analisis del CSV.
        int codigo = system("py ..\\python\\analizar_csv.py"); // Ejecuta el archivo Python que analiza el CSV.
        if (codigo != 0) { // Verifica si Python termino con error.
            throw PythonException(); // Lanza una excepcion si Python fallo.
        } // Termina la validacion del codigo de salida.
        logger.log("Analisis del dataset CSV finalizado correctamente."); // Registra en el log que el CSV fue analizado.
    } // Termina ejecutarAnalisisCSV.
    void ejecutarEntrenamientoModelos() { // Metodo para ejecutar el entrenamiento de modelos Scikit-learn.
    logger.log("Inicio del entrenamiento de modelos Scikit-learn."); // Registra en el log que empezo el entrenamiento.

    int codigo = system("py ..\\python\\entrenar_modelo.py"); // Ejecuta el archivo Python que entrena los modelos.

    if (codigo != 0) { // Verifica si Python termino con error.
        throw PythonException(); // Lanza una excepcion si Python fallo.
    } // Termina la validacion del codigo de salida.

    logger.log("Entrenamiento de modelos Scikit-learn finalizado correctamente."); // Registra en el log que el entrenamiento termino.
} // Termina ejecutarEntrenamientoModelos.

    void ejecutarComparacionReglasModelo() { // Metodo para ejecutar la comparacion entre reglas y modelo.
        logger.log("Inicio de comparacion entre reglas y modelo Scikit-learn."); // Registra en el log que empezo la comparacion.

        int codigo = system("py ..\\python\\comparar_reglas_modelo.py"); // Ejecuta el archivo Python que compara reglas y modelo.

        if (codigo != 0) { // Verifica si Python termino con error.
            throw PythonException(); // Lanza una excepcion si Python fallo.
        } // Termina la validacion del codigo de salida.

        logger.log("Comparacion entre reglas y modelo finalizada correctamente."); // Registra en el log que la comparacion termino.
    } // Termina ejecutarComparacionReglasModelo.
}; // Termina la clase AdaptadorPython.

// ===============================
// CLASIFICADOR ABSTRACTO
// ===============================

class Clasificador { // Define una clase base abstracta.
public: // Indica que los metodos son publicos.
    virtual ResultadoAnalisis analizar(const string& comentario) = 0; // Metodo virtual puro.
    virtual string getNombreMetodo() const = 0; // Metodo virtual puro para obtener el nombre del metodo.
    virtual ~Clasificador() {} // Destructor virtual.
}; // Termina la clase Clasificador.

// ===============================
// CLASIFICADOR POR REGLAS
// ===============================

class ClasificadorPythonReglas : public Clasificador { // Define una clase derivada que usa Python por reglas.
private: // Indica que los atributos son privados.
    AdaptadorPython& adaptador; // Guarda una referencia al adaptador Python.

    vector<string> separar(const string& texto, char separador) { // Metodo para separar texto por un caracter.
        vector<string> partes; // Crea un vector para guardar las partes.
        string parte; // Crea una variable temporal.
        stringstream ss(texto); // Crea un flujo de texto.
        while (getline(ss, parte, separador)) { // Lee cada parte separada por el caracter.
            partes.push_back(parte); // Guarda la parte en el vector.
        } // Termina el while.
        return partes; // Devuelve las partes.
    } // Termina separar.

public: // Indica que los metodos son publicos.
    ClasificadorPythonReglas(AdaptadorPython& a) : adaptador(a) {} // Constructor que recibe el adaptador.

    ResultadoAnalisis analizar(const string& comentario) override { // Sobrescribe el metodo analizar.
        string salida = adaptador.ejecutarAnalisisReglas(comentario); // Ejecuta Python por reglas y recibe la salida.
        vector<string> partes = separar(salida, '|'); // Separa la salida usando barras.
        if (partes.size() < 5) { // Verifica si faltan datos en la salida.
            throw PythonException(); // Lanza excepcion si la salida no tiene el formato correcto.
        } // Termina el if.
        return ResultadoAnalisis(partes[0], partes[1], partes[2], partes[3], partes[4]); // Devuelve el resultado armado.
    } // Termina analizar.

    string getNombreMetodo() const override { // Sobrescribe el metodo para obtener el nombre del metodo.
        return "Reglas"; // Devuelve el nombre del metodo.
    } // Termina getNombreMetodo.
}; // Termina la clase ClasificadorPythonReglas.

// ===============================
// CLASIFICADOR CON MODELO SCIKIT-LEARN
// ===============================

class ClasificadorPythonModelo : public Clasificador { // Define una clase derivada que usa el modelo Scikit-learn.
private: // Indica que los atributos son privados.
    AdaptadorPython& adaptador; // Guarda una referencia al adaptador Python.

    vector<string> separar(const string& texto, char separador) { // Metodo para separar texto por un caracter.
        vector<string> partes; // Crea un vector para guardar las partes.
        string parte; // Crea una variable temporal.
        stringstream ss(texto); // Crea un flujo de texto.
        while (getline(ss, parte, separador)) { // Lee cada parte separada por el caracter.
            partes.push_back(parte); // Guarda la parte en el vector.
        } // Termina el while.
        return partes; // Devuelve las partes.
    } // Termina separar.

public: // Indica que los metodos son publicos.
    ClasificadorPythonModelo(AdaptadorPython& a) : adaptador(a) {} // Constructor que recibe el adaptador.

    ResultadoAnalisis analizar(const string& comentario) override { // Sobrescribe el metodo analizar.
        string salida = adaptador.ejecutarAnalisisModelo(comentario); // Ejecuta Python con modelo y recibe la salida.
        vector<string> partes = separar(salida, '|'); // Separa la salida usando barras.
        if (partes.size() < 5) { // Verifica si faltan datos en la salida.
            throw PythonException(); // Lanza excepcion si la salida no tiene el formato correcto.
        } // Termina el if.
        return ResultadoAnalisis(partes[0], partes[1], partes[2], partes[3], partes[4]); // Devuelve el resultado armado.
    } // Termina analizar.

    string getNombreMetodo() const override { // Sobrescribe el metodo para obtener el nombre del metodo.
        return "Modelo Scikit-learn"; // Devuelve el nombre del metodo.
    } // Termina getNombreMetodo.
}; // Termina la clase ClasificadorPythonModelo.

// ===============================
// GESTOR DE QUEJAS
// ===============================

class GestorQuejas { // Define la clase que administra las quejas.
private: // Indica que los atributos son privados.
    vector<Queja> quejas; // Guarda la lista de quejas analizadas.
    Clasificador* clasificadorReglas; // Guarda un puntero al clasificador por reglas.
    Clasificador* clasificadorModelo; // Guarda un puntero al clasificador con modelo.
    Logger& logger; // Guarda una referencia al logger.

public: // Indica que los metodos son publicos.
    GestorQuejas(Clasificador* reglas, Clasificador* modelo, Logger& log) : logger(log) { // Constructor del gestor.
        clasificadorReglas = reglas; // Guarda el clasificador por reglas.
        clasificadorModelo = modelo; // Guarda el clasificador con modelo.
    } // Termina el constructor.

    void validarComentario(const string& comentario) { // Metodo para validar el comentario.
        if (comentario.empty()) { // Verifica si el comentario esta vacio.
            throw TextoVacioException(); // Lanza excepcion de texto vacio.
        } // Termina el if.
    } // Termina validarComentario.

    void registrarQuejaReglas() { // Metodo para registrar una queja usando reglas.
        registrarQuejaConClasificador(clasificadorReglas); // Llama al metodo general usando el clasificador por reglas.
    } // Termina registrarQuejaReglas.

    void registrarQuejaModelo() { // Metodo para registrar una queja usando modelo Scikit-learn.
        registrarQuejaConClasificador(clasificadorModelo); // Llama al metodo general usando el clasificador con modelo.
    } // Termina registrarQuejaModelo.

    void registrarQuejaConClasificador(Clasificador* clasificadorUsado) { // Metodo general para registrar y analizar una queja.
        string comentario; // Variable para guardar el comentario.
        int id = quejas.size() + 1; // Genera un id segun la cantidad de quejas.

        cin.ignore(numeric_limits<streamsize>::max(), '\n'); // Limpia la entrada del teclado.
        cout << "Ingrese comentario ciudadano: "; // Pide el comentario.
        getline(cin, comentario); // Lee el comentario completo.

        validarComentario(comentario); // Valida que no este vacio.

        Queja queja(id, comentario); // Crea un objeto Queja.
        logger.log("Queja registrada con ID " + to_string(id) + " usando " + clasificadorUsado->getNombreMetodo()); // Registra la queja en el log.

        ResultadoAnalisis resultado = clasificadorUsado->analizar(comentario); // Analiza la queja usando polimorfismo.
        queja.setResultado(resultado); // Guarda el resultado en la queja.
        quejas.push_back(queja); // Guarda la queja en el vector.

        guardarHistorial(queja, clasificadorUsado->getNombreMetodo()); // Guarda la queja en el historial.
        logger.log("Queja analizada con " + clasificadorUsado->getNombreMetodo() + ". Categoria: " + resultado.getCategoria() + " | Urgencia: " + resultado.getUrgencia()); // Guarda el resultado en el log.

        cout << "\nMetodo usado: " << clasificadorUsado->getNombreMetodo() << endl; // Muestra el metodo usado.
        queja.mostrar(); // Muestra la queja analizada.
    } // Termina registrarQuejaConClasificador.

    void mostrarHistorial() const { // Metodo const para mostrar quejas en memoria.
        if (quejas.empty()) { // Verifica si no hay quejas.
            cout << "No hay quejas registradas en esta ejecucion." << endl; // Muestra mensaje.
            return; // Sale del metodo.
        } // Termina el if.

        for (size_t i = 0; i < quejas.size(); i++) { // Recorre todas las quejas.
            quejas[i].mostrar(); // Muestra cada queja.
        } // Termina el for.
    } // Termina mostrarHistorial.

    void guardarHistorial(const Queja& queja, const string& metodo) { // Metodo para guardar la queja en archivo.
        ofstream archivo("../resultados/historial_quejas.txt", ios::app); // Abre el historial en modo agregar.
        if (!archivo.is_open()) { // Verifica si no abrio.
            throw ArchivoException(); // Lanza excepcion.
        } // Termina el if.

        archivo << "ID: " << queja.getId() << endl; // Guarda el id.
        archivo << "Metodo: " << metodo << endl; // Guarda el metodo usado.
        archivo << "Comentario: " << queja.getComentario() << endl; // Guarda el comentario.
        archivo << "Categoria: " << queja.getResultado().getCategoria() << endl; // Guarda la categoria.
        archivo << "Sentimiento: " << queja.getResultado().getSentimiento() << endl; // Guarda el sentimiento.
        archivo << "Urgencia: " << queja.getResultado().getUrgencia() << endl; // Guarda la urgencia.
        archivo << "Area: " << queja.getResultado().getArea() << endl; // Guarda el area.
        archivo << "Recomendacion: " << queja.getResultado().getRecomendacion() << endl; // Guarda la recomendacion.
        archivo << "----------------------------------------" << endl; // Guarda una separacion.
        archivo.close(); // Cierra el archivo.
    } // Termina guardarHistorial.
}; // Termina la clase GestorQuejas.

// ===============================
// FUNCION PRINCIPAL
// ===============================

int main() { // Funcion principal del programa.
    Logger logger("../resultados/system.log"); // Crea el logger en la carpeta resultados.
    logger.log("Sistema SACQ iniciado."); // Registra el inicio del sistema.

    AdaptadorPython adaptador(logger); // Crea el adaptador de Python.
    Clasificador* clasificadorReglas = new ClasificadorPythonReglas(adaptador); // Crea dinamicamente el clasificador por reglas.
    Clasificador* clasificadorModelo = new ClasificadorPythonModelo(adaptador); // Crea dinamicamente el clasificador con modelo.
    GestorQuejas gestor(clasificadorReglas, clasificadorModelo, logger); // Crea el gestor de quejas.

    int opcion = 0; // Variable para guardar la opcion del menu.

    do { // Inicia el ciclo del menu.
        cout << "1. Registrar y analizar queja manual por reglas" << endl; // Muestra la opcion para analizar con reglas.
        cout << "2. Mostrar historial de esta ejecucion" << endl; // Muestra la opcion para ver historial.
        cout << "3. Analizar dataset CSV" << endl; // Muestra la opcion para analizar el archivo CSV.
        cout << "4. Analizar queja con modelo Scikit-learn" << endl; // Muestra la opcion para analizar con modelo.
        cout << "5. Entrenar modelos Scikit-learn" << endl; // Muestra la opcion para entrenar modelos.
        cout << "6. Comparar reglas vs modelo" << endl; // Muestra la opcion para comparar reglas y modelo.
        cout << "7. Salir" << endl; // Muestra la opcion para salir.
        cin >> opcion; // Lee la opcion.

        try { // Inicia bloque de control de errores.
            if (opcion == 1) { // Verifica si eligio analizar por reglas.
                gestor.registrarQuejaReglas(); // Registra y analiza la queja por reglas.
            } // Termina if.
            else if (opcion == 2) { // Verifica si eligio historial.
                gestor.mostrarHistorial(); // Muestra historial.
            } // Termina else if.
            else if (opcion == 3) { // Verifica si eligio analizar el dataset CSV.
                adaptador.ejecutarAnalisisCSV(); // Ejecuta Python para analizar el CSV.
                cout << "Dataset CSV analizado correctamente." << endl; // Muestra mensaje de confirmacion.
                cout << "Revise el archivo resultados/reporte_csv.txt" << endl; // Indica donde esta el reporte.
            } // Termina else if.
            else if (opcion == 4) { // Verifica si eligio analizar con modelo.
                gestor.registrarQuejaModelo(); // Registra y analiza la queja con modelo Scikit-learn.
            } // Termina else if.
            else if (opcion == 5) { // Verifica si eligio entrenar modelos.
                adaptador.ejecutarEntrenamientoModelos(); // Ejecuta Python para entrenar los modelos.
                cout << "Modelos Scikit-learn entrenados correctamente." << endl; // Muestra mensaje de confirmacion.
                cout << "Revise la carpeta modelos y el archivo resultados/reporte_modelo.txt" << endl; // Indica donde revisar los resultados.
            } // Termina else if.
            else if (opcion == 6) { // Verifica si eligio comparar reglas y modelo.
                adaptador.ejecutarComparacionReglasModelo(); // Ejecuta Python para comparar reglas y modelo.
                cout << "Comparacion generada correctamente." << endl; // Muestra mensaje de confirmacion.
                cout << "Revise el archivo resultados/reporte_comparacion.txt" << endl; // Indica donde revisar el reporte.
            } // Termina else if.
            else if (opcion == 7) { // Verifica si eligio salir.
                cout << "Saliendo del sistema..." << endl; // Muestra mensaje de salida.
            } // Termina else if.
            else { // Se ejecuta si la opcion no es valida.
                cout << "Opcion no valida." << endl; // Muestra mensaje.
                logger.log("Opcion no valida ingresada."); // Guarda en log.
            } // Termina else.
        } // Termina try.
        catch (const exception& error) { // Captura errores.
            cout << error.what() << endl; // Muestra el error.
            logger.log(error.what()); // Guarda el error en el log.
        } // Termina catch.

    } while (opcion != 7); // Repite el menu mientras el usuario no elija salir.

    delete clasificadorReglas; // Libera la memoria dinamica del clasificador por reglas.
    delete clasificadorModelo; // Libera la memoria dinamica del clasificador con modelo.
    logger.log("Sistema SACQ finalizado."); // Registra el cierre del sistema.

    return 0; // Finaliza el programa.
} // Termina main.
