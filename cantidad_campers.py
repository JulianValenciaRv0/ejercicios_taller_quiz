'''
EL AREA ACADEMICA DE CAMPUSLANDS DESEA CONSTRIUR UN ALGORITMO QUE LE PERMITA LEER N CANTIDAD DE CAMPERS QUE SE ENCUENTRAN ASOCIADOS 
A UN GRUPO DE UN SKILL ESPECIFICO DEL PROGRAMA GENERAL DE ENTRENAMIENTO. EL COORDINADOR ACADEMICO DEBE REGISTRAR LOS CAMPERS TENIENDO 
EN CUENTA LA SIGUIENTE INFORMACION:

1. NOMBRE DEL CAMPER
2. EDAD
3. CIUDAD DE ORIGEN
4. GENERO

EL ALGORITMO DEBE PROCESAR LA INFORMACION SUMINISTRADA POR EL COORDINADOR ACADEMICO Y PERMITIRLE VISUALIZAR EL SIGUIENTE INFORME ESTADISTICO:

1. CANTIDAD DE CAMPERS MENORES DE EDAD
2. CANTIDAD DE CAMPERS MAYORES DE EDAD
3. CANTIDAD DE CAMPERS MUJERES
4. CANTIDAD DE CAMPERS HOMBRES
5. PROMEDIO GENERAL DEL GRUPO.
6. CANTIDAD DE CAMPERS QUE VIVEN FUERA DE BUCARAMANGA.
'''

import os

def registro (campersMinors, campersOlders, campersWomen, campersMan, campersOutside, numEstudiantes, contadorAges, contadorOtorgados):
    for estudiante in range(0, numEstudiantes):
        
        
        nombre = input("Ingresa tu nombre: ")

        while(True):
            saveLocation = input("Ingresa tu ciudad de origen: ").lower()
            if (saveLocation != "bucaramanga"):
                campersOutside += 1
            break
        
       
        while(True):
            edad = int(input("Ingresa tu edad: "))
            if (edad <= 0):
                print("La edad digitada no puede ser menor o igual a 0")
                os.system("pause")
            elif (edad < 18):
                contadorAges += edad
                campersMinors += 1
                break
            elif (edad >= 18):
                contadorAges += edad
                campersOlders += 1
                break
                
            
        while(True):    
            genero = input("Ingresa tu genero 'masculino o femenino': ").lower()
            if(genero != "masculino") and (genero != "femenino"):
                print("Debes ingresar o genero femenino o masculino, vuelve a digitar")
                os.system("pause")
            elif (genero == "masculino"):
                campersMan += 1
                break
            elif (genero == "femenino"):
                campersWomen += 1
                break

        while(True):    
            contadorFault = int(input("Ingresa tus fallas: "))
            if(contadorFault < 0):
                print("No puedes ingresar un digito menor a 0")
                os.system("pause")
            else:
                break
        print("------------------------------------------------------------------------")

        
        if (saveLocation != "bucaramanga") and (contadorFault <=3):
                contadorOtorgados += 1
        


       

    return campersMinors, campersOlders, campersMan, campersWomen, campersOutside, contadorAges, contadorFault, saveLocation, contadorOtorgados


contadorMinors = 0
contadorOlders = 0
contadorWomen = 0
contadorMan = 0
contadorOutside = 0
contadorAges = 0
contadorOtorgados = 0



numEstudiantes = int(input("Ingrese la cantidad de campers que estan asociados: "))
numMinors, numOlders, numWomen, numMan, numOutside, ages, faults, location, numWinners = registro(contadorMinors, contadorOlders, contadorWomen, contadorMan, contadorOutside, numEstudiantes, contadorAges, contadorOtorgados)
totalValue = numWinners * 20000
promedio = ages / numEstudiantes


print(f"El promedio general del grupo es: {promedio}")
print(f"El total a pagar que debe el coordinador es: {totalValue}")
print(f"Los estudiantes menores son: {numMinors}")
print(f"Los estudiantes mayores son: {numOlders}")
print(f"Los estudiantes masculinos son: {numMan}")
print(f"Los estudiantes femeninos son: {numWomen}")
print(f"Los estudiantes que viven fuera de Bucaramanga son: {numOutside}")




    


