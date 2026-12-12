prijs = int(input("voer de prijs in"))
aantal = int(input("hoeveel heb je ervan?"))
product = prijs * aantal

btw = int(input("hoeveel btw is het? kies uit 9% en 21% aan btw"))
btwingetal = btw / 100
btwproduct = product * btwingetal
totaalbedrag = product + btwproduct
print(f"jouw totale bedrag is {totaalbedrag}")