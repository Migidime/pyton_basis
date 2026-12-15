jaartal = int(input("voer een jaartal in"))
schrikkeljaar = jaartal / 4

if schrikkeljaar == int(schrikkeljaar):
    print("het is een schrikkeljaar")

elif schrikkeljaar == float(schrikkeljaar):
    print("helaas is dat geen schrikkeljaar")