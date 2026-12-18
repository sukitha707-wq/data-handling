crypto = {
    "Bitcoin": 90000,
    "Ethereum": 3000,
    "Dogecoin": 0.15,
    "Litecoin": 100
}

print("Cryptocurrency Prices")

for name, price in crypto.items():
    print(name, ":", price, "USD")