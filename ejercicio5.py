while True:
    nombre_gladiador = input("Ingrese nombre del Gladiador: ")
    if nombre_gladiador.isalpha():
        break
    else:
        print("Error: Solo se permiten letras")

vida_gladiador = 100
vida_enemigo = 100
pociones = 3
danio_base_gladiador = 15
danio_base_enemigo = 12

print("\n--- BIENVENIDO A LA ARENA ---")
print("=== INICIO DEL COMBATE ===")

while vida_gladiador > 0 and vida_enemigo > 0:
    print(f"\n{nombre_gladiador} (HP: {vida_gladiador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
    
    print("\nElige acción:")
    print("1. Ataque Pesado")
    print("2. Ráfaga Veloz")
    print("3. Curar")
    
    while True:
        opcion = input("Opción: ")
        if opcion.isdigit() and opcion in ["1", "2", "3"]:
            opcion = int(opcion)
            break
        else:
            print("Error: Ingrese un número válido.")
    
    if opcion == 1:
        danio_final = danio_base_gladiador
        if vida_enemigo < 20:
            danio_final = danio_base_gladiador * 1.5
            print(f"GOLPE CRÍTICO!")
        
        vida_enemigo -= danio_final
        if vida_enemigo < 0:
            vida_enemigo = 0
        
        print(f"¡Atacaste al enemigo por {danio_final} puntos de daño!")
    
    elif opcion == 2:
        print(">> ¡Inicias una ráfaga de golpes!")
        
        for i in range(3):
            vida_enemigo -= 5
            if vida_enemigo < 0:
                vida_enemigo = 0
            print(" > Golpe conectado por 5 de daño")
    
    elif opcion == 3:
        if pociones > 0:
            vida_gladiador += 30
            if vida_gladiador > 100:
                vida_gladiador = 100
            pociones -= 1
            print("¡Te has curado 30 puntos de vida!")
        else:
            print("¡No quedan pociones!")
    
    print(f"¡El enemigo te atacó por {danio_base_enemigo} puntos de daño!")
    vida_gladiador -= danio_base_enemigo
    if vida_gladiador < 0:
        vida_gladiador = 0

print("\n=== FIN DEL COMBATE ===")
if vida_gladiador > 0:
    print(f"¡VICTORIA! {nombre_gladiador} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")

print(f"Estado final:")
print(f"{nombre_gladiador}: {vida_gladiador} HP")
print(f"Enemigo: {vida_enemigo} HP")
print("Fin del juego.")