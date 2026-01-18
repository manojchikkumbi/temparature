def get_vehicle_details():
    return {
        "number": "TN09AB1234",
        "speed": 90
    }

def display_details(vehicle):
    print("\n====== VEHICLE DETAILS ======")
    print("Vehicle Number:", vehicle["number"])
    print("Speed:", vehicle["speed"], "km/h")

    if vehicle["speed"] > 80:
        print("Warning: Speed limit exceeded")

    print("============================")

if __name__ == "__main__":
    vehicle = get_vehicle_details()
    display_details(vehicle)