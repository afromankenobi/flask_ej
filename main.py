from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def menu():
    return render_template("menu.html")

@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    if request.method == "POST":
        n1 = int(request.form["n1"])
        n2 = int(request.form["n2"])
        n3 = int(request.form["n3"])
        asis = int(request.form["asis"])

        promedio = (n1 + n2 + n3) / 3
        aprobado = promedio >= 40 and asis >= 75

        resultado = "Aprobado" if aprobado else "Reprobado"

        return render_template("ejercicio1.html",
                               promedio=promedio,
                               resultado=resultado)
    return render_template("ejercicio1.html")

@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    if request.method == "POST":
        n1 = request.form["n1"]
        n2 = request.form["n2"]
        n3 = request.form["n3"]

        nombres = [n1, n2, n3]
        mayor = max(nombres, key=len)
        largo = len(mayor)

        return render_template("ejercicio2.html",
                               mayor=mayor,
                               largo=largo)
    return render_template("ejercicio2.html")

if __name__ == "__main__":
    app.run(debug=True)
