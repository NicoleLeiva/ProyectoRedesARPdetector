from flask import Flask, render_template

app = Flask(__name__)


def leer_archivo(nombre):
    try:
        with open(nombre, "r", encoding="utf-8") as archivo:
            return archivo.read()
    except FileNotFoundError:
        return f"No se encontró el archivo {nombre}."


@app.route("/")
def inicio():
    alertas = leer_archivo("alertas.txt")
    reporte_ia = leer_archivo("reporte_ia.txt")

    estado = "🟢 Red Normal"
    estado_color = "#22c55e"

    if "Cantidad de alertas detectadas            : 0" not in alertas:
        estado = "🔴 Riesgo Detectado"
        estado_color = "#ef4444"

    return render_template(
        "index.html",
        alertas=alertas,
        reporte_ia=reporte_ia,
        estado=estado,
        estado_color=estado_color
    )


if __name__ == "__main__":
    app.run(debug=True)