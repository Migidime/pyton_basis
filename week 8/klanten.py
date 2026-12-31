class Klant:
    def __init__(self, klant_id , klant_naam , telefoonnummer):
        self.klant_id = klant_id
        self.klant_name = klant_naam
        self.telefoonnummer = telefoonnummer

    def uitvoer(self):
        print(f"{self.klant_id} {self.klant_name} {self.telefoonnummer}")

