from datetime import datetime


class DetectorARP:
    def __init__(self):
        self.tabla_ip_mac = {}
        self.contador_arp = 0
        self.solicitudes_vistas = set()
        self.alertas = []

    def procesar_evento(self, evento):
        self.contador_arp += 1

        tipo = evento["tipo"]
        ip_origen = evento["ip_origen"]
        mac_origen = evento["mac_origen"]
        ip_destino = evento["ip_destino"]

        print("--------------------------------")
        print(f"Tipo ARP: {tipo}")
        print(f"IP origen: {ip_origen}")
        print(f"MAC origen: {mac_origen}")
        print(f"IP destino: {ip_destino}")
        print(f"MAC destino: {evento['mac_destino']}")

        if tipo == "request":
            self.solicitudes_vistas.add(ip_destino)

        if tipo == "reply":
            self.detectar_reply_sospechoso(ip_origen)

        self.detectar_spoofing(ip_origen, mac_origen)
        self.detectar_flooding()

    def registrar_alerta(self, tipo, descripcion, detalles):
        print(f"\nALERTA: {tipo}")
        print(descripcion)

        self.alertas.append({
            "tipo": tipo,
            "descripcion": descripcion,
            "detalles": detalles
        })

    def detectar_spoofing(self, ip, mac):
        if ip in self.tabla_ip_mac:
            mac_anterior = self.tabla_ip_mac[ip]

            if mac_anterior != mac:
                self.registrar_alerta(
                    "Posible ARP Spoofing",
                    "Se detectó un cambio en la asociación entre una dirección IP y una dirección MAC.",
                    {
                        "IP afectada": ip,
                        "MAC anterior": mac_anterior,
                        "MAC nueva": mac
                    }
                )
        else:
            self.tabla_ip_mac[ip] = mac

    def detectar_flooding(self):
        limite = 50

        if self.contador_arp == limite:
            self.registrar_alerta(
                "Posible ARP Flooding",
                "Se detectó una cantidad inusual de paquetes ARP procesados.",
                {
                    "Paquetes ARP procesados": self.contador_arp,
                    "Límite configurado": limite
                }
            )

    def detectar_reply_sospechoso(self, ip_origen):
        if ip_origen not in self.solicitudes_vistas:
            self.registrar_alerta(
                "ARP Reply sospechoso",
                "Se recibió una respuesta ARP sin haber registrado una solicitud previa para esa dirección.",
                {
                    "IP origen de la respuesta": ip_origen
                }
            )

    def mostrar_tabla(self):
        print("\nTabla IP-MAC actual:")
        for ip, mac in self.tabla_ip_mac.items():
            print(f"{ip} -> {mac}")

    def guardar_alertas(self):
        with open("alertas.txt", "w", encoding="utf-8") as archivo:
            archivo.write("==================================================\n")
            archivo.write("        REPORTE DE ANÁLISIS DE TRÁFICO ARP\n")
            archivo.write("==================================================\n\n")

            archivo.write(f"Fecha de generación: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")

            archivo.write("Resumen\n")
            archivo.write("--------------------------------------------------\n")
            archivo.write(f"Cantidad total de paquetes ARP analizados : {self.contador_arp}\n")
            archivo.write(f"Cantidad de alertas detectadas            : {len(self.alertas)}\n")
            archivo.write(f"Cantidad de asociaciones IP-MAC registradas: {len(self.tabla_ip_mac)}\n\n")

            if not self.alertas:
                archivo.write("No se detectaron alertas durante el análisis.\n\n")
            else:
                for i, alerta in enumerate(self.alertas, start=1):
                    archivo.write(f"Alerta #{i}\n")
                    archivo.write("--------------------------------------------------\n")
                    archivo.write(f"Tipo de alerta: {alerta['tipo']}\n\n")
                    archivo.write("Descripción:\n")
                    archivo.write(f"{alerta['descripcion']}\n\n")
                    archivo.write("Detalles:\n")

                    for clave, valor in alerta["detalles"].items():
                        archivo.write(f"- {clave}: {valor}\n")

                    archivo.write("\n")

            archivo.write("Tabla IP-MAC registrada\n")
            archivo.write("--------------------------------------------------\n")

            for ip, mac in self.tabla_ip_mac.items():
                archivo.write(f"{ip} -> {mac}\n")

            archivo.write("\n==================================================\n")
            archivo.write("Fin del reporte\n")
            archivo.write("==================================================\n")

        print("\nArchivo alertas.txt generado correctamente.")