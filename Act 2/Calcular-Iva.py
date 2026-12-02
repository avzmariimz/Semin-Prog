precio = float(input("Ingresa el precio sin IVA: "))

iva = precio * 0.16
total = precio + iva

print("IVA:", iva)
print("Precio final con IVA:", total)