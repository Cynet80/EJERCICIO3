# Cynthia Dominguez_28090643

#Ejercicio n° 1: Calcular el mayor de los numeros

numero1= int(input("Ingresa tu primer numero entero: "))
numero2= int(input("Ingresa tu segundo numero entero: "))

mostrar_numero="El numero mayor es el primero " if numero1>numero2 else "El numero menor es el primero"
print(mostrar_numero)


#Ejercicio n° 2: Buscar una palabra en una lista

palabras_lista= "la casa es azul"

palabra= input("Buscar la palabra: ")

def buscar_palabra(palabra, *palabras_lista):
    mensaje= "La palabra esta en la lista" if palabra in palabras_lista else "La palabra no esta en la lista"
    print(mensaje)

buscar_palabra(palabra, *palabras_lista) 



#Ejercicio n° 3: Buscar una palabra en una lista

numero= int(input("Ingresa tu numero entero: "))

def par_impar(numero):
    print(f"{numero} es {'par' if numero % 2 == 0 else 'impar'}") 

par_impar(numero)
      
     

#Ejercicio n° 4: Calcular el promedio en una lista

def promedio(*args):
    resultado= sum(args)/ len(args) if args else "No es correcto"
    print(f"El promedio es: {resultado}") 

promedio()


#Ejercicio n° 5: Imprimir mensaje de error

def test_var_args(f_arg,o_arg = 0,*argv):
    print("primer argumento normal:", f_arg)
    print("segundo argumento ",o_arg )
    print(argv) 
    for arg in argv:
        print("argumentos de *argv:", arg)
        print("Terminamos")
    else:
         print("Error: argumentos invalidos o ausentes")
 

test_var_args('python','foo', 'bar', "hola")

