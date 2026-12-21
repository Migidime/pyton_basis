class persoon:
    def __init__(self, naam, leeftijd):
        self.naam = naam
        self.leeftijd = leeftijd

    def uitvoer (self):
           print(f"mijn naam is {self.naam} en ik ben {self.leeftijd} jaar oud")

persoon = persoon("Thishan", 18)
persoon.uitvoer()