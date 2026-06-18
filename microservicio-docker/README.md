# 🐳 microservicio-docker - Arquitectura de Microservicios Distribuidos con FastAPI y RabbitMQ

> **Proyecto Académico Profesional**: Rediseño y evolución de un sistema de mensajería síncrono/asíncrono tradicional hacia una arquitectura orientada a microservicios tolerante a fallos, implementando patrones de diseño empresariales como *Asynchronous Messaging*, *Separation of Concerns (SoC)* y *Self-Contained Deployment*.

---

## 📐 Patrones de Arquitectura Implementados

Este proyecto ha sido desarrollado e integrado bajo un enfoque arquitectónico limpio e implementando rigurosamente los siguientes patrones de software distribuido:

### 1. Despliegue Autónomo y Contenedores (Self-Contained Deployment)
Todo el ecosistema del microservicio está orquestado mediante **Docker Compose**. Los servicios de la aplicación de FastAPI (`api_microservicio`), el broker de mensajería (`gestor_rabbitmq`) y los volumenes persistentes se inician e interconectan automáticamente con una sola instrucción, eliminando la necesidad de instalar dependencias del sistema de forma local.

### 2. Comunicación Asíncrona (Asynchronous Messaging)
El acoplamiento temporal entre los procesos se elimina utilizando **RabbitMQ** como message broker mediante el protocolo **AMQP**. El microservicio publica eventos de mensajería de manera asíncrona hacia una cola dedicada, mientras que un consumidor persistente (`Background Consumer`) se encarga de escuchar y procesar los mensajes en tiempo real de manera asilada.

### 3. Arquitectura Limpia y Separación de Responsabilidades (SoC)
El código base se ha estructurado en capas independientes con responsabilidades bien definidas:
* **`config`**: Gestiona las variables de entorno de forma segura e inmutable mediante Pydantic Settings.
* **`controllers`**: Concentra la lógica de negocio y validación de payloads.
* **`infrastructure`**: Capa especializada de bajo nivel para establecer y administrar la conexión AMQP con RabbitMQ.

---

## 🧱 Arquitectura del Sistema

```
                                  ┌───────────────────────────────────┐
                                  │          Docker Network           │
                                  │         (red-arquitectura)        │
                                  │                                   │
                                  │      ┌─────────────────────┐      │
                                  │      │   RabbitMQ Broker   │      │
                                  │      │ (gestor_rabbitmq)   │      │
                                  │      └──────────┬──────────┘      │
                                  │                 ▲                 │
                                  │                 │ (AMQP)          │
 ┌────────────────────────┐       │                 │                 │
 │     Navegador Web /    │       │      ┌──────────┴──────────┐      │
 │     Cliente HTTP       ├───────┼─────►│  api_microservicio  │      │
 └──────────┬─────────────┘       │      │  (FastAPI Endpoint) │      │
            │                     │      └──────────┬──────────┘      │
            │ (HTTP: 8000)        │                 │                 │
            ▼                     │                 ▼ (Inicia Hilo)   │
 ┌────────────────────────┐       │      ┌─────────────────────┐      │
 │  Swagger UI Docs /     │       │      │  Background Worker  │      │
 │  endpoint: /messageQueue│      │      │ (Consumer Daemon)   │      │
 └────────────────────────┘       │      └─────────────────────┘      │
                                  └───────────────────────────────────┘
```

---

## 📂 Estructura del Proyecto

El código fuente está organizado de forma modular, aplicando principios **SOLID** y el patrón de diseño **Singleton** para la carga de configuraciones del sistema:

* 🐳 **`docker-compose.yml`**: Configuración multicontenedor que define los servicios para `rabbitmq` (puertos 5672 y 15672) y `api-service` (puerto 8000), usando una red dedicada y un volumen de persistencia para datos del broker.
* ⚙️ **`.env example`**: Plantilla de variables de entorno requeridas por el microservicio.
* 🚀 **`app.py`**: Punto de entrada de la aplicación FastAPI. Levanta el servidor web y arranca un hilo secundario concurrente (`threading.Thread`) que inicializa el consumidor daemonizado.
* 🛠️ **`config/settings.py`**: Proveedor de configuración estructurada que valida automáticamente las variables del archivo `.env`.
* 🛡️ **`controllers/message_controller.py`**: Controlador de mensajería que valida los parámetros, formatea el saludo y delega la publicación del evento a la capa de infraestructura.
* 📊 **`infrastructure/rabbitmq.py`**: Servicio AMQP que encapsula la publicación y consumo de colas mediante la librería `pika`.
* 🐳 **`Dockerfile`**: Configuración de compilación para dockerizar el entorno del microservicio FastAPI en Python.
* 📦 **`requirements.txt`**: Librerías de Python requeridas (`fastapi`, `pika`, `pydantic-settings`, etc.).

---

## 🛠️ Requisitos previos

Únicamente necesitas tener instalado en tu máquina:
* [Docker Desktop](https://www.docker.com/products/docker-desktop/) (que incluye Docker Compose).

---

## 🚀 Instrucciones de Ejecución

Sigue estos pasos para desplegar la arquitectura completa:

### 1. Crear variables de entorno
Crea una copia de la plantilla `.env example` con el nombre `.env`:
```bash
cp ".env example" .env
```
*(En Windows puedes hacerlo de forma manual o ejecutando `copy ".env example" .env` en CMD).*

El archivo `.env` resultante debe lucir de la siguiente manera para la ejecución con contenedores:
```env
rabbitMqHost=rabbitmq
rabbitMqUser=guest
rabbitMqPassword=guest
queueName=mensajes_saludos
```

### 2. Levantar los microservicios en Docker
Ejecuta el siguiente comando para compilar las imágenes e iniciar la arquitectura en segundo plano:
```bash
docker-compose up --build
```
Esto creará la red aislada `red-arquitectura`, configurará el volumen `rabbitmq_data` e iniciará los contenedores.

### 3. Verificar que todo esté corriendo
En otra terminal puedes verificar el estado de los contenedores ejecutando:
```bash
docker ps
```
Deberías ver listados los contenedores `api_microservicio` (puerto 8000) y `gestor_rabbitmq` (puertos 5672, 15672).

---

## 📡 Portales de Acceso y Pruebas

Una vez desplegado el sistema, puedes realizar las siguientes verificaciones:

### 1. Documentación Interactiva de la API REST (Swagger UI)
FastAPI expone la documentación autogenerada de los endpoints de la API. Accede a:
👉 **[http://localhost:8000/docs](http://localhost:8000/docs)**

Podrás probar el endpoint directamente desde la interfaz del navegador:
* `GET /messageQueue`: Publica un mensaje personalizado en el broker de RabbitMQ a través del parámetro de consulta `msj`.

### 2. Prueba Rápida por Navegador
Puedes disparar la publicación de un mensaje de prueba ingresando a la siguiente URL:
👉 **[http://localhost:8000/messageQueue?msj=Yusely](http://localhost:8000/messageQueue?msj=Yusely)**

* **Respuesta del Servidor (JSON):**
  ```json
  {
    "message": "Hola Yusely desde gestor de colas"
  }
  ```

### 3. Verificación de Ingesta en el Consumidor
Si observas los logs en la consola donde levantaste Docker Compose, verás que el worker en segundo plano consume e imprime el mensaje inmediatamente después de ser enviado:
```text
[CONSUMER] Extracted: Hola Yusely desde gestor de colas
```

### 4. Consola de Administración de RabbitMQ
Para monitorizar el tráfico de red, los exchanges y el estado de la cola `mensajes_saludos`, ingresa a:
👉 **[http://localhost:15672/](http://localhost:15672/)**
* **Usuario**: `guest`
* **Contraseña**: `guest`

---

## 🛡️ Resiliencia y Buenas Prácticas

* **Consumidor en Segundo Plano**: Inicializa la escucha de RabbitMQ de forma asíncrona dentro de un hilo secundario independiente (daemon thread). Esto previene bloqueos en el hilo principal del servidor FastAPI, permitiendo procesar peticiones HTTP y consumir eventos simultáneamente.
* **Separación Física de Datos**: RabbitMQ almacena su estado de forma persistente dentro del volumen Docker `rabbitmq_data`, aislando los datos de la infraestructura de ejecución de la API.
* **Validación Robusta**: Toda la configuración del sistema está estrictamente tipificada y validada en tiempo de ejecución a través de Pydantic, lanzando fallos preventivos detallados en caso de variables ausentes.