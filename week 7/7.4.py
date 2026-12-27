try:
    age = int(input("Hoe oud ben je? "))
except ValueError:
    print("ongeldige invoer")
# het progamma geeft geen fout melding als ik een letter of een lege enter invoer