try:
    getal1= int(input("voer een getal in"))
    getal2= int(input("voer nu jouw 2de getal in om vervolgens te delen"))
    antw = (getal1 / getal2)
    print(antw)
except ValueError:
    print("er is iets fout gegaan het spijt mij.")

except ZeroDivisionError:
    print("je kan het niet delen door 0")