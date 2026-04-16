#Ejercicio1: "Caja del Kiosko".

cliente = input("Escribe el nombre del cliente: ")
while cliente == "" or not cliente.isalpha():
    cliente = input("El nombre ingresado no es válido (no debe contener espacios, números ni símbolos). Ingrese el nombre nuevamente: ")

cantidad_de_productos = input("Inserte la cantidad de productos a comprar: ")
while not cantidad_de_productos.isdigit() or int(cantidad_de_productos) <= 0:
    cantidad_de_productos = input("El número ingresado no es válido, ingrese un número nuevamente: ")
cantidad_de_productos = int(cantidad_de_productos)

total_sin_descuento = 0
total_con_descuento = 0

for producto in range(1, cantidad_de_productos + 1):
    precio = input(f"Ingrese el precio del producto número {producto}: ")
    while not precio.isdigit() or int(precio) <= 0:
        precio = input("El precio ingresado no es válido. Ingrese nuevamente el precio: ")
    precio = int(precio)

    descuento = input("Este producto tiene descuento? Escriba S(si) / N(no): ").lower()
    while descuento != "s" and descuento != "n":
        descuento = input("Error. Ingrese la letra S si el producto tiene descuento y N si no tiene descuento: ").lower()

    if descuento == "s":
        precio_final = precio - (precio * 0.10)
    else:
        precio_final = precio

    total_sin_descuento = total_sin_descuento + precio
    total_con_descuento = total_con_descuento + precio_final

ahorro = total_sin_descuento - total_con_descuento
promedio_por_producto = total_con_descuento / cantidad_de_productos

print(f"Cliente: {cliente}")
print(f"Cantidad de productos: {cantidad_de_productos}")
print(f"Total sin descuentos: ${total_sin_descuento:.2f}")
print(f"Total con descuentos: ${total_con_descuento:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio_por_producto:.2f}")

#Ejercicio2: "Acceso al campus y menú seguro".

usuario_correcto = "alumno"
clave_correcta = "python123"

acceso = False

for i in range(1, 4):
    usuario = input(f"Intento {i}/3 - Usuario: ")
    clave = input("Clave: ")

    if usuario == usuario_correcto and clave == clave_correcta:
        acceso = True
        print("Acceso concedido.")
        break
    else:
        print("Error: credenciales inválidas.")

if acceso == False:
    print("Cuenta bloqueada.")

if acceso == True:
    opcion = ""

    while opcion != "4":
        opcion = input("1) Estado 2) Cambiar clave 3) Mensaje 4) Salir\nOpción: ")

        if not opcion.isdigit():
            print("Error: ingrese un número válido.")
        elif int(opcion) < 1 or int(opcion) > 4:
            print("Error: opción fuera de rango.")
        else:
            if opcion == "1":
                print("Inscripto")

            elif opcion == "2":
                nueva_clave = input("Nueva clave: ")

                if len(nueva_clave) < 6:
                    print("Error: mínimo 6 caracteres.")
                else:
                    confirmar_clave = input("Confirmar clave: ")

                    if nueva_clave == confirmar_clave:
                        clave_correcta = nueva_clave
                        print("Clave cambiada correctamente.")
                    else:
                        print("Error: las claves no coinciden.")

            elif opcion == "3":
                print("Seguí practicando, vas muy bien.")

            elif opcion == "4":
                print("Saliendo del sistema.")


#Ejercicio3:(Alta) — “Agenda de Turnos con Nombres (sin listas)”

operador = input("Ingrese el nombre del operador: ")
while operador == "" or not operador.isalpha():
    operador = input("Error. Ingrese un nombre válido: ")

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""

martes1 = ""
martes2 = ""
martes3 = ""

opcion = ""

while opcion != "5":
    print("\n- Menú de turnos -")
    print("1. Reservar turno")
    print("2. Cancelar turno")
    print("3. Ver agenda del día")
    print("4. Ver resumen general")
    print("5. Cerrar sistema")

    opcion = input("Seleccione una opción: ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 5:
        opcion = input("Error. Ingrese una opción válida del 1 al 5: ")

    if opcion == "1":
        dia = input("Seleccione el día (1 = Lunes, 2 = Martes): ")
        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            dia = input("Error. Ingrese 1 para Lunes o 2 para Martes: ")

        paciente = input("Ingrese el nombre del paciente: ")
        while paciente == "" or not paciente.isalpha():
            paciente = input("Error. Ingrese un nombre válido: ")

        if dia == "1":
            if paciente == lunes1 or paciente == lunes2 or paciente == lunes3 or paciente == lunes4:
                print("Ese paciente ya tiene un turno reservado para el lunes.")
            else:
                if lunes1 == "":
                    lunes1 = paciente
                    print("Turno reservado para el lunes en el turno 1.")
                elif lunes2 == "":
                    lunes2 = paciente
                    print("Turno reservado para el lunes en el turno 2.")
                elif lunes3 == "":
                    lunes3 = paciente
                    print("Turno reservado para el lunes en el turno 3.")
                elif lunes4 == "":
                    lunes4 = paciente
                    print("Turno reservado para el lunes en el turno 4.")
                else:
                    print("No hay más turnos disponibles para el lunes.")

        else:
            if paciente == martes1 or paciente == martes2 or paciente == martes3:
                print("Ese paciente ya tiene un turno reservado para el martes.")
            else:
                if martes1 == "":
                    martes1 = paciente
                    print("Turno reservado para el martes en el turno 1.")
                elif martes2 == "":
                    martes2 = paciente
                    print("Turno reservado para el martes en el turno 2.")
                elif martes3 == "":
                    martes3 = paciente
                    print("Turno reservado para el martes en el turno 3.")
                else:
                    print("No hay más turnos disponibles para el martes.")

    elif opcion == "2":
        dia = input("Seleccione el día (1 = Lunes, 2 = Martes): ")
        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            dia = input("Error. Ingrese 1 para Lunes o 2 para Martes: ")

        paciente = input("Ingrese el nombre del paciente que desea cancelar: ")
        while paciente == "" or not paciente.isalpha():
            paciente = input("Error. Ingrese un nombre válido: ")

        if dia == "1":
            if paciente == lunes1:
                lunes1 = ""
                print("Se canceló el turno 1 del lunes.")
            elif paciente == lunes2:
                lunes2 = ""
                print("Se canceló el turno 2 del lunes.")
            elif paciente == lunes3:
                lunes3 = ""
                print("Se canceló el turno 3 del lunes.")
            elif paciente == lunes4:
                lunes4 = ""
                print("Se canceló el turno 4 del lunes.")
            else:
                print("Ese paciente no tiene turnos reservados para el lunes.")

        else:
            if paciente == martes1:
                martes1 = ""
                print("Se canceló el turno 1 del martes.")
            elif paciente == martes2:
                martes2 = ""
                print("Se canceló el turno 2 del martes.")
            elif paciente == martes3:
                martes3 = ""
                print("Se canceló el turno 3 del martes.")
            else:
                print("Ese paciente no tiene turnos reservados para el martes.")

    elif opcion == "3":
        dia = input("Seleccione el día (1 = Lunes, 2 = Martes): ")
        while not dia.isdigit() or int(dia) < 1 or int(dia) > 2:
            dia = input("Error. Ingrese 1 para Lunes o 2 para Martes: ")

        if dia == "1":
            print("\nAgenda del lunes")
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

        else:
            print("\nAgenda del martes")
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

    elif opcion == "4":
        ocupados_lunes = 0
        ocupados_martes = 0

        if lunes1 != "":
            ocupados_lunes = ocupados_lunes + 1
        if lunes2 != "":
            ocupados_lunes = ocupados_lunes + 1
        if lunes3 != "":
            ocupados_lunes = ocupados_lunes + 1
        if lunes4 != "":
            ocupados_lunes = ocupados_lunes + 1

        if martes1 != "":
            ocupados_martes = ocupados_martes + 1
        if martes2 != "":
            ocupados_martes = ocupados_martes + 1
        if martes3 != "":
            ocupados_martes = ocupados_martes + 1

        disponibles_lunes = 4 - ocupados_lunes
        disponibles_martes = 3 - ocupados_martes

        print("\n- Resumen general -")
        print(f"Lunes: ocupados {ocupados_lunes} - disponibles {disponibles_lunes}")
        print(f"Martes: ocupados {ocupados_martes} - disponibles {disponibles_martes}")

        if ocupados_lunes > ocupados_martes:
            print("El día con más turnos es Lunes.")
        elif ocupados_martes > ocupados_lunes:
            print("El día con más turnos es Martes.")
        else:
            print("Hay empate en la cantidad de turnos.")

    elif opcion == "5":
        print("Sistema cerrado.")


#Ejercicio4: “Escape Room: La Bóveda”

agente = input("Ingrese el nombre del agente: ")
while agente == "" or not agente.isalpha():
    agente = input("Error. Ingrese un nombre válido: ")

energia = 100
tiempo = 12
cerraduras_abiertas = 0
alarma = False
codigo_parcial = ""
forzar_seguidas = 0
bloqueo = False

while energia > 0 and tiempo > 0 and cerraduras_abiertas < 3 and bloqueo == False:
    print("\n- Estado actual -")
    print(f"Agente: {agente}")
    print(f"Energía: {energia}")
    print(f"Tiempo: {tiempo}")
    print(f"Cerraduras abiertas: {cerraduras_abiertas}")
    print(f"Alarma: {alarma}")
    print(f"Código parcial: {codigo_parcial}")

    print("\n1. Forzar cerradura")
    print("2. Hackear panel")
    print("3. Descansar")

    opcion = input("Elija una opción: ")
    while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
        opcion = input("Error. Ingrese una opción válida (1, 2 o 3): ")

    if opcion == "1":
        forzar_seguidas = forzar_seguidas + 1
        energia = energia - 20
        tiempo = tiempo - 2

        if forzar_seguidas == 3:
            alarma = True
            print("La cerradura se trabó por forzar 3 veces seguidas.")
            print("Se activó la alarma y no se abrió ninguna cerradura.")
        else:
            if energia < 40:
                numero = input("Riesgo de alarma. Ingrese un número del 1 al 3: ")
                while not numero.isdigit() or int(numero) < 1 or int(numero) > 3:
                    numero = input("Error. Ingrese un número válido del 1 al 3: ")

                if numero == "3":
                    alarma = True
                    print("Se activó la alarma.")

            if alarma == False:
                cerraduras_abiertas = cerraduras_abiertas + 1
                print("Abriste una cerradura.")
            else:
                print("No se abrió la cerradura.")

    elif opcion == "2":
        forzar_seguidas = 0
        energia = energia - 10
        tiempo = tiempo - 3

        print("Hackeando panel...")
        for paso in range(1, 5):
            codigo_parcial = codigo_parcial + "A"
            print(f"Paso {paso}/4 - Código parcial: {codigo_parcial}")

        if len(codigo_parcial) >= 8 and cerraduras_abiertas < 3:
            cerraduras_abiertas = cerraduras_abiertas + 1
            print("Se abrió una cerradura automáticamente.")

    elif opcion == "3":
        forzar_seguidas = 0
        energia = energia + 15
        if energia > 100:
            energia = 100

        tiempo = tiempo - 1

        if alarma == True:
            energia = energia - 10
            print("La alarma estaba activada. Perdés 10 de energía extra.")

        print("Descansaste.")

    if alarma == True and tiempo <= 3 and cerraduras_abiertas < 3:
        bloqueo = True

if cerraduras_abiertas == 3:
    print("\nVICTORIA")
    print("Abriste las 3 cerraduras y ganaste.")

elif bloqueo == True:
    print("\nDERROTA")
    print("El sistema se bloqueó por la alarma.")

elif energia <= 0 or tiempo <= 0:
    print("\nDERROTA")
    print("Te quedaste sin energía o sin tiempo.")



#Ejercicio5: “Escape Room:"La Arena del Gladiador" 

print("¡¡ BIENVENIDO A LA ARENA !!")

nombre = input("Nombre del Gladiador: ")
while nombre == "" or not nombre.isalpha():
    print("Error: Solo se permiten letras.")
    nombre = input("Nombre del Gladiador: ")

vida_jugador = 100
vida_enemigo = 100
pociones = 3
danio_ataque_pesado = 15
danio_enemigo = 12
turno_gladiador = True

print("°° INICIO DEL COMBATE °°")

while vida_jugador > 0 and vida_enemigo > 0:
    if turno_gladiador == True:
        print(f"{nombre} (HP: {vida_jugador}) vs Enemigo (HP: {vida_enemigo}) | Pociones: {pociones}")
        print("Elige acción:")
        print("1. Ataque Pesado")
        print("2. Ráfaga Veloz")
        print("3. Curar")

        opcion = input("Opción: ")
        while not opcion.isdigit() or int(opcion) < 1 or int(opcion) > 3:
            print("Error: Ingrese un número válido.")
            opcion = input("Opción: ")

        if opcion == "1":
            if vida_enemigo < 20:
                danio_final = danio_ataque_pesado * 1.5
            else:
                danio_final = danio_ataque_pesado

            vida_enemigo = vida_enemigo - danio_final
            print(f"¡Atacaste al enemigo por {danio_final} puntos de daño!")

        elif opcion == "2":
            print(">> ¡Inicias una ráfaga de golpes!")
            for i in range(3):
                vida_enemigo = vida_enemigo - 5
                print("> Golpe conectado por 5 de daño")

        elif opcion == "3":
            if pociones > 0:
                vida_jugador = vida_jugador + 30
                if vida_jugador > 100:
                    vida_jugador = 100
                pociones = pociones - 1
                print("¡Usaste una poción y recuperaste vida!")
            else:
                print("¡No quedan pociones!")

        turno_gladiador = False

    if vida_enemigo > 0 and turno_gladiador == False:
        vida_jugador = vida_jugador - danio_enemigo
        print(f">> ¡El enemigo contraataca por {danio_enemigo} puntos!")

        if vida_jugador > 0 and vida_enemigo > 0:
            print("== NUEVO TURNO ==")

        turno_gladiador = True

if vida_jugador > 0:
    print(f"¡VICTORIA! {nombre} ha ganado la batalla.")
else:
    print("DERROTA. Has caído en combate.")
