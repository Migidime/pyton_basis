class Persoon:
    def __init__(self, naam1, naam2, naam3):
        self.naam1 = naam1
        self.naam2 = naam2
        self.naam3 = naam3

    def uitvoer(self):
           print(f"mijn 3 goeie vrienden zijn: {self.naam1},{self.naam2} en {self.naam3}")

persoon = Persoon("Jayden", "Justin", "Matthew")
persoon.uitvoer()