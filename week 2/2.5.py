import time

print("je bouwt nu een huis maar je wilt de opp weten")
time.sleep(1.5)
lengte = int(input("wat is de lengte?"))
breedte = int(input("wat is de breedte?"))
opp = breedte * lengte
time.sleep(0.5)
print(f"de opp is {opp}")