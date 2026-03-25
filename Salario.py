#Ejercicio13DEMBR

SALARIO_BASE = 3500.00
BONO_PRODUCTIVIDAD = 500.00
IMPUESTO = 0.12

# Datos del empleado
nombre_empleado = 'Lucia Gonzalez'
es_empleado_fijo = True

#Calcular el salario bruto
salario_bruto = SALARIO_BASE * IMPUESTO

# Cálculo del descuento por impuestos
descuento = salario_bruto * IMPUESTO

#Calculo del slario neto
salario_neto = salario_bruto - descuento

# Mostrar informacion
print('Nombre del empleado :', nombre_empleado)
print('¿Empleado fijo ? : ', es_empleado_fijo)
print('Salario base: ', SALARIO_BASE)
print('Bono de productividad :', BONO_PRODUCTIVIDAD)
print('Salario bruto: ', salario_bruto)
print('Descuento por impuesto: ', descuento)
print('Salario neto: ', salario_neto)