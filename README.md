# Detector de Anomalías ARP

Herramienta en Python para analizar tráfico ARP en redes Ethernet, detectar anomalías asociadas con ataques comunes y presentar los resultados mediante reportes técnicos, explicaciones generadas por IA y una interfaz web.

## Descripción del proyecto

El protocolo ARP (Address Resolution Protocol) es esencial para el funcionamiento de redes Ethernet, pero también es uno de los puntos más vulnerables ante ataques como **ARP Spoofing**. Este proyecto implementa un detector capaz de identificar comportamientos anómalos en el tráfico ARP, ya sea analizando paquetes reales capturados de la red local mediante **Scapy**, o utilizando un conjunto de eventos predefinidos para fines de demostración.

El sistema procesa cada paquete/evento ARP, mantiene una tabla de asociaciones IP-MAC, registra alertas cuando detecta comportamiento sospechoso y genera dos tipos de salida:

- Un **reporte técnico** (`alertas.txt`) con el detalle estructurado de cada alerta.
- Un **reporte explicado en lenguaje natural** (`reporte_ia.txt`), generado por un modelo de lenguaje local a través de **Ollama**.

Ambos reportes se presentan finalmente en una **interfaz web** desarrollada con Flask.

## Objetivos

- Detectar anomalías en el protocolo ARP que puedan indicar ataques de suplantación de identidad (spoofing), respuestas no solicitadas o saturación de tráfico.
- Permitir el análisis tanto de tráfico real (capturado en la red local) como de escenarios simulados, útiles para pruebas y demostraciones.
- Generar reportes técnicos legibles y explicaciones en lenguaje natural mediante un modelo de IA ejecutado localmente.
- Presentar los resultados de forma clara y accesible a través de una interfaz web.

## Amenazas detectadas

| Amenaza | Descripción | Lógica de detección |
|---|---|---|
| **ARP Spoofing** | Una misma IP aparece asociada a distintas direcciones MAC en momentos diferentes. | Se compara la MAC entrante contra la última MAC registrada para esa IP en la tabla `tabla_ip_mac`. Si cambia, se genera la alerta. |
| **ARP Reply sospechoso** | Se recibe una respuesta ARP (`reply`) sin que se haya observado previamente una solicitud (`request`) hacia esa IP. | Se mantiene un set (`solicitudes_vistas`) con las IPs de destino de los `request` vistos. Si la IP de origen de un `reply` no está en ese set, se genera la alerta. |
| **ARP Flooding** | Cantidad inusualmente alta de paquetes ARP procesados. | Se cuenta el total de paquetes/eventos procesados (`contador_arp`). La alerta se dispara una única vez, exactamente al llegar a 50 paquetes (umbral fijo en el código). |

## Herramientas utilizadas

| Herramienta | Propósito |
|---|---|
| Python 3 | Lenguaje principal del proyecto |
| Scapy | Captura y procesamiento de paquetes ARP reales |
| Wireshark | Validación visual del tráfico ARP capturado (opcional) |
| Flask | Interfaz web para visualizar resultados |
| Ollama | Generación de explicaciones en lenguaje natural (modelo `gemma3:1b`) |
| Git / GitHub | Control de versiones y almacenamiento del proyecto |

## Estructura del proyecto

```
arp-detector/
│
├── app.py              # Servidor Flask, ruta principal "/"
├── captura.py           # Captura de tráfico ARP real con Scapy
├── detector.py           # Lógica de detección de anomalías
├── eventos_prueba.py      # Eventos predefinidos para el modo simulación
├── main.py               # Orquesta el modo simulación
├── reporte_ia.py          # Genera el reporte explicado por IA (Ollama)
├── alertas.txt            # Reporte técnico generado (salida)
├── reporte_ia.txt         # Reporte explicado por IA generado (salida)
│
├── templates/
│   └── index.html         # Plantilla de la interfaz web
│
└── README.md
```

## Dependencias

- Python 3.11 o superior
- Git
- Ollama
- Wireshark (opcional, solo para validar visualmente el tráfico ARP)

Librerías de Python:

```
scapy
flask
```

## Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/kreetchy/arp-detector.git
cd arp-detector
```

### 2. Instalar dependencias de Python

Dentro de la carpeta del proyecto:

```bash
pip install scapy
pip install flask
```

Verificar que se instalaron correctamente:

```bash
pip list
```

Debe aparecer algo similar a:

```
scapy
Flask
```

### 3. Instalar Ollama

Descargar desde [ollama.com/download](https://ollama.com/download).

Verificar instalación:

```bash
ollama --version
```

Descargar el modelo utilizado por el proyecto:

```bash
ollama pull gemma3:1b
```

Comprobar que el modelo está disponible:

```bash
ollama list
```

Debe aparecer `gemma3:1b` en la lista.

> En la mayoría de instalaciones en Windows, Ollama permanece activo en segundo plano después de iniciarse. Si no es el caso, ejecuta `ollama run gemma3:1b`, espera a que aparezca `>>>` y escribe `/bye` para confirmar que el modelo responde correctamente.

## Ejecución

El proyecto tiene dos modos de funcionamiento.

### Modo 1 — Captura real de tráfico ARP

Este modo usa Scapy para escuchar tráfico ARP generado por dispositivos reales conectados a la red local.

**Paso 1.** Abrir una terminal y ejecutar:

```bash
python captura.py
```

El programa comenzará a escuchar paquetes ARP (filtro `arp`, hasta 30 paquetes).

**Paso 2.** En una segunda terminal, generar tráfico ARP, por ejemplo haciendo ping a la puerta de enlace:

```bash
ping 192.168.1.1
```

Si tu puerta de enlace es distinta, puedes obtenerla con `ipconfig` (busca *Puerta de enlace predeterminada*).

**Paso 3.** Esperar a que `captura.py` capture los 30 paquetes y se detenga automáticamente. Al finalizar, genera `alertas.txt`.

**Paso 4.** En una tercera terminal, generar el reporte explicado por IA:

```bash
python reporte_ia.py
```

Esto genera `reporte_ia.txt`.

**Paso 5.** En una cuarta terminal, levantar la interfaz web:

```bash
python app.py
```

Abrir en el navegador:

```
http://127.0.0.1:5000
```

### Modo 2 — Simulación de anomalías

Este modo utiliza eventos predefinidos (`eventos_prueba.py`) para demostrar la detección sin necesidad de tráfico real. Simula un caso de **ARP Spoofing** (la IP `192.168.1.1` cambia de MAC) y un caso de **ARP Reply sospechoso** (la IP `192.168.1.99` responde sin solicitud previa registrada).

**Paso 1.**

```bash
python main.py
```

Genera `alertas.txt`.

**Paso 2.**

```bash
python reporte_ia.py
```

Genera `reporte_ia.txt`.

**Paso 3.**

```bash
python app.py
```

Abrir en el navegador:

```
http://127.0.0.1:5000
```

Debería mostrarse el estado **🔴 Riesgo Detectado**, junto con el detalle de las alertas simuladas.

## Ejemplos de uso

### Salida en `alertas.txt`

```
==================================================
        REPORTE DE ANÁLISIS DE TRÁFICO ARP
==================================================

Fecha de generación: 2026-06-18 10:32:05

Resumen
--------------------------------------------------
Cantidad total de paquetes ARP analizados : 8
Cantidad de alertas detectadas            : 2
Cantidad de asociaciones IP-MAC registradas: 5

Alerta #1
--------------------------------------------------
Tipo de alerta: Posible ARP Spoofing

Descripción:
Se detectó un cambio en la asociación entre una dirección IP y una dirección MAC.

Detalles:
- IP afectada: 192.168.1.1
- MAC anterior: BB:BB:BB:BB:BB:BB
- MAC nueva: CC:CC:CC:CC:CC:CC
```

### Interfaz web

La interfaz (`templates/index.html`) muestra:

- Un encabezado con el **estado general de la red** (🟢 Red Normal / 🔴 Riesgo Detectado), determinado en `app.py` a partir del contenido de `alertas.txt`.
- Una tarjeta con el **reporte técnico** completo (contenido íntegro de `alertas.txt`).
- Una tarjeta con el **reporte explicado por IA** (contenido íntegro de `reporte_ia.txt`), generado localmente con `gemma3:1b`.
