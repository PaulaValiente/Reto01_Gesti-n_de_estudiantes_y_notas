"""
class Persona:
    def __init__(self,nombre,apellido,saludo="Hola",email="hola@email.com"):#constructor
        self.nombre = nombre
        self.apellido = apellido
        self.saludo = saludo
        self.email = email
        
        
    def __repr__(self):
        return f"Nombre:{self.nombre},Apellido:{self.apellido},Saludo:{self.saludo},Email:{self.email}"    

objPersona = Persona()
print(objPersona) 
"""
import random

for i in range(1,100):
    print(random.randint(2,90))