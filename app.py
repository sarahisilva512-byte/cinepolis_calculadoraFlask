#app.py


from flask import Flask, render_template, request

app = Flask(__name__)

PRECIO_BOLETA = 12000

@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None
    
    if request.method == "POST":
        try:
            nombre = request.form.get("nombre", "").strip()
            cantidad_compradores = int(request.form.get("cantidad_compradores", 1))
            tiene_tarjeta = request.form.get("tarjeta") == "si"
            cantidad_boletas = int(request.form.get("cantidad_boletas", 0))
            
            # Validaciones
            if not nombre:
                resultado = {"error": "Debes escribir un nombre"}
            elif cantidad_boletas < 1:
                resultado = {"error": "La cantidad de boletas debe ser al menos 1"}
            elif cantidad_boletas > 7:
                resultado = {"error": "No se pueden comprar más de 7 boletas por persona"}
            else:
                # Calcular subtotal sin descuentos
                subtotal = cantidad_boletas * PRECIO_BOLETA
                
                # Descuento por cantidad
                if cantidad_boletas >= 6:
                    descuento_cantidad = 0.15
                elif cantidad_boletas >= 3:
                    descuento_cantidad = 0.10
                else:
                    descuento_cantidad = 0.0
                
                valor_con_desc_cantidad = subtotal * (1 - descuento_cantidad)
                
                # Descuento adicional por tarjeta Cineco
                descuento_tarjeta = 0.10 if tiene_tarjeta else 0.0
                valor_final = valor_con_desc_cantidad * (1 - descuento_tarjeta)
                
                # Resultado final
                resultado = {
                    "nombre": nombre,
                    "cantidad_boletas": cantidad_boletas,
                    "subtotal": subtotal,
                    "descuento_cantidad_porcentaje": int(descuento_cantidad * 100),
                    "valor_con_desc_cantidad": round(valor_con_desc_cantidad),
                    "descuento_tarjeta_porcentaje": int(descuento_tarjeta * 100),
                    "valor_final": round(valor_final),
                    "max_boletas": 7
                }
                
        except ValueError:
            resultado = {"error": "Ingresa numeros validos en los campos numericos"}
    
    return render_template("index.html", resultado=resultado)


if __name__ == "__main__":
    app.run(debug=True)