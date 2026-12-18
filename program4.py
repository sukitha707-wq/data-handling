city = input("Enter city name: ").strip().title()

weather = {
    "Chennai": "Sunny",
    "Bangalore": "Cloudy",
    "Mumbai": "Rainy",
    "Delhi": "Windy"
}

if city in weather:
    print("City:", city)
    print("Weather:", weather[city])
else:
    print("Weather information not available")