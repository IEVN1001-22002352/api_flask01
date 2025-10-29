from flask import Flask, render_template, request

app=Flask(__name__)

@app.route('/')
def home():
    return "Hello, World!"


@app.route("/index")
def index():
    titulo="IEVN 1001"
    listado=["Python", "Flask", "HTML", "CSS", "JavaScript"]
    return render_template('index.html', titulo=titulo, listado=listado)

@app.route("/aporb")
def aporb():
    return render_template('aporb.html')

@app.route("/resultado", methods=['POST'])
def resultado():
    n1=request.form.get("a")
    n2=request.form.get("b")
    return "La multiplicaión de {} y {} es {} ".format(n1,n2,int(n1)*int(n2))

@app.route("/distancia", methods=['GET','POST'])
def distancia():
    if request.method == 'POST':
        x1 = request.form.get("x1", "0")
        y1 = request.form.get("y1", "0")
        x2 = request.form.get("x2", "0")
        y2 = request.form.get("y2", "0")
        # Convertimos solo si no están vacíos
        if x1 == "" or y1 == "" or x2 == "" or y2 == "":
            mensaje = "Por favor, llena todos los campos antes de calcular."
        else:
            x1 = float(x1)
            y1 = float(y1)
            x2 = float(x2)
            y2 = float(y2)

            distancia = ((x2 - x1)**2 + (y2 - y1)**2)**0.5

            mensaje = "La distancia entre x1:{} y1:{} y x2:{} y2:{} es: {:.2f}".format(
                x1, y1, x2, y2, distancia
            )

        return render_template('distancia.html', distancia=mensaje)

    return render_template('distancia.html', distancia="")


@app.route("/figuras", methods=['GET','POST'])
def figuras():
    return render_template('figuras.html')    

@app.route("/hola")
def func():
    return "<h1>¡Hola!</h1>"

@app.route("/user/<string:user>")
def user(user):
    return "<h1>¡Adiós, {}!</h1>".format(user)

@app.route("/square/<int:num>")
def square(num):
    return "<h1>The square of {} is {}.</h1>".format(num, num**2)

@app.route("/repeat/<string:text>/<int:times>")
def repeat(text, times):
    return "<h1>"+" ".join([text]*times)+"</h1>"

@app.route("/suma/<float:a>/<float:b>")
def suma(a, b):
    return "<h1>The sum of {} and {} is {}.</h1>".format(a,b, a+b)

@app.route("/prueba")
def func12(a, b):
    return "<h1>The sum of {} and {} is {}.</h1>".format(a,b, a+b)

if __name__=='__main__':
    app.run(debug=True)