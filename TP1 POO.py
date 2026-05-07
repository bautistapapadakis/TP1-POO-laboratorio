class Alumno:
    def __init__(self, nombre, apellido, edad, curso):
        self.nombre = nombre
        self.nombre = apellido
        self.edad = edad
        self.edad = curso
        
    def programar(self):
        print(f"El alumno {self.nombre} {self.apellido} está programando")


while True:
    nombre = input("Ingrese el nombre: ")

    if nombre.isalpha():
        break
    else:
        print("sololetras en el nombre")


while True:
    apellido = input("Ingrese el apellido: ")

    if apellido.isalpha():
        break
    else:
        print("solo letras en el apellido")
        
        
while True:
    edad = input("Ingrese la edad: ")

    if edad.isdigit():
        edad = int(edad)

        if edad >= 1 and edad <= 30:
            break
        else:
            print("la edad debe estar entre 1 y 30años")
    else:
        print("ingrese solo números")
        

    curso = input("ingrese curso:")

alumno1 = Alumno(nombre, apellido, edad, curso)


alumno1.programar()