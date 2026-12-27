class klant:
    def __init__(self, naam, telefoonnummer):
        self.naam = naam
        self.telefoonnummer = telefoonnummer

    def uitvoer(self):
        print(self.naam , self.telefoonnummer)
        if len(self.telefoonnummer) == 10:
            print(f" dit nummer ({self.telefoonnummer}) is geldig")


        else:
            print("sorry maar dit is nep")

persoon = klant('persoon', '+061452712')
persoon.uitvoer()

