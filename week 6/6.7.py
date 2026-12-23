for klanten in klant:
    print(klanten)


    class Klant:
        def __init__(self, klant_id , klant_naam , telefoonnummer):
            self.klant_id = klant_id
            self.klant_name = klant_naam
            self.telefoonnummer = telefoonnummer

        def uitvoer(self):
            print(f"{self.klant_id} {self.klant_name} {self.telefoonnummer}")

    klant1 = Klant(1,"Jan", '+061452712')
    klant2 = Klant(2,"marijke", '+067593482')
    klant3 = Klant(3,"stan", '+061446279')
    klant4 = Klant(4,"tom", '+06145678')
    klant5 = Klant(5,"tim", '+0613424245')

    klant1.uitvoer()
    klant2.uitvoer()
    klant3.uitvoer()
    klant4.uitvoer()
    klant5.uitvoer()