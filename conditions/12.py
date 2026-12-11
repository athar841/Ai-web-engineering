ride_km = int(input("Enter total distance in KM: "))
hour = int(input("Enter time of ride in 24 hours time: "))

if (hour >= 22 and hour <= 23) or hour < 6:
    adds = 20
else:
    adds = 0

base_fare = 100 + 40 * ride_km

fare = base_fare + (base_fare * adds / 100)

print(f"{ride_km}km at hour {hour},  Fare:Rs {fare}")
