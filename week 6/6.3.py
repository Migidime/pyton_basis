class persoon:
    def __init__(self, naam):
        self.naam = naam


    def begroet(self):
     print(f"hoi mijn naam is {self.naam}")




persoon = persoon("Thishan")
persoon.begroet()


