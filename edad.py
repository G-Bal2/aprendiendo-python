nota = int(input("¿Que nota obtuviste? "))

if nota < 5:
    print("Suspendido")

elif nota >= 5 and nota <= 6:
    print("Aprobado")

elif nota >= 7 and nota <= 8:
    print("Notable")

elif nota >= 9 and nota <= 10:
    print("Sobresaliente")