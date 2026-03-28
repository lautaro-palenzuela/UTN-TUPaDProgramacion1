energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""

while True:
    nombre_agente = input("Ingrese nombre del agente: ")
    if nombre_agente.isalpha() and nombre_agente != "":
        break
    else:
        print("Error: solo se permiten letras y no puede estar vacío.")

print(f"\nAgente {nombre_agente}, iniciando misión...")
print("Objetivo: Abrir la bóveda con 3 cerraduras antes de quedarte sin recursos.")

forzar_seguidas = 0

while (energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and not alarma) or (alarma and tiempo > 3):
    
    print(f"\n--- ESTADO ACTUAL ---")
    print(f"Energía: {energia}")
    print(f"Tiempo: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras_abiertas}/3")
    if alarma:
        print("ALARMA ACTIVADA")
    
    if energia <= 0:
        print("\nDERROTA: Te quedaste sin energía")
        break
    if tiempo <= 0:
        print("\nDERROTA: Se acabó el tiempo")
        break
    if alarma and tiempo <= 3:
        print("\nDERROTA: Sistema bloqueado por alarma")
        break
    if cerraduras_abiertas >= 3:
        print("\nVICTORIA: ¡Abriste las 3 cerraduras!")
        break
    
    print("\n--- ACCIONES DISPONIBLES ---")
    print("1. Forzar cerradura (-20 energía, -2 tiempo)")
    print("2. Hackear panel (-10 energía, -3 tiempo)")
    print("3. Descansar (+15 energía (máx 100), -1 tiempo)")
    
    while True:
        opcion = input("Seleccione acción (1-3): ")
        if opcion.isdigit() and opcion in ["1", "2", "3"]:
            opcion = int(opcion)
            break
        else:
            print("Error: ingrese una opción válida (1, 2 o 3)")
    
    if opcion == 1:
        print("\nIntentando forzar cerradura...")
        
        if energia < 20:
            print("No tienes suficiente energía para forzar")
        elif tiempo < 2:
            print("No tienes suficiente tiempo para forzar")
        else:
            energia -= 20
            tiempo -= 2
            forzar_seguidas += 1
            
            if energia < 40 and not alarma:
                print("RIESGO DE ALARMA: Energía muy baja")
                while True:
                    numero_riesgo = input("Ingrese número de seguridad 1-3: ")
                    if numero_riesgo.isdigit() and numero_riesgo in ["1", "2", "3"]:
                        numero_riesgo = int(numero_riesgo)
                        if numero_riesgo == 3:
                            alarma = True
                            print("ALARMA ACTIVADA: Medida de seguridad")
                        break
                    else:
                        print("Error: ingrese 1, 2 o 3")
            
            if forzar_seguidas >= 3:
                print("La cerradura se trabó por forzar tantas veces seguidas")
                print("ALARMA ACTIVADA automáticamente")
                alarma = True
            else:
                cerraduras_abiertas += 1
                print(f"Cerradura forzada. Total abiertas: {cerraduras_abiertas}/3")
    
    elif opcion == 2:
        print("\nHackeando panel de control...")
        
        if energia < 10:
            print("No tienes suficiente energía para hackear")
        elif tiempo < 3:
            print("No tienes suficiente tiempo para hackear")
        else:
            forzar_seguidas = 0
            
            energia -= 10
            tiempo -= 3
            
            print("Progreso del hackeo:")
            for paso in range(1, 5):
                print(f"Paso {paso}/4 completado...")
                if len(codigo_parcial) == 0:
                    codigo_parcial = "A"
                elif len(codigo_parcial) == 1:
                    codigo_parcial = "AB"
                elif len(codigo_parcial) == 2:
                    codigo_parcial = "ABC"
                elif len(codigo_parcial) == 3:
                    codigo_parcial = "ABCD"
                elif len(codigo_parcial) == 4:
                    codigo_parcial = "ABCDE"
                elif len(codigo_parcial) == 5:
                    codigo_parcial = "ABCDEF"
                elif len(codigo_parcial) == 6:
                    codigo_parcial = "ABCDEFG"
                elif len(codigo_parcial) == 7:
                    codigo_parcial = "ABCDEFGH"
            
            if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
                cerraduras_abiertas += 1
                codigo_parcial = ""
                print(f"Panel hackeado. Cerradura abierta. Total: {cerraduras_abiertas}/3")
            else:
                print("Panel hackeado parcialmente. Código acumulado:", codigo_parcial)
    
    elif opcion == 3:
        print("\nDescansando para recuperar energía...")
        
        forzar_seguidas = 0
        
        tiempo -= 1
        
        energia += 15
        if energia > 100:
            energia = 100
        
        if alarma:
            energia -= 10
            print("La alarma consume energía extra durante el descanso")
        
        print(f"Descanso completado. Energía actual: {energia}")

print(f"\n--- RESULTADO FINAL ---")
print(f"Agente: {nombre_agente}")
print(f"Energía final: {energia}")
print(f"Tiempo final: {tiempo}")
print(f"Cerraduras abiertas: {cerraduras_abiertas}/3")

if cerraduras_abiertas >= 3:
    print("¡MISIÓN CUMPLIDA! La bóveda ha sido abierta exitosamente")
elif energia <= 0:
    print("DERROTA: Te quedaste sin energía")
elif tiempo <= 0:
    print("DERROTA: Se acabó el tiempo")
elif alarma and tiempo <= 3:
    print("DERROTA: Sistema bloqueado por alarma")
else:
    print("Fin de la misión")

print("Fin del juego.")