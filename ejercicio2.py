usuario_correcto = "alumno"
clave_correcta = "python123"

intentos = 0
acceso = False

while intentos < 3:
    print(f"Intento {intentos+1}/3")
    usuario = input("Ingrese el usuario: ")
    clave = input("Ingrese la clave: ")
    if usuario == usuario_correcto  and clave == clave_correcta:
        print("Acceso concedido")
        acceso = True
        break
    else: 
        intentos += 1
        print("Error: credenciales inválidas")
        
if not acceso:
    print("Cuenta bloqueada")

if acceso:
    while True:
       print("1. Ver estado de inscripción  2. Cambiar clave  3. Mostrar mensaje motivacional  4. Salir")
       opcion = input("Ingrese una opción: ")
       while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 4:
           print("Error")
           opcion = input("Ingrese un número correcto (1-4): ")

       if opcion == "1":
               print("Inscripto")

       elif opcion == "2":
               nueva_clave = input("Ingrese la nueva clave: ")
               while len(nueva_clave) < 6:
                   print("Error: la clave debe tener 6 caracteres como minimo.")
                   nueva_clave = input("Ingrese la clave nuevamente: ")

               confirmacion = input("Ingrese la clave nuevamente para confirmar: ")
               
               while nueva_clave != confirmacion:
                       print("Error: las claves no coinciden.")
                       confirmacion = input("Confirme nuevamente: ")
               clave_correcta = nueva_clave

       elif opcion == "3":
               print("Cree en ti mismo, el mundo necesita tu luz.")

       elif opcion == "4":
               break