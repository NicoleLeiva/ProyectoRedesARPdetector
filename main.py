from detector import DetectorARP
from eventos_prueba import eventos

detector = DetectorARP()

for evento in eventos:
    detector.procesar_evento(evento)

detector.mostrar_tabla()
detector.guardar_alertas()