from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/")
def inicio():
    return render_template("index.html")

def formato_pesos(monto):
    return f"${monto:,}".replace(",", ".")


@app.route("/ejercicio1", methods=["GET", "POST"])
def ejercicio1():
    if request.method == "GET":
        return render_template("ejercicio1.html")

    nombre = request.form.get("nombre", "").strip()
    edad = request.form.get("edad", default=-1, type=int)
    cantidad = request.form.get("cantidad", default=0, type=int)

    if not nombre or edad < 0 or cantidad < 1:
        return render_template(
            "resultado_compra.html",
            error="Ingresa tu nombre, una edad válida y al menos un tarro."
        )

    precio_tarro = 9000
    total_sin_descuento = cantidad * precio_tarro

    if edad < 18:
        porcentaje = 0
    elif edad <= 30:
        porcentaje = 15
    else:
        porcentaje = 25

    descuento = total_sin_descuento * porcentaje // 100
    total_a_pagar = total_sin_descuento - descuento

    return render_template(
        "resultado_compra.html",
        nombre=nombre,
        total_sin_descuento=formato_pesos(total_sin_descuento),
        porcentaje=porcentaje,
        descuento=formato_pesos(descuento),
        total_a_pagar=formato_pesos(total_a_pagar)
    )

@app.route("/ejercicio2", methods=["GET", "POST"])
def ejercicio2():
    nombre = ""
    mensaje = ""

    if request.method == "POST":
        nombre = request.form.get("nombre", "")
        contrasena = request.form.get("contrasena", "")

        if nombre == "juan" and contrasena == "admin":
            mensaje = "Bienvenido administrador juan"
        elif nombre == "pepe" and contrasena == "user":
            mensaje = "Bienvenido usuario pepe"
        else:
            mensaje = "Usuario o contraseña incorrectos"

    return render_template("ejercicio2.html", nombre=nombre, mensaje=mensaje)

if __name__ == "__main__":
    app.run()