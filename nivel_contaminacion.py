import os

def solicitarCantidad (nombre):
    
    while(True):
        cantidad = int(input(f"Ingresa la cantidad de {nombre}: "))
        if (cantidad <= 0):
            print("El numero de la cantidad no puede ser menor o igual a 0, vuelve a digitar")
            os.system("pause")
            continue
        else:
            break
        
    while(True):
        potencia = int(input(f"Ingrese la potencia de {nombre}:"))
        if (potencia <= 0):
            print("El numero de la potencia no puede ser menor o igual a 0, vuelve a digitar")
            os.system("pause")
            continue
        else:
            break

    while(True):    
        emision = float(input(f"Ingresa el factor de emision de {nombre}: "))
        if (emision <= 0):
            print("El numero de la potencia no puede ser menor o igual a 0, vuelve a digitar")
            os.system("pause")
            continue
        else:
            print("----------------------------------------------------------------------------------")
            break
    
    
        
    return cantidad, potencia, emision
    

        
def calculoEnergiAnual (cantidad,consumo, HORASDIARIAS, DIASPORANO, factorEmision):
    potenciaTotalEnkW = (cantidad *  consumo) / 1000
    energiaDiaria = potenciaTotalEnkW * HORASDIARIAS
    energiaAnual = energiaDiaria * DIASPORANO

    emision = energiaAnual * factorEmision

    return emision



#Energia

HORASDIARIAS = 8
DIASPORANO = 250
factorEmision = 0.5

cantComputadoras, potenComputadoras, emisionComputadoras = solicitarCantidad("computadoras")
cantMonitores, potenMonitores, emisionMonitores  = solicitarCantidad("monitores")
cantImpresoras, potenImpresoras, emisionImpresoras = solicitarCantidad("impresoras")
cantVentiladores, potenVentiladores, emisionVentiladores = solicitarCantidad("ventiladores")
cantAires, potenAires, emisionAires = solicitarCantidad("aires acondicionados")
cantRefrigeradores, potenRefrigeradores, emisionRefrigeradores = solicitarCantidad("refrigeradores")
cantIluminacion, potenIluminacion, emisionIluminacion = solicitarCantidad("iluminacion")
cantOtros, potenOtros, emisionOtros = solicitarCantidad("otros")

emisionTotalComputadoras = calculoEnergiAnual(potenComputadoras, cantComputadoras, HORASDIARIAS, DIASPORANO, emisionComputadoras)
emisionTotalMonitores = calculoEnergiAnual(potenMonitores, cantComputadoras, HORASDIARIAS, DIASPORANO, emisionMonitores)
emisionTotalImpresoras = calculoEnergiAnual(potenImpresoras, cantImpresoras, HORASDIARIAS, DIASPORANO, emisionImpresoras)
emisionTotalVentiladores = calculoEnergiAnual(potenVentiladores, cantVentiladores, HORASDIARIAS, DIASPORANO, emisionVentiladores)
emisionTotalAires = calculoEnergiAnual(potenAires, cantAires, HORASDIARIAS, DIASPORANO, emisionAires)
emisionTotalRefrigeradores = calculoEnergiAnual(potenRefrigeradores, cantRefrigeradores, HORASDIARIAS, DIASPORANO, emisionRefrigeradores)
emisionTotalIluminacion = calculoEnergiAnual(potenIluminacion, cantIluminacion, HORASDIARIAS, DIASPORANO, emisionIluminacion)
emisionTotalOtros = calculoEnergiAnual(potenOtros, cantOtros, HORASDIARIAS, DIASPORANO, emisionOtros)


print(cantComputadoras)

emisionTotal = emisionTotalComputadoras + emisionTotalMonitores + emisionTotalImpresoras + emisionTotalVentiladores + emisionTotalAires + emisionTotalRefrigeradores + emisionTotalIluminacion + emisionTotalOtros
print(f"La emision total segun la cantidad, potencia y factor de emision de todos los dispositivos es: {emisionTotal}")














