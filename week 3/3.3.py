import time
getal1 = int(input("voor een getal 1 in"))
getal2 = int(input("voor een getal 2 in"))
time.sleep(0.3)
if getal1 > getal2:
 print("getal 1 is groter dan getal 2")

elif getal1 < getal2:
 print("getal 2 is groter dan getal 1")

elif getal1 == getal2:
    print("getal 1 en getal 2 zijn even groot")

else:
    print("er is iets fout gegaan probeer het opnieuw")