#Datos de lista
nombres = []
venta = []
#Captura de datos
print(f" === Sistema de comisiones ===")
vendedores = int(input("¿Cuántas ventas vas a registrar? "))
for i in range(vendedores):
    vendedor = input(f"Nombre del vendedor: ")
    monto = float(input(f"Monto de la venta: $"))
    nombres.append(vendedor)
    venta.append(monto)
print("-"*60)
print(f"{'Vendedor':<12} {'Monto':<9} {'Comisión %':<15} {'Comisión total $'}")
print("-"*60)

#Cálculos
#Comisiones por monto
for i in range(len(nombres)):
    if venta[i] <= 500: comision = 3
    elif venta[i] >500 or venta <1999.99: comision = 5
    elif venta[i] >2000 or venta <4999.99: comision = 8
    else: comision = 12
    comision_total = (comision/100)*monto
 #Impresión de ticket
    print(f"{nombres[i]:<12} {venta[i]:<9.1f} {comision:<15} {comision_total} {"\n------------------------------------------------------------"}")

#Máximo y mínimo
mejor = venta[0]
el_mejor = 0

for i in range(1, len(venta)):
  mejor = [i]
  el_mejor = venta

#Última impresión
print(f"Mejor vendedor del día: {nombres[el_mejor]} Venta: {mejor:.1f}")
print("-"*60)