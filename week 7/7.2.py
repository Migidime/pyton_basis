try:
    getal1 = int(input("voer getal 1 in"))
    getal2 = int(input("voer getal 2 in en vervolgens wordt het gedeeld"))
    print(getal1 / getal2 )

except ZeroDivisionError:
    print("je kan niet delen door 0")
