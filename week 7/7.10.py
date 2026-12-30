while True:
    try:
        getal = int(input("kies een getal van 1 tot 10"))
        if getal > 1 and getal <= 10:
            print("juist em")
            break;
        else:
            print("ik zei een getal tussen 1 en de 10 probeer het opnieuw")
    except ValueError:
        print("sorry maar het moet een geheel getal zijn en geen letter")

    except ZeroDivisionError:
        print("sorry het ging iets het opnieuw")






