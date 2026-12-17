from address import Address
from mailing import Mailing

to_address = Address("123456", "Москва", "Ленина", "10", "15")
from_address = Address("654321", "Санкт-Петербург", "Пушкина", "20", "5")
cost = 150
track = "AB123456789CD"

mailing = Mailing(to_address, from_address, cost, track)

print(f"Отправление {mailing.track} из {mailing.from_address} в {mailing.to_address}. Стоимость {mailing.cost} рублей.")
