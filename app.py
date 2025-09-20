from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def flores_amarillas():
    data = {
        "titulo": "Mi bebé chiquito",
        "mensaje": "Amor mío, hoy comienza la primavera en el calendario, pero desde que llegaste a mi vida cada día florece en mi corazón, gracias por ser mi alegría, mi paz y mi tranquilidad. Que este 21 de septiembre sea solo un recordatorio de que contigo todos mis días son coloridos y llenos de vida. Te amo con todo mi corazón ❤️"
    }
    return render_template('index.html', **data)

if __name__ == '__main__':
    # Usamos la configuración por defecto (host='0.0.0.0' para producción)
    app.run(host='0.0.0.0', port=5000) 