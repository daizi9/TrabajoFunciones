#Ejercicio 1:

def imprim_hola():
    print("Hola mundo!")

#llamar a la funcion desde la pagina princ
imprim_hola()

#Ejercicio 2:

def saludo(nombre):
    return f"Hola {nombre}!"

nombre_usuario="Daiana"

saludo= saludo(nombre_usuario)
print(saludo)

#Ejercicio 3:
def info_pers(nombre,apellido,edad,residencia):
    print(f"soy {nombre} {apellido}, tengo{edad}años y vivo en {residencia}")
#pedir datos y llamar funcion
nom=input("Ingresa tu nombre:")
ape=input("Ingresa tu apellido:")
edad=input("Ingresa tu edad")
resi=input("Ingresa tu residencia:")

info_pers=(nom,ape,edad,resi)

#Ejercicio 5:
def segundos_a_hora(segundos):
    horas=segundos/3600
    return horas

segundosingresados= int(input("Ingresa segundos:"))
horas_calculadas=segundos_a_hora(segundosingresados)

#Ejercicio 6:
def tabla_multiplicar(numero):
    print(f"Tabla de multiplicar del {numero}")
    for i in range (1,11):
        resultado=numero * i
        print(f"{numero} x {i} = {resultado}")

num=int(input("Ingresa un numero para ver su tabla de multiplicar"))
tabla_multiplicar(num)

#Ejercicio 7:
def oper_bas(a,b):
    suma=a+b
    resta=a-b
    multiplicacion=a*b
    if b!=0:
        division=a/b
    else:
        division="Indefinida"
    return(suma,resta,multiplicacion,division)
#se usa float para num generico
num1=float(input("Ingresa el primer num:"))
num2=float(input("Ingresa el segundo numero"))

resultados=oper_bas(num1,num2)
s,r,m,d = resultados

print(f"suma: {num1} + {num2} ={s}")
print(f"resta: {num1} - {num2} ={r}")
print(f"multiplicacion: {num1} * {num2} ={m}")
print(f"division: {num1} * {num2} ={d}")

#Ejercicio 8:
def calcular_imc(peso,altura):
    imc=peso/(altura*2)
    return imc
#se usa float para peso y altura

peso=float(input("Ingresa tu peso en kg:"))
altura=float(input("Ingresa tu altura en metros"))

imc_resul=calcular_imc(peso,altura)
print(f"tu imc es: {imc_resul:.2f}")

#Ejercicio 9:
def celciusafar(celcius):
    fahrenher=(celcius*9/5) + 32
    return fahrenher
tem_celcius= float(input("Ingrese su temperatura en celcius:"))
temp_fahrenhet= celciusafar(temp_fahrenhet)
print(f"{tem_celcius:.2f} °c equivale a {temp_fahrenhet}°F")

#Ejercicio 10:
def calcu_prom(a,b,a):
    promedio=(a+b+a)/3
    return promedio
num_a=float(input("Ingresa el primer numero"))
num_b=float(input("Ingresa el segundo numero"))
num_c=float(input("Ingresa el tercer numero"))

promedio_resultado= calcu_prom(num_a,num_b,num_c)

print(f"el promedio de {num_a},{num_b},{num_c} es {promedio_resultado:.2f}")