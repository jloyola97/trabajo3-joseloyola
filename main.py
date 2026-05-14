from flask import Flask, render_template, request

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/ejercicio1', methods=['GET', 'POST'])
def ejercicio1():
    promedio = None
    estado = None
    if request.method == 'POST':
        # Captura de datos numéricos desde el formulario
        nota1 = float(request.form['nota1'])
        nota2 = float(request.form['nota2'])
        nota3 = float(request.form['nota3'])
        asistencia = float(request.form['asistencia'])

        # Cálculo del promedio
        promedio = round((nota1 + nota2 + nota3) / 3, 1)

        # Validación de condiciones para aprobar
        if promedio >= 40 and asistencia >= 75:
            estado = "APROBADO"
        else:
            estado = "REPROBADO"

    return render_template('ejercicio1.html', promedio=promedio, estado=estado)


@app.route('/ejercicio2', methods=['GET', 'POST'])
def ejercicio2():
    nombre_largo = None
    cantidad_caracteres = None
    lista_nombres = None
    if request.method == 'POST':
        # Captura de nombres
        nombres = [
            request.form['nombre1'].strip(),
            request.form['nombre2'].strip(),
            request.form['nombre3'].strip()
        ]

        # Almacenamos los 3 nombres en una lista
        lista_nombres = nombres

        # Determinar el nombre con más caracteres
        nombre_largo = max(nombres, key=len)
        cantidad_caracteres = len(nombre_largo)

    return render_template('ejercicio2.html', nombre=nombre_largo, cantidad=cantidad_caracteres,
                           nombresingresados=lista_nombres)


if __name__ == '__main__':
    app.run(debug=True)
