#Se determina la clase "Cliente"
class Cliente:

    #Constructo. Se define los atributos
    def __init__(self, nombre, correo, metodo_pago):
        self.nombre = nombre
        self.correo = correo
        self.metodo_pago = metodo_pago
        
    #Se define el resultado mostrado para que sea texto
    def __str__(self):
        return f"{self.nombre} - {self.correo} - {self.metodo_pago}"
