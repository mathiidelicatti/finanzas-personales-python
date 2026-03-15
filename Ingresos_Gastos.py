# Finanzas Personales - Registro de Ingresos, Gastos e Inversiones
# Proyecto de práctica Python - Diccionarios, cálculos y archivos

#Diccionario para agregar datos
ingresos = {}
gastos = {}
inversiones = {}
#Bucle principal para el menu
while True :
    print('1-Agregar ingreso')
    print('2-Agregar gasto')
    print('3-Agregar inversion')
    print('4-Mostrar resumen ')
    print('5-Salir')
    
    opcion = input('Elija una opcion: ')
    #Ingreso de nuevo ingreso
    if opcion == '1':
        categoria = input('Categoria del ingreso: ')
        monto = float(input('Monto: '))
        if categoria in ingresos:
            ingresos[categoria] += monto
        else:
            ingresos[categoria] = monto
            print("Ingreso agregado ✅")
    #Ingreso de nuevo gasto
    elif opcion == '2':
        categoria = input('Categoria del gasto :')
        monto = float(input('Monto: '))
        if categoria in gastos:
            gastos[categoria] += monto
        else:
            gastos[categoria] = monto
            print('Gasto agregado ✅')
    #Ingreso de nueva inversion
    elif opcion == '3':
        categoria = input('Categoria de la inversion: ')
        monto = float(input('Monto: '))
        if categoria in inversiones:
            inversiones[categoria] += monto
        else:
            inversiones[categoria] = monto
            print('Inversion agregada ✅')
    #Mostrar resumen y balance
    elif opcion == '4':
        print('\n---Resumen---')
        print('Ingresos:', ingresos)
        print('Gastos:', gastos)
        print('Inversiones:', inversiones)
        total_ingresos = sum(ingresos.values())
        total_gastos = sum(gastos.values())
        total_inversiones = sum(inversiones.values())
        balance =  total_ingresos - total_gastos - total_inversiones
        print(f'Balance actual {balance}')
    #Salir del programa   
    elif opcion == '5':
        print('Saliendo...')
        break
    else:
        print(' Opcion invalida ')   