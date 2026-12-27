while True:
    try:
        getal = int(input("voer getal 1 in"))
        print(f"dit is jouw getal {getal}")
        break;

    except ValueError:
        print("ongeldige invoer")