while True:
    try:
        getal = int(input("voer een random getal in"))
        print(f"juist! {getal} is een getal")
        break;
    except ValueError:
        print(f"ik zei een getal")