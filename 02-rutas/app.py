from flask import Flask

app = Flask(__name__)

@app.route('/')
def inicio():
    return "Pagina de Inicio"

@app.route('/contacto')
def contacto():
    return "Aqui me pudes contactar: msandovaly@miumg.edu.gt"

@app.route('/cursos')
def cursos():
    return "Cursos Realizando Desarollo Wed, Etica, Analisis de sistema 2, Arquitectura De Computadoras y Redes de Computadoras."

if __name__ == '__main__':
    app.run(debug=True)