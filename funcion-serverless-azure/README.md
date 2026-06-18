# ⚡ funcion-serverless-azure - Arquitectura Serverless y FaaS con Azure Functions

> **Proyecto Académico Profesional**: Implementación de una arquitectura de Computación sin Servidor (Serverless / Function-as-a-Service - FaaS) utilizando el modelo de programación v2 de Azure Functions en Python para la ingesta y respuesta rápida de mensajes.

---

## 📐 Patrones de Arquitectura Implementados

Este proyecto ha sido desarrollado siguiendo estándares profesionales y evaluando los siguientes patrones arquitectónicos:

### 1. Computación sin Servidor (FaaS - Function-as-a-Service)
La lógica de ejecución no requiere de la administración, aprovisionamiento o mantenimiento de un servidor web persistente. La infraestructura escala automáticamente a cero cuando no hay tráfico, y se activa bajo demanda optimizando costos y recursos computacionales.

### 2. Despliegue Orientado a Eventos HTTP (Event-Driven HTTP Trigger)
La ejecución de la función es desencadenada exclusivamente por eventos externos de red en forma de peticiones HTTP. Utiliza el modelo de programación v2 de Python en Azure, estructurando las rutas y métodos directamente mediante decoradores modernos en el código base.

### 3. Desacoplamiento de Datos (Payload Agnosticism)
El servicio está diseñado para procesar datos de manera flexible. Acepta y procesa parámetros dinámicos de entrada tanto por la cadena de consulta (Query String) como a través del cuerpo de la petición (JSON Body), sanitizando entradas nulas y retornando respuestas estandarizadas.

---

## 🧱 Arquitectura de la Función

```
           ┌────────────────────────────────────────────────────────┐
           │                  Azure Functions Host                  │
           │                                                        │
           │                 ┌──────────────────────┐               │
           │  Petición HTTP  │    HTTP Trigger      │               │
  ─────────┼────────────────►│  (Route: /api/hello) │               │
    (GET)  │                 └──────────┬───────────┘               │
           │                            │                           │
           │                            ▼                           │
           │                 ┌──────────────────────┐               │
           │                 │    Procesamiento     │               │
           │                 │ (Filtro e Inferencia)│               │
           │                 └──────────┬───────────┘               │
           │                            │                           │
           │                            ▼                           │
           │                 ┌──────────────────────┐               │
           │                 │   Respuesta JSON     │               │
  ◄────────┼─────────────────┤ (Status: 200 OK)     │               │
    (JSON) │                 └──────────────────────┘               │
           └────────────────────────────────────────────────────────┘
```

---

## 📂 Estructura del Proyecto

El código fuente está estructurado de forma minimalista y organizada, optimizado para el motor de Azure Functions Core Tools:

* 🚀 **`function_app.py`**: Punto de entrada del host de Azure Functions. Define la aplicación de funciones, la configuración del nivel de autorización (`ANONYMOUS`), la ruta del endpoint (`/hello`) y la lógica de negocio.
* ⚙️ **`local.settings.json`**: Configuración de variables de entorno del host local, incluyendo la definición de runtime y opciones de storage en emulación.
* 🛠️ **`host.json`**: Configuración del motor y comportamiento global del host de funciones (versiones de extensiones, logging, etc.).
* 📦 **`requirements.txt`**: Lista de dependencias del runtime (paquete base `azure-functions`).
* 📁 **`.vscode/`**: Configuración de desarrollo local optimizada para la depuración y despliegue rápido desde VS Code.

---

## 🛠️ Requisitos previos

Únicamente necesitas tener instalado en tu máquina:
* **Python 3.9, 3.10 o 3.11** (versiones oficialmente soportadas para Python en Azure Functions).
* [Azure Functions Core Tools v4.x](https://learn.microsoft.com/es-es/azure/azure-functions/functions-run-local) (necesario para emular el entorno de Azure en local).
* [VS Code](https://code.visualstudio.com/) con la extensión oficial de **Azure Functions** (Recomendado para testing y depuración).

---

## 🚀 Instrucciones de Ejecución

Sigue estos pasos para levantar e iniciar la función localmente:

### 1. Crear y activar el entorno virtual
Ubícate dentro de la carpeta `funcion-serverless-azure` y ejecuta:

* En Windows:
  ```powershell
  python -m venv .venv
  .venv\Scripts\activate
  ```
* En Linux / macOS:
  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

### 2. Instalar dependencias del proyecto
Con el entorno virtual activo, instala las librerías necesarias ejecutando:
```bash
pip install -r requirements.txt
```

### 3. Verificar el archivo de configuración local
Asegúrate de que el archivo [local.settings.json](file:///c:/Arquitectura/funcion-serverless-azure/local.settings.json) tenga la configuración para desarrollo local:
```json
{
  "IsEncrypted": false,
  "Values": {
    "FUNCTIONS_WORKER_RUNTIME": "python",
    "AzureWebJobsStorage": "UseDevelopmentStorage=true"
  }
}
```

### 4. Arrancar la función localmente
Ejecuta el siguiente comando para iniciar el emulador de Azure:
```bash
func start
```
Verás que el host carga la función y te proporciona la dirección de acceso en la terminal:
`Http Trigger [GET]: http://localhost:7071/api/hello`

---

## 📡 Portales de Acceso y Pruebas

Una vez desplegada y activa, puedes consumir y testear la función a través de las siguientes opciones:

### 1. Consulta directa con Parámetros por URL (Query String)
Envía una petición GET enviando el parámetro `msj`:
👉 **[http://localhost:7071/api/hello?msj=Ariel](http://localhost:7071/api/hello?msj=Ariel)**

* **Respuesta Esperada (JSON):**
  ```json
  {
    "message": "Hola Ariel desde gestor de colas (Azure Serverless)"
  }
  ```

### 2. Consulta con Parámetros por Cuerpo (JSON Body)
Puedes probar enviando una petición HTTP con el payload en el body:
* **Método**: `GET`
* **URL**: `http://localhost:7071/api/hello`
* **Headers**: `Content-Type: application/json`
* **Cuerpo (JSON)**:
  ```json
  {
    "msj": "Felipe"
  }
  ```
* **Respuesta Esperada (JSON):**
  ```json
  {
    "message": "Hola Felipe desde gestor de colas (Azure Serverless)"
  }
  ```

### 3. Respuesta por Defecto
Si no envías ningún parámetro, el sistema maneja la solicitud de forma elegante utilizando un fallback por defecto:
👉 **[http://localhost:7071/api/hello](http://localhost:7071/api/hello)**

* **Respuesta Esperada (JSON):**
  ```json
  {
    "message": "Hola Invitado desde gestor de colas (Azure Serverless)"
  }
  ```

---

## 🛡️ Resiliencia y Buenas Prácticas

* **Modelo de Programación v2**: Adopta el nuevo enfoque orientado a decoradores nativos de Azure Functions, eliminando los archivos `function.json` redundantes y manteniendo toda la configuración y código centralizados en un único archivo modular.
* **Control de Excepciones**: Implementa validación robusta al decodificar peticiones JSON de forma que, si el cliente envía un cuerpo JSON mal estructurado o inválido, la función no colapse (`except ValueError`) y continúe su ejecución procesando el valor por defecto de manera segura.
