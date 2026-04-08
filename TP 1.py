import math
#1
print("Hola Mundo!")

#2
nombre= input("Ingrese su nombre: ")
print(f"Hola {nombre}!")

#3
apellido= input("Ingrese su apellido: ")
edad= int(input("Edad: "))
pais= input("Ingrese su pais de resisdencia: ")
print(f"Soy {nombre} {apellido}, tengo {edad} años y vivo en {pais}")

#4
radio= float(input("Ingres el de un circulo: "))
area= radio**2 * math.pi
perimetro = 2*math.pi*radio
print(f"El area del circulo es: {area} y el perimetro {perimetro}")

#5
segundos= float(input("Ingrese cantidad de segundos: "))
horas= segundos/3600
print(f"{segundos} segundos enquivale a {horas} horas")

#6
numero=int(input("Ingrese un numero: "))

print(f"{numero} x 1 = {1 * numero}")
print(f"{numero} x 2 = {2 * numero}")
print(f"{numero} x 3 = {3 * numero}")
print(f"{numero} x 4 = {4 * numero}")
print(f"{numero} x 5 = {5 * numero}")
print(f"{numero} x 6 = {6 * numero}")
print(f"{numero} x 7 = {7 * numero}")
print(f"{numero} x 8 = {8 * numero}")
print(f"{numero} x 9 = {9 * numero}")
print(f"{numero} x 10 = {10 * numero}")


#7
num1 = int(input("Ingrese un numero distinto de 0: "))
num2 = int(input("Ingrese otro numero distinto de 0: "))

print(f"Suma: {num1 + num2}")
print(f"Resta {num1 - num2}")
print(f"Multiplicacion {num1 * num2}")
print(f"Division: {num1/num2}")


#8
peso= float(input("Ingrese su peso en Kg: "))
altura= float(input("Ingrese su altura en metros: "))
print(f"su índice de masa corporal es: {peso/(altura)**2}")

9#
grados = float(input("Ingrese Gadrados en Celsius: "))
fahrenheit= (grados*9/5)+32
print(f"Su equivalente en fahrenheit es: {fahrenheit}")

10#
num4 =int(input("Ingrese un numero: "))
num5 =int(input("Ingrese otro numero: "))
num6 =int(input("Ingrese un ultimo numero: "))


promedio = (num4 + num5 + num6)/3
print(f"El promedio entre los 3 numero ingresados es: {promedio}")