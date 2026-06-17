# class Usuario:
#     id_usuario = 1
#     documento = 1057573697
#     nombre = "Andres"
#     apellido = "Cardenas"
#     correo = "joanandrescardenas@gmail.com"
#     telefono = "3133512288"
#     direccion = "carrera 3 # 6-105"

# # Estoy creando una instancia de mi clase usuario
# usuario_1 = Usuario()
# Andres = Usuario() 

# Andres.nombre = "Joan"

# print(usuario_1.nombre)
# print(Andres.nombre)

        # Esto es un ejercicio practico 👆🏻

lista_usuarios = [] # lista vacia para poder guardar los datos donde se van a guardar los usuarios que creemos


class usuario:
    # crear una funcion para el constructor
    def __init__(self, 
                 id_usuario:int, 
                 documento, 
                 nombre:str, 
                 apellido, 
                 correo, 
                 telefono, 
                 direccion:str):
         
        self.id_usuario = id_usuario
        self.documento = documento
        self.nombre = nombre
        self.apellido = apellido
        self.correo = correo
        self.telefono = telefono 
        self.direccion = direccion        

    def saludar(self):
        print(f"Hola, mi nombre es {self.nombre} {self.apellido}")

    # metodos o funciones base del CRUD 
    # primer metodo es crear (CREATE)
    def crear_usuario(self):
        lista_usuarios.append(self)
        print(f"✅ Se guardo con exito el usuario {self.nombre}")

    # segundo metodo es mostrar usuario (READ)   
    def ver_usuario(self):
        print(f"ID: {self.id_usuario} Nombre: {self.nombre} Apellido: {self.apellido}")

    # tercer metodo es actualizar (UPDATE)
    def actualizar_usuario(self, nuevo_nombre, nuevo_apellido):
        self.nombre = nuevo_nombre
        self.apellido = nuevo_apellido
        print(f"✅ EXITO: El usuario ha sido axtulizado a {self.nombre} {self.apellido}.")

    # cuarto metodo esa eliminar (DELETE(remove))
    def elmininar_usuario(self):
        if self in lista_usuarios:
            lista_usuarios.remove(self)
            print(f"✅ EXITO: El usuario {self.nombre} ha sido eliminado")
        else:
            print(f"❌ ADVERTENCIA: El usuario {self.nombre} no existe en el sistema")


# crear una instancia de la clase usuario
usuario_1 = usuario(1,
                    1057573697,
                    "Andres",
                    "cardenas",
                    "joananrescardenas@gmail.com",
                    "3133512288",
                    "carrera 3 # 6-105")

usuario_2 = usuario(2,
                    1234567893,
                    "Joan",
                    "cardenas",
                    "joan@gmail.com",
                    "3124567896",
                    "calle 3 # 8-45")

# llame los metodos o funciones de la clase usuario
usuario_1.saludar() 
usuario_2.saludar()

# llamar los metodos READ
usuario_1.ver_usuario()
print(f"lista_usuarios {lista_usuarios}") # lista vacia

# llamar los metodos CREATE
usuario_1.crear_usuario()
usuario_2.crear_usuario()

print(f"lista_usuarios {lista_usuarios[0].nombre}") # andres 
print(f"lista_usuarios {lista_usuarios[1].nombre}") # joan

usuario_1.ver_usuario()
usuario_2.ver_usuario()

# llamar los metodos update
usuario_1.actualizar_usuario("Messi","Ronaldo")
usuario_1.ver_usuario()

# llamr los metodos delete
usuario_2.elmininar_usuario()
usuario_2.ver_usuario()

# llammar los atributos de la clase usuario
print(usuario_1.nombre)
print(usuario_2.nombre)

