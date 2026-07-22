from flask import Flask, render_template
import requests

app = Flask(__name__)

SERVER_IP = "polymc.xero.lol"
VERSIONS = "1.16 - 1.21.11"

@app.route('/')
def inicio():
    # 1. Intentamos consultar la API de Minecraft Java
    url_java = f"https://api.mcsrvstat.us/2/{SERVER_IP}"
    
    try:
        respuesta = requests.get(url_java, timeout=5).json()
        online = respuesta.get("online", False)
        
        # 2. Si dice que no está online, probamos con la API de Bedrock por si acaso
        if not online:
            url_bedrock = f"https://api.mcsrvstat.us/bedrock/2/{SERVER_IP}"
            respuesta = requests.get(url_bedrock, timeout=5).json()
            online = respuesta.get("online", False)

        jugadores_online = respuesta.get("players", {}).get("online", 0)
        jugadores_max = respuesta.get("players", {}).get("max", 0)
        icon = respuesta.get("icon", None)

    except Exception as e:
        print(f"Error al consultar el servidor: {e}")
        online = False
        jugadores_online = 0
        jugadores_max = 0
        icon = None

    datos_servidor = {
        "ip": SERVER_IP,
        "versiones": VERSIONS,
        "online": online,
        "jugadores_online": jugadores_online,
        "jugadores_max": jugadores_max,
        "icon": icon
    }

    return render_template('index.html', server=datos_servidor)

if __name__ == '__main__':
    app.run(debug=True)