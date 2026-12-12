BASE_FARE = 100
RATE_PER_KM = 40
NIGHT_SURCHARGE_RATE = 0.20

distance_km = float(input("Enter ride distance (km): "))
ride_hour = int(input("Enter ride hour (0-23): "))

if distance_km < 0 or distance_km == 0:
    print("Invalid distance.")

elif not 0 <= ride_hour <= 23:
    print("Invalid ride hour.")

else:
    fare = BASE_FARE + RATE_PER_KM * distance_km

    if ride_hour >= 22 or ride_hour < 6:
        fare += fare * NIGHT_SURCHARGE_RATE

    print(f"Distance: {distance_km:g} km")
    print(f"Ride time: {ride_hour:02d}:00")
    print(f"Fare: Rs {fare:.2f}")
