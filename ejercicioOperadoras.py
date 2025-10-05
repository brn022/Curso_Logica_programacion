cuenta = 4669.36
propina = 30

totalPropina = cuenta *(propina/100)
totalAPagar = cuenta + totalPropina

totalcuenta1 = f"El total de la cuenta es ${cuenta}"
porcentaje = f"Porcentaje de propina: {propina}%"
propinaprint = f"La propina es: ${round(totalPropina,2)} " 
totalcuenta = f"Total de la cuenta a pagar: ${round(totalAPagar,2)} "

print(totalcuenta1)
print(porcentaje)
print(propinaprint)
print(totalcuenta)

