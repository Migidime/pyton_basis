prijs = float(input("voer de prijs in pls"))
lid = input("ben je een lid?(ja of nee)")
korting = prijs * 1,1
if lid == "ja":
 print(f"je totaal bedrag is nu {korting}")

else:
    print(f"je totaal bedrag is {prijs}")