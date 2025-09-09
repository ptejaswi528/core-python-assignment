def calculate_trip_fare(distance_km):
    base_fare = 50
    distance_fare_rate = 10
    total_fare = base_fare + (distance_km * distance_fare_rate)
    return int(total_fare)

if __name__ == "__main__":
    trips = [5, 10, 3]
    total_fare_all_trips = 0
    
    for i, distance in enumerate(trips):
        trip_fare = calculate_trip_fare(distance)
        total_fare_all_trips += trip_fare
        print(f"Trip {i + 1}: ${trip_fare}")

    print(f"Total Fare: ${total_fare_all_trips}")

