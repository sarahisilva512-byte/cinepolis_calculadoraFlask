
from flask import Flask, render_template, request
import forms

app = Flask(__name__)

PRECIO_BOLETA = 12000

@app.route("/")
@app.route("/index")
def index():
    return render_template("index.html")


@app.route("/cine", methods=["GET", "POST"])
def cine():
    form = forms.CineForm(request.form)
    total = 0
    descuento = 0
    nombre = ""
    cantidad = 0

    if request.method == "POST" and form.validate():
        nombre = form.nombre.data
        cantidad = form.cantidad.data
        tarjeta = form.tarjeta.data

        subtotal = cantidad * PRECIO_BOLETA

        # Descuento por cantidad
        if cantidad > 5:
            descuento = subtotal * 0.15
        elif 3 <= cantidad <= 5:
            descuento = subtotal * 0.10
        else:
            descuento = 0

        total = subtotal - descuento

        # Descuento adicional por tarjeta
        if tarjeta:
            total = total - (total * 0.10)

    return render_template("resultado.html",
                           form=form,
                           nombre=nombre,
                           cantidad=cantidad,
                           total=total)

if __name__ == '__main__':
    app.run(debug=True)