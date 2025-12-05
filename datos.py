import csv 
import os

def iniciar_datos ():
    if not os.path.exists("login.csv"):
        with open ("login.csv", "w", newline='', encoding = "utf-8") as f:
            writers = csv.writer(f)
            writers.writerow (['usuario', 'contraseña'])
            writers.writerow(['kevin@gmail.com', 'kevin123'])

    if not os.path.exists("usuarios.csv"):
        with open("usuarios.csv", "w", newline= '', encoding= "utf-8") as k:
            writers = csv.writer(k)
            writers.writerow (["nombre", "apellido", "correo"])


def login():
    print("\n**** INICIO DE SESIÓN ****\n")
    email = input("Digite su correo electronico: \n")
    password = input("Digite su contraseña: \n")
    with open("login.csv", "r", newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for fila in reader:
            if fila['usuario'] == email and fila ['contraseña'] == password:
                print ("\n¡Credenciales correctas! Bienvenido...\n")
                return True
            
        print("Credenciales INCORRECTAS. Intente de nuevo")
        return False


def crearuser ():
    name = input("Digite el nombre a registrar: ")
    lastname = input("Digite el apellido: ")
    email = input("Digite el correo: ")

    with open("usuarios.csv", "a", newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=["nombre", "apellido", "correo"])
        writer.writerow({
            "nombre": name,
            "apellido": lastname,
            "correo": email
        })
    print ("\n¡Usuario creado correctamente!\n")


def listaruser():
    print("\n**** LISTA DE USUARIOS REGISTRADOS****\n")
    with open("usuarios.csv", "r", encoding='utf-8') as f:
        reader = csv.DictReader(f)
        #para saltar encabezadpo "next(reader)"

        for fila in reader:
            print(f"Nombre: {fila['nombre']} - Apellido: {fila['apellido']} - Correo electronico: {fila['correo']}")
        while True:
            try:
                press = int(input("\nDigite 1 para salir: "))
                if press == 1:
                    break
                else:
                    print("\nERROR. Digite una opcion valida.\n")
            except ValueError:
                print("\nERROR. Digite una opcion valida.\n")
                

def buscarporcorreo():
    print ("**** BUSCAR POR CORREO ****\n")

    email = input("Digita el correo: ")
    with open("usuarios.csv", "r", encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for fila in reader:
            if fila["correo"] == email:
                print(f"\nUSUARIO ENCONTRADO: {fila['nombre']}")
                while True:
                    try:
                        press = int(input("\nDigite 1 para salir: "))
                        if press == 1:
                            break
                        else:
                            print("\nERROR. Digite una opcion valida.\n")
                    except ValueError:
                        print("\nERROR. Digite una opcion valida.\n")
                return
        else:
            print("Usuario NO encontrado.")


def actualizar_user():
    print("**** ACTUALIZAR USUARIO ****\n")
    email = input("Digite el correo para ubicar el usuario: ")
    usuarios = []
    encontrado = False
    with open("usuarios.csv", "r", encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for fila in reader:
            if fila["correo"] == email:
                print(f"\nUsuario: {fila['nombre']}\nDigite los nuevos datos.\n")
                fila["nombre"] = input ("Digite el nuevo nombre: ")
                fila["apellido"] = input("Digite el nuevo apellido: ")
                fila["correo"] = input("Digite el correo nuevo: ")
                print("\n¡DATOS ACTUALIZADOS!\n")
                encontrado = True
            usuarios.append(fila)
    if not encontrado:
        print("Usuario no encontrado")
        return
    with open("usuarios.csv", "w", newline='', encoding='utf-8') as f:
        writen = csv.DictWriter(f, fieldnames=["nombre", "apellido", "correo"])
        writen.writeheader()
        writen.writerows(usuarios)
    print("\n¡Usuario actualizado correctamente!\n")


def eliminar():
    print("**** ELIMINAR USUARIO ****\n")
    email = input("Digite el correo de la persona que desea eliminar: ")
    user = []
    eliminado = False
    with open("usuarios.csv", "r", encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for fila in reader:
            if fila["correo"] != email.lower():
                user.append(fila)
            else:
                eliminado = True
    if not eliminado:
        print("ERROR. Usuario no encontrado. Intente nuevamente.")
        return
    with open("usuarios.csv", "w", newline='', encoding='utf-8') as f:
        writer = csv.DictWriter (f, fieldnames=["nombre", "apellido", "correo"])
        writer.writeheader()
        writer.writerows(user)

    print("\n¡USUARIO ELIMINADO CORRECTAMENTE!\n")


def menu ():
    while True:
        try:
            print("\n**** MENÚ PRINCIPAL ****\n")
            select = int(input("1. Crear usuario.\n2. Listar usuarios.\n3. Actualizar usuario por correo.\n4. Eliminar usuario.\n5. Buscar usuario por correo.\n6. SALIR.\n\nSeleccione una opcion: "))
            if select < 1 or select > 6:
                print("¡ERROR! Digite una opcion valida")
            elif select == 1:
                crearuser()
            elif select == 2:
                listaruser()
            elif select == 3:
                actualizar_user()
            elif select == 4:
                eliminar()
            elif select == 5:
                buscarporcorreo()
            elif select == 6:
                print("\nSaliendo del sistema... Hasta luego.\n")
                break
            else: 
                print ("¡ERROR! Digite una opcion valida")
        except ValueError:
            print("¡ERROR! Digite una opcion valida.")

def main():
    iniciar_datos()

    if login():
        menu()
# Ejecutar programa
main()