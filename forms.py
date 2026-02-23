from wtforms import Form
from wtforms import StringField, IntegerField, BooleanField
from wtforms import validators

class CineForm(Form):
    nombre = StringField('Nombre', [
        validators.DataRequired(message="El nombre es requerido")
    ])
    
    cantidad = IntegerField('Cantidad de Boletas', [
        validators.DataRequired(message="La cantidad es requerida"),
        validators.NumberRange(min=1, max=7, message="Máximo 7 boletas")
    ])
    
    tarjeta = BooleanField('¿Paga con tarjeta CINECO?')