from scapy.all import sniff, ARP
from detector import DetectorARP


detector = DetectorARP()


def convertir_paquete_a_evento(paquete):
    arp = paquete[ARP]

    if arp.op == 1:
        tipo = "request"
    elif arp.op == 2:
        tipo = "reply"
    else:
        tipo = "otro"

    evento = {
        "tipo": tipo,
        "ip_origen": arp.psrc,
        "mac_origen": arp.hwsrc,
        "ip_destino": arp.pdst,
        "mac_destino": arp.hwdst
    }

    return evento


def procesar_paquete(paquete):
    if paquete.haslayer(ARP):
        evento = convertir_paquete_a_evento(paquete)
        detector.procesar_evento(evento)


print("Capturando 30 paquetes ARP reales...")
print("Mientras captura, puedes hacer ping al router para generar tráfico.\n")

sniff(
    filter="arp",
    prn=procesar_paquete,
    store=False,
    count=30
)

print("\nCaptura finalizada.")
detector.mostrar_tabla()
detector.guardar_alertas()