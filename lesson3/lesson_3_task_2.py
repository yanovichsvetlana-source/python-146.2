from smartphone import Smartphone

catalog = [
    Smartphone("Apple", "iPhone 17 Pro Max", "+79111234567"),
    Smartphone("Samsung", "Galaxy S24", "+79117654321"),
    Smartphone("Xiaomi", "Redmi Note 12", "+79118888888"),
    Smartphone("Google", "Pixel 8", "+79110000000"),
    Smartphone("Honor", "Magic 6", "+79115555555"),
]

for phone in catalog:
    print(f"{phone.brand} - {phone.model}. {phone.phone_number}")
