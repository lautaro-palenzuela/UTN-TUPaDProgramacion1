lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

while True:
    nombre_operador = input("Ingrese el nombre del operador: ")
    if nombre_operador.isalpha() and nombre_operador != "":
        break
    else:
        print("Error: solo se permiten letras y no puede estar vacío.")

print("\nBienvenido,", nombre_operador)

opcion = 0
while opcion != 5:
    print("\n--- MENÚ DE AGENDA ---")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    opcion_str = input("Seleccione una opción: ")

    if not opcion_str.isdigit():
        print("Error: ingrese un número válido.")
        continue

    opcion = int(opcion_str)

    if opcion == 1:
        while True:
            dia_input = input("Elija día (1 - Lunes, 2 - Martes): ")
            if dia_input == "1" or dia_input == "2":
                break
            else:
                print("Error: seleccione un día válido.")

        while True:
            nombre_paciente = input("Ingrese nombre del paciente: ")
            if nombre_paciente.isalpha() and nombre_paciente != "":
                break
            else:
                print("Error: solo se permiten letras y no puede estar vacío.")

        if dia_input == "1":  
            if (lunes1 == nombre_paciente or 
                lunes2 == nombre_paciente or 
                lunes3 == nombre_paciente or 
                lunes4 == nombre_paciente):
                print("Error: el paciente ya tiene un turno asignado este día.")
            else:
                if lunes1 == "":
                    lunes1 = nombre_paciente
                elif lunes2 == "":
                    lunes2 = nombre_paciente
                elif lunes3 == "":
                    lunes3 = nombre_paciente
                elif lunes4 == "":
                    lunes4 = nombre_paciente
                else:
                    print("No hay cupos disponibles para Lunes.")
                    continue
                print(f"Turno reservado para {nombre_paciente} el Lunes")

        elif dia_input == "2":  
            if (martes1 == nombre_paciente or 
                martes2 == nombre_paciente or 
                martes3 == nombre_paciente):
                print("Error: el paciente ya tiene un turno asignado este día.")
            else:
                if martes1 == "":
                    martes1 = nombre_paciente
                elif martes2 == "":
                    martes2 = nombre_paciente
                elif martes3 == "":
                    martes3 = nombre_paciente
                else:
                    print("No hay cupos disponibles para Martes.")
                    continue
                print(f"Turno reservado para {nombre_paciente} el Martes")

    elif opcion == 2:
        while True:
            dia_input = input("Elija día (1 - Lunes, 2 - Martes): ")
            if dia_input == "1" or dia_input == "2":
                break
            else:
                print("Error: seleccione un día válido.")

        while True:
            nombre_paciente = input("Ingrese nombre del paciente: ")
            if nombre_paciente.isalpha() and nombre_paciente != "":
                break
            else:
                print("Error: solo se permiten letras y no puede estar vacío.")

        if dia_input == "1": 
            if lunes1 == nombre_paciente:
                lunes1 = ""
            elif lunes2 == nombre_paciente:
                lunes2 = ""
            elif lunes3 == nombre_paciente:
                lunes3 = ""
            elif lunes4 == nombre_paciente:
                lunes4 = ""
            else:
                print("Paciente no encontrado en Lunes.")
                continue
            print(f"Turno cancelado para {nombre_paciente} el Lunes")

        elif dia_input == "2": 
            if martes1 == nombre_paciente:
                martes1 = ""
            elif martes2 == nombre_paciente:
                martes2 = ""
            elif martes3 == nombre_paciente:
                martes3 = ""
            else:
                print("Paciente no encontrado en Martes.")
                continue
            print(f"Turno cancelado para {nombre_paciente} el Martes")

    elif opcion == 3:
        while True:
            dia_input = input("Elija día (1 - Lunes, 2 - Martes): ")
            if dia_input == "1" or dia_input == "2":
                break
            else:
                print("Error: seleccione un día válido.")

        if dia_input == "1":  
            print("\nAgenda del Lunes:")
            if lunes1 == "":
                print("Turno 1: (libre)")
            else:
                print(f"Turno 1: {lunes1}")
            
            if lunes2 == "":
                print("Turno 2: (libre)")
            else:
                print(f"Turno 2: {lunes2}")
                
            if lunes3 == "":
                print("Turno 3: (libre)")
            else:
                print(f"Turno 3: {lunes3}")
                
            if lunes4 == "":
                print("Turno 4: (libre)")
            else:
                print(f"Turno 4: {lunes4}")

        elif dia_input == "2":  
            print("\nAgenda del Martes:")
            if martes1 == "":
                print("Turno 1: (libre)")
            else:
                print(f"Turno 1: {martes1}")
            
            if martes2 == "":
                print("Turno 2: (libre)")
            else:
                print(f"Turno 2: {martes2}")
                
            if martes3 == "":
                print("Turno 3: (libre)")
            else:
                print(f"Turno 3: {martes3}")

    elif opcion == 4:
        ocupados_lunes = 0
        if lunes1 != "":
            ocupados_lunes += 1
        if lunes2 != "":
            ocupados_lunes += 1
        if lunes3 != "":
            ocupados_lunes += 1
        if lunes4 != "":
            ocupados_lunes += 1

        ocupados_martes = 0
        if martes1 != "":
            ocupados_martes += 1
        if martes2 != "":
            ocupados_martes += 1
        if martes3 != "":
            ocupados_martes += 1

        print("\n--- RESUMEN GENERAL ---")
        print(f"Lunes: {ocupados_lunes}/4 turnos ocupados")
        print(f"Martes: {ocupados_martes}/3 turnos ocupados")

        if ocupados_lunes > ocupados_martes:
            print("Día con más turnos: Lunes")
        elif ocupados_martes > ocupados_lunes:
            print("Día con más turnos: Martes")
        else:
            print("Empate en cantidad de turnos")

    elif opcion == 5:
        print("Sistema cerrado.")
    else:
        print("Error: opción fuera de rango.")

print("Fin del programa.")