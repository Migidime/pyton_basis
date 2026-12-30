try:
    getal = int(input("Geef een getal: "))
except ValueError:
    print("Ongeldig getal")
    print(getal)

# als je dat doet dan ie het niet vanwege dat er letters zijn dus gaat gelijk naar
# de value error.