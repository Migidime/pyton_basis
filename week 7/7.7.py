import time

try:
    getal1= int(input("voer een getal in"))
    getal2= int(input("voer nu jouw 2de getal in om vervolgens te delen"))
    antw = (getal1 / getal2)
    time.sleep(0.5)
    print(antw)
except ValueError:
    time.sleep(1)
    print("er is iets fout gegaan het spijt mij.")

except ZeroDivisionError:
    time.sleep(1)
    print("je kan het niet delen door 0")
finally:
    time.sleep(0.4)
    print("klaar met rekenen")