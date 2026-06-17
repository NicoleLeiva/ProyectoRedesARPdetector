eventos = [
    {
        "tipo": "request",
        "ip_origen": "192.168.1.10",
        "mac_origen": "AA:AA:AA:AA:AA:AA",
        "ip_destino": "192.168.1.1",
        "mac_destino": "00:00:00:00:00:00"
    },
    {
        "tipo": "reply",
        "ip_origen": "192.168.1.1",
        "mac_origen": "BB:BB:BB:BB:BB:BB",
        "ip_destino": "192.168.1.10",
        "mac_destino": "AA:AA:AA:AA:AA:AA"
    },
    {
        "tipo": "reply",
        "ip_origen": "192.168.1.1",
        "mac_origen": "CC:CC:CC:CC:CC:CC",
        "ip_destino": "192.168.1.10",
        "mac_destino": "AA:AA:AA:AA:AA:AA"
    },

    # Eventos para simular exceso de tráfico ARP
    {
        "tipo": "request",
        "ip_origen": "192.168.1.20",
        "mac_origen": "DD:DD:DD:DD:DD:DD",
        "ip_destino": "192.168.1.1",
        "mac_destino": "00:00:00:00:00:00"
    },
    {
        "tipo": "request",
        "ip_origen": "192.168.1.21",
        "mac_origen": "EE:EE:EE:EE:EE:EE",
        "ip_destino": "192.168.1.1",
        "mac_destino": "00:00:00:00:00:00"
    },
    {
        "tipo": "request",
        "ip_origen": "192.168.1.22",
        "mac_origen": "FF:FF:FF:FF:FF:FF",
        "ip_destino": "192.168.1.1",
        "mac_destino": "00:00:00:00:00:00"
    },
    {
        "tipo": "request",
        "ip_origen": "192.168.1.23",
        "mac_origen": "11:11:11:11:11:11",
        "ip_destino": "192.168.1.1",
        "mac_destino": "00:00:00:00:00:00"
    }
        ,
    {
        "tipo": "reply",
        "ip_origen": "192.168.1.99",
        "mac_origen": "99:99:99:99:99:99",
        "ip_destino": "192.168.1.10",
        "mac_destino": "AA:AA:AA:AA:AA:AA"
    }
]