from flask import Flask

app = Flask(__name__)

@app.route('/')
def inicio():
    return "Ve a /estudiante/nombre aparece un mensaje personalizado "

@app.route('/estudiante/<nombre>')
def perfil_estudiante(nombre):
    return f"Perfil de {nombre}"

if __name__ == '__main__':
    app.run(debug=True)