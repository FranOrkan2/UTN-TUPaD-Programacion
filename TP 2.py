
#1
edad = int(input("Ingrese su edad: "))
if(edad >= 18):
    print("Es Mayor de edad")

#2
nota= int(input("Ingrese su nota: "))
if(nota >= 6):
    print("Aprobado")
else: print("Desaprobado")

#3
numero= int(input("Ingrese un numero par: "))
if(numero%2==0):
    print("Ha ingresado un número par")
else: print("Por favor, ingrese un número par")

#4
edad2 = int(input("Ingrese su edad: "))

if(edad < 12): print("Niño/a")
elif(edad >=12 and edad<18): print("Adolescente")
elif(edad >=18 and edad <30): print("Adulto/a joven")
else: print("Adulto/a")

#5

contraseña = input("Ingrese una contraseña de entre 8 y 14 caracteres: ")
if(len(contraseña) <8 or len(contraseña) > 14):
    print("Por favor, ingrese una contraseña de entre 8 y 14 caracteres")
else: print("Ha ingresado una contraseña correcta")

#6
consumo = int(input("Ingrese su consumo de energia electrica en kWh: "))
if(consumo < 150): print("Consumo bajo")
elif(consumo > 300): 
    print("Consumo alto")
    if(consumo > 500): print("Considere medidas de ahorro energético")
else: print("Consumo medio")

#7
palabra = input("Ingrese una palabra: ")
vocales= "aeiou"
if(palabra[-1] in vocales): print(palabra + "!")
else: print(palabra)

#8

nombre=input("Ingrese su nombre: ")
num3 = int(input("Ingrese 1, 2 o 3: "))

if(num3 >= 1 or num3 <= 3): 
    if(num3 == 1): print(nombre.upper())
    elif(num3 == 2): print(nombre.lower())
    else: print(nombre.title())
else: print("Numero no valido")

    
#9

terremoto= int(input("Ingrese la maginitud del terremoto: "))

if(terremoto <3):print("Muy leve (imperceptible).")
elif(terremoto == 3): print( "Leve (ligeramente perceptible)")
elif(terremoto == 4): print("Moderado (sentido por personas, pero generalmente no causa daños")
elif(terremoto == 5): print("Fuerte (puede causar daños en estructuras débiles)")
elif(terremoto == 6): print("Muy Fuerte (puede causar daños significativos)")
else: print("Extremo (puede causar graves daños a gran escala)")

#10
emisferio = input ("Ingrese norte o sur para elegir el esmisferio: ")
mes= int(input("Ingrese mes: "))
dia= int(input("Ingrese dia: "))

if emisferio == "norte":
    if dia <= 20 and dia >0:
        if mes <=3 and mes > 0: print("Invierno")
        elif mes <=6 and mes >3: print("Primavera")
        elif mes <=9 and mes >6: print("Verano")
        elif mes <=12 and mes >9: print("Otoño")
        else: print("Mes Invalido")
    elif dia >=21 and dia <=31:
        if mes >=3 and mes <6: print("Primavera")
        elif mes >=6 and mes <9: print("Verano")
        elif mes >=9 and mes <12: print("Otoño")
        elif mes ==12 or mes <3: print("Invierno")
        else: print("Mes Invalido")
    else: print("Dia Invalido")
elif emisferio== "sur":
    if dia <=20 and dia >0:
        if mes <=3 and mes > 0: print("Verano")
        elif mes <=6 and mes >3: print("Otoño")
        elif mes <=9 and mes >6: print("Invierno")
        elif mes <=12 and mes >9: print("Primavera")
        else: print("Mes Invalido")
    elif dia >=21 and dia <=31:
        if mes >=3 and mes <6: print("Otoño")
        elif mes >=6 and mes <9: print("Invierno")
        elif mes >=9 and mes <12: print("Primavera")
        elif (mes ==12 or mes <3) and mes >0: print("Verano")
        else: print("Mes Invalido")
    else: print("Dia Invalido")
else: print("Emisferio Invalido")
    
        
        