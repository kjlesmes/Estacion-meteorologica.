from flask import Flask, render_template
import os

app = Flask(__name__)

@app.route('/')
def index():
    temp = hum = pres = "No hay datos"
    
    if os.path.exists("datos_ambientales.txt"):
        with open("datos_ambientales.txt", "r") as file:
            lines = file.readlines()
            if lines:
                ultima = lines[-1]
                partes = ultima.strip().split(", ")
                if len(partes) == 4:
                    temp = partes[1].split(":")[1].strip()
                    hum = partes[2].split(":")[1].strip()
                    pres = partes[3].split(":")[1].strip()
    
    return render_template("index.html", temperatura=temp, humedad=hum, presion=pres)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
