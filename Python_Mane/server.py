from flask import Flask, request, jsonify

app = Flask(__name__)


def construir_mensaje(datos):
    norte = int(datos.get("norte", 0))
    sur = int(datos.get("sur", 0))
    return f"{norte} carros norte {sur} carros sur"


def decidir_semaforo(datos):
    norte = int(datos.get("norte", 0))
    sur = int(datos.get("sur", 0))

    if norte > sur:
        return "verde norte"
    if sur > norte:
        return "verde sur"
    return "amarillo"


@app.route("/traffic", methods=["POST"])
def traffic():
    datos = request.get_json(silent=True) or {}
    mensaje = construir_mensaje(datos)
    print(mensaje)

    respuesta = {
        "decision": decidir_semaforo(datos),
        "mensaje": mensaje,
    }

    return jsonify(respuesta)


if __name__ == "__main__":
    app.run(port=5000)