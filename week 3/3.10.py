lengte = float(input("hoe lang ben je (in cm)?"))
gewicht = float(input("hoe zwaar ben je?"))
BMI = gewicht / (lengte * lengte)
if BMI < 18.5:
    print(BMI)
    print("Je bent ondergewicht")

elif BMI >= 18.5 and BMI <= 25:
    print(BMI)
    print("Je heb een gezond gewicht")

else:
    print(BMI)
    print("Je bent overgewicht")