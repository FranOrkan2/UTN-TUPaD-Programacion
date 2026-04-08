#Ejercicio 1— “Caja del Kiosco”
datoInvalido="Dato Invalido"
nombre_cliente= input("Ingrese el nombre del cliente: ")
while nombre_cliente.isalpha() != True:
    print(datoInvalido)
    nombre_cliente = input("Ingrese un nombre valido: ")

cantidad_de_productos= input("Ingrese la cantidad de productos a comprar: ")
while cantidad_de_productos.isdigit() != True or cantidad_de_productos == "0":
    print(datoInvalido)
    cantidad_de_productos= input("Ingrese una cantidad valida: ")

cantidad_de_productos = int(cantidad_de_productos)
total_sin_descuentos=0
ahorro=0
total=0

for i in range(cantidad_de_productos):
    precio= input("Precio: ")
    while precio.isdigit() != True:
        print(datoInvalido)
        precio= input("Ingrese un precio valido: ")
    
    precio = int(precio)
    total_sin_descuentos += precio
    
    
    descuento=input("Tiene descuento S/N: ").lower()
    while descuento != "s" and descuento != "n":
        print(datoInvalido)
        descuento=input("Tiene descuento S/N").lower()
    
    if descuento == "s":
        valor_descuento = precio *0.10
        precio -= valor_descuento
        print(f"descuento del 10% aplicado: {precio}")
        ahorro += valor_descuento
    
    
    total += precio
    
    

print("\n" + "="*30)
print(f"Total sin descuentos: {total_sin_descuentos} \nTotal con descuentos: {total} \nAhorro: {ahorro} \nPromedio por producto: {(total / cantidad_de_productos):.2f}")

#-------------------------------------------------------------------------------------------------------------------------------------------------------------------------

#Ejercicio 2  — “Acceso al Campus y Menú Seguro”
usuario_correcto= "alumno"
clave_correcta= "python123"
salir=False
intentos=0

usurio= input("Ingrese su usuario: ")
clave= input("Ingrese su contraseña: ")
while (usurio != usuario_correcto or clave != clave_correcta) and intentos <3:
    print(f"Error: credenciales inválidas.")
    print(f"Intentos {intentos+1}/3")
    usurio= input("Ingrese su usuario: ")
    clave= input("Ingrese su contraseña: ")   
    intentos+=1
if intentos==3: 
    print("Usuario Bloqueado")
    salir=True

while salir == False:
    print("-" *52)
    print("1) Estado   2) Cambiar Clave   3) Mensaje   4) Salir")
    print("-"*52)
    opcion = input("Opcion: ")
    while opcion.isdigit() != True or int(opcion) ==0 or int(opcion) > 4:
        if opcion.isdigit() != True:
            print(f"Error: Ingrese un numero valido.")
        else:
            print(f"Error: Numero fuera de rango.")   
            
        opcion = input("Opcion: ")

    if opcion=="1": print("Inscripto")
    elif opcion =="2":
        clave_nueva= input("Ingrese una nueva clave: ")
        confirmacion= input("Confirme su nueva clave: ")
        
        while clave_nueva != confirmacion or len(clave_nueva) < 6:
            
            if len(clave_nueva) < 6:
                print("Error: mínimo 6 caracteres")
            else:
                print("Error: las claves deben ser las mimas")

            clave_nueva= input("Ingrese una nueva clave: ")
            confirmacion= input("Confirme su nueva clave: ")
        print("Clave modificada")
    elif opcion=="3": print("="*60 +"\nLa única forma de hacer un gran trabajo es amar lo que haces.\n" + "=" *60)
    else: salir =True
#------------------------------------------------------------------------------------------------------------------------------------------
# Ejercicio 3 (Alta) — “Agenda de Turnos con Nombres (sin listas)

salir= False
lunes1=""
lunes2=""
lunes3=""
lunes4=""
martes1=""
martes2=""
martes3=""
datoInvalido="Dato Invalido"

nombre=input("Ingrese su Nombre: ")
while nombre.isalpha() != True:
    print(datoInvalido)
    nombre=input("Ingrese su Nombre: ")

while salir==False:
    print("-" *60)
    print("1) Reservar Turno   2) Cancelar Turno   3) Ver Agenda del Dia   4) Ver Resumen General   5)Cerrar sistema")
    print("-"*60)
    
    opcion = input("Opcion: ")
    while opcion.isdigit() != True or int(opcion) ==0 or int(opcion) > 5:
        if opcion.isdigit() != True:
            print(f"Error: Ingrese un numero valido.")
        else:
            print(f"Error: Numero fuera de rango.")   
            
        opcion = input("Opcion: ")
    
    #Reservar Turno
    if(opcion=="1"):
        print("1: Lunes   2: Martes")
        dia=input("Ingrese 1 o 2 para elegir el dia: ")
        while dia.isdigit() != True or int(dia) == 0 or int(dia) > 2:
            if dia.isdigit() != True:
                print(f"Error: Ingrese un numero valido.")
            else:
                print(f"Error: Numero fuera de rango.") 

            dia=input("Ingrese 1 o 2 para elegir el dia: ")  
        
        nombre_paciente= input("Ingrese el nombre del paciente: ")
        while nombre_paciente.isalpha() != True:
            print(datoInvalido)
            nombre=input("Ingrese el nombre del paciente: ")
        
        nombre_paciente = nombre_paciente.upper()
        
        if(dia == "1"):
            if lunes1 == "":  
                if lunes2 != nombre_paciente and lunes3 != nombre_paciente and lunes4 != nombre_paciente:
                    lunes1= nombre_paciente
                else: print("Ya tiene un turno para el dia Lunes")
            elif lunes2=="":
                if lunes1 != nombre_paciente and lunes3 != nombre_paciente and lunes4 != nombre_paciente:
                    lunes2= nombre_paciente
                else: print("Ya tiene un turno para el dia Lunes")
            elif lunes3=="":
                if lunes1 != nombre_paciente and lunes2 != nombre_paciente and lunes4 != nombre_paciente:
                    lunes3= nombre_paciente
                else: print("Ya tiene un turno para el dia Lunes")
            elif lunes4=="":
                if lunes1 != nombre_paciente and lunes2 != nombre_paciente and lunes3 != nombre_paciente:
                    lunes4= nombre_paciente
                else: print("Ya tiene un turno para el dia Lunes")
            else: print("No hay mas turno disponibles para el Lunes")
        elif dia == "2":
            if martes1 == "":  
                if martes2 != nombre_paciente and martes3 != nombre_paciente:
                    martes1= nombre_paciente
                else: print("Ya tiene un turno para el dia Martes")
            elif martes2=="":
                    if martes1 != nombre_paciente and martes3 != nombre_paciente:
                        martes2= nombre_paciente
                    else: print("Ya tiene un turno para el dia Martes")
            elif martes3=="":
                if martes1 != nombre_paciente and martes2 != nombre_paciente :
                    martes3= nombre_paciente
                else: print("Ya tiene un turno para el dia Martes")
            else: print("Ya no hay turnos disponibles para el Martes")
    
    #Cancelar Turno
    elif opcion=="2":

        print("1: Lunes   2: Martes")
        dia=input("Ingrese 1 o 2 para elegir el dia: ")
        while dia.isdigit() != True or int(dia) == 0 or int(dia) > 2:
            if dia.isdigit() != True:
                print(f"Error: Ingrese un numero valido.")
            else:
                print(f"Error: Numero fuera de rango.") 

            dia=input("Ingrese 1 o 2 para elegir el dia: ")  
        
        nombre_paciente= input("Ingrese el nombre del paciente: ")
        while nombre_paciente.isalpha() != True:
            print(datoInvalido)
            nombre=input("Ingrese el nombre del paciente: ")
            
        nombre_paciente = nombre_paciente.upper()
        if dia=="1":
            if lunes1== nombre_paciente:
                print("Turno Cancelado")
                lunes1=""
            elif lunes2== nombre_paciente:
                print("Turno Cancelado")
                lunes2=""
            elif lunes3== nombre_paciente:
                print("Turno Cancelado")
                lunes3=""
            elif lunes4== nombre_paciente:
                print("Turno Cancelado")
                lunes4=""
            else: print("No tiene ningun turno el dia Lunes")
        if dia=="2":
            if martes1== nombre_paciente:
                print("Turno Cancelado")
                martes1=""
            elif martes2== nombre_paciente:
                print("Turno Cancelado")
                martes2=""
            elif martes3== nombre_paciente:
                print("Turno Cancelado")
                martes3=""
            else: print("No tiene ningun turno el dia Martes")
    #Agenda del dia
    elif opcion=="3":
        print("Lunes")
        if lunes1 != "": print(f"Turno 1: {lunes1}")
        else: print("Turno 1: Libre")
        if lunes2 !="": print(f"Turno 2 {lunes2}")
        else: print("Turno 2: Libre")
        if lunes3 !="": print(f"Turno 3: {lunes3}")
        else: print("Turno 3: Libre")
        if lunes4 !="": print(f"Turno 4 {lunes4}")
        else: print("Turno 4: Libre")
        print("Martes")
        if martes1 != "": print(f"Turno 1: {martes1}")
        else: print("Turno 1: Libre")
        if martes2 !="": print(f"Turno 2 {martes2}")
        else: print("Turno 2: Libre")
        if martes3 !="": print(f"Turno 3: {martes3}")
        else: print("Turno 3: Libre")
    
    #Resumen General
    elif opcion=="4":
        disponiblesL=0
        ocupadosL=0
        disponiblesM=0
        ocupadosM=0
        print("Lunes")
        if lunes1=="": disponiblesL +=1
        else: ocupadosL +=1
        if lunes2=="": disponiblesL +=1
        else: ocupadosL +=1
        if lunes3=="": disponiblesL +=1
        else: ocupadosL +=1
        if lunes4=="": disponiblesL +=1
        else: ocupadosL +=1
        print(f"Turnos Ocupados {ocupadosL} y disponibles {disponiblesL}")
        print("Martes")
        if martes1=="": disponiblesM +=1
        else: ocupadosM +=1
        if martes2=="": disponiblesM +=1
        else: ocupadosM +=1
        if martes3=="": disponiblesM +=1
        else: ocupadosM +=1
        print(f"Turnos Ocupados {ocupadosM} y disponibles {disponiblesM}")
        if disponiblesL < disponiblesM : print("El dia Martes tiene mas Turnos disponibles")
        elif disponiblesL > disponiblesM: print("El dia Lunes tiene mas turnos disponibles")
        else: print("Ambos dias tienen las misma cantidad turnos diponibles")
    else:
        print("Cerrar Sistema")
        salir=True


#----------------------------------------------------------------------------------------------------------
#Ejercicio 4  — “Escape Room: La Bóveda”

energia= 100
tiempo= 12
cerraduras_abiertas= 0 
alarma= False
codigo_parcial=""
ceraduras_forzadas=1
victoria=False
derrota=False
datoInvalido="Dato Invalido"
nombre = input("Ingrese su nombre: ")
while nombre.isalpha() != True:
    print(datoInvalido) 
    nombre = input("Ingrese un nombre valido: ")
                
    
while victoria == False and derrota == False:
    print("-" *52)
    print("1) Forzar Cerradura   2) Hackear Panel   3) Descansar")
    print("-"*52)
    print(f"Energia: {energia}     Tiempo: {tiempo}     Cerraduras Abiertas: {cerraduras_abiertas}")
    print("-"*52)
    if alarma==True: print("**ALARMA ACTIVADA**")
    opcion = input("Opcion: ")
    while opcion.isdigit() != True or int(opcion) ==0 or int(opcion) > 3:
        if opcion.isdigit() != True:
            print(f"Error: Ingrese un numero valido.")
        else:
            print(f"Error: Numero fuera de rango.")   
            
        opcion = input("Opcion: ")
    
    #Forzar cerradura
    if opcion=="1":
        print("Costo: -20 Energia, -2 Tiempo")
        if energia < 40 : print("Alerta: Energia baja riego de alarma")
        energia -= 20
        tiempo -= 2
        num= input("Ingres un numero del 1 al 3: ")
        while num.isdigit() != True or int(num) ==0 or int(num) > 3:
            if num.isdigit() != True:
                print(f"Error: Ingrese un numero valido.")
            else:
                print(f"Error: Numero fuera de rango.")      
            num = input("Ingres un numero del 1 al 3: ")
        
        if num=="3": 
            alarma=True
            print("Se trabo la cerradura y se activo la alarma")
        elif alarma==False and ceraduras_forzadas < 3:
            cerraduras_abiertas +=1
            ceraduras_forzadas+=1
            print("Abriste una cerradura")
        elif ceraduras_forzadas ==3:
            alarma=True
            print("**ALARMA ACTIVADA**")
            print("Se trabo la cerradura y se activo la alarma")
    
    #Hackear panel
    elif opcion=="2":
        print("Costo: -10 Energia, -3 Tiempo")
        energia -= 10
        tiempo -= 3
        ceraduras_forzadas=1
        if len(codigo_parcial) < 8: 
            print(f"Hackeando Panel... \nContraseña: {codigo_parcial}")
            for i in range(4):
                codigo_parcial += "x"
                if len(codigo_parcial) >=8 and cerraduras_abiertas <3:
                    cerraduras_abiertas+=1
                    print("\nAbriste una cerradura")
        elif cerraduras_abiertas ==3:
            print("Ya no quedan cerraduras por abrir")
    #Descansar
    elif opcion=="3":
        tiempo -=1
        ceraduras_forzadas=1
        if alarma==True:
            print("Costo: -10 Energia, -1 Tiempo")
            energia -=10
        elif energia < 100 and alarma==False:
            energia +=15
        else: print("Energia al 100%")
        
    
    #Condicion de derrota o victoria
    if alarma==True and tiempo <=3 and cerraduras_abiertas!=3:
        print("\nSe Bloqueo la boveda \nPERDISTE")
        derrota=True
    elif cerraduras_abiertas ==3:
        print("\nAbriste la boveda \nFELICIDADES GANASTE")
        victoria=True
    elif tiempo<=0:
        print("\nTe quedaste sin tiempo \nPERDISTE")
        derrota=True
    elif energia<=0:
        print("\nTe quedaste sin energia \nPERDISTE")
        derrota=True


#---------------------------------------------------------------------------------------------------------
#Ejercicio 5  — “Escape Room:"La Arena del Gladiador"

print("--------  Bienvenido a la Arena  --------")
player = input("Ingrese el nombre de su Gladiador: ")
while player.isalpha() != True:
    print("Error: Solo se permiten letras") 
    player = input("Ingrese el nombre de su Gladiador: ")

vida=100
vida_enemigo=100
pociones_de_vida=3
daño_base=15
critico =1.5
daño_base_enemigo=12
turnoG=True
print("====  Inicio del Combate ====")
while vida > 0 and vida_enemigo > 0:
    while turnoG:
        print(f"{player} (HP: {vida})  VS  Enemigo (HP: {vida_enemigo})  | Pociones: {pociones_de_vida}")
        print("-" *52)
        print("1) Ataque Pesado     2) Ataque Veloz     3) Curar")
        print("-"*52)
        
        opcion = input("Opcion: ")
        while opcion.isdigit() != True or int(opcion) ==0 or int(opcion) > 3:
            if opcion.isdigit() != True:
                print(f"Error: Ingrese un numero valido.")
            else:
                print(f"Error: Numero fuera de rango.")   
            
            opcion = input("Opcion: ")
        if opcion=="1":
            print("Ataque Pesado")
            if vida_enemigo < 20:
                vida_enemigo -= daño_base * critico
                print(f"¡Atacaste al enemigo por {daño_base*critico} puntos de daño!")
            else:
                vida_enemigo -=daño_base
                print(f"¡Atacaste al enemigo por {daño_base} puntos de daño!")
            turnoG= False
        elif opcion=="2":
            print("<< Rafaga Veloz >>")
            for i in range(3):
                vida_enemigo -=5
                print(">Golpe conectado por 5 de daño")
            turnoG=False
        elif opcion=="3":
            if pociones_de_vida > 0:
                vida +=30
                pociones_de_vida -=1
            else: print("¡No quedan pociones!")
            turnoG=False
    
    if vida_enemigo > 0:
        print("Turno del Enemigo")
        print("> ¡El enemigo contraataca por 12 puntos! ")
        vida-=daño_base_enemigo
        turnoG=True
        print("=== NUEVO TURNO ===")
    
if vida > 0: print(f"¡VICTORIA! {player} ha ganado la batalla.")
elif vida <=0: print(f"DERROTA. Has caído en combate.")


             

