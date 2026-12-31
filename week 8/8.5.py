
from klanten import Klant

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

if __name__ == "__main__":
    print(klant2.klant_id)
    #het pakt een stukje van de gegevens op die je geplaast heb in jouw klas en laat alleen dat
    #stukje zien