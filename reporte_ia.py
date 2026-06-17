import subprocess
import re

MODELO = "gemma3:1b"


def limpiar_texto(texto):
    texto = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", texto)
    return texto.strip()


def extraer_numero(patron, texto, default=0):
    coincidencia = re.search(patron, texto)
    if coincidencia:
        return int(coincidencia.group(1))
    return default


def extraer_alertas(texto):
    return re.findall(r"Tipo de alerta:\s*(.+)", texto)


with open("alertas.txt", "r", encoding="utf-8") as archivo:
    reporte = archivo.read()


paquetes = extraer_numero(r"Cantidad total de paquetes ARP analizados\s*:\s*(\d+)", reporte)
alertas_cantidad = extraer_numero(r"Cantidad de alertas detectadas\s*:\s*(\d+)", reporte)
dispositivos = extraer_numero(r"Cantidad de asociaciones IP-MAC registradas\s*:\s*(\d+)", reporte)
alertas_detectadas = extraer_alertas(reporte)

estado = "Normal" if alertas_cantidad == 0 else "Advertencia"


# Si no hay alertas, generamos un reporte fijo y confiable.
if alertas_cantidad == 0:
    respuesta = f"""Estado de la red:
Normal

Resumen:
Se analizaron {paquetes} paquetes ARP y se identificaron {dispositivos} asociaciones IP-MAC en la red local. No se detectaron comportamientos anómalos durante la captura.

¿Qué es ARP?
ARP permite conocer qué dirección MAC corresponde a una dirección IP dentro de una red local.

Alertas:
No se detectaron anomalías.

Recomendación:
No es necesaria ninguna acción por parte del usuario.
"""

else:
    lista_alertas = "\n".join(f"- {alerta}" for alerta in alertas_detectadas)

    prompt = f"""
Explica resultados de un detector ARP.

Datos comprobados:
Paquetes analizados: {paquetes}
Dispositivos detectados: {dispositivos}
Cantidad de alertas: {alertas_cantidad}
Alertas detectadas:
{lista_alertas}

Reglas:
- Responde únicamente en español.
- No inventes alertas.
- No menciones alertas que no estén en la lista.
- No menciones SOC, IDS, IPS, VLAN, DDoS, antivirus, malware, Sysmon, Zeek o firewalls.
- No hables de configuraciones incorrectas.
- Máximo 130 palabras.

Formato obligatorio:

Estado de la red:
Advertencia

Resumen:
[Explica brevemente qué ocurrió.]

¿Qué es ARP?
ARP permite conocer qué dirección MAC corresponde a una dirección IP dentro de una red local.

Alertas:
[Explica únicamente las alertas listadas.]

Recomendación:
[Una recomendación corta.]
"""

    resultado = subprocess.run(
        ["ollama", "run", MODELO, prompt],
        text=True,
        capture_output=True,
        encoding="utf-8"
    )

    respuesta = limpiar_texto(resultado.stdout)


with open("reporte_ia.txt", "w", encoding="utf-8") as archivo:
    archivo.write("REPORTE EXPLICADO POR IA\n")
    archivo.write("========================\n\n")
    archivo.write(respuesta)


print("Reporte generado por IA.")
print("Archivo creado: reporte_ia.txt")