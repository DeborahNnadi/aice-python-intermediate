raw_names = [" Antoniette Umoh", "Favour isaac", "YUSUF AHMED", "  gordon SpiFF  ", "GRET ahrdam", "Saviour Udom", "thankgod UchE"]

clean_names = [name.strip().title() for name in raw_names]

#Convert NGN prices to USD
prices_ngn = [3700, 67000, 34700, 25500, 90570]
exchange_rate = 1580
prices_usd = [round(p / exchange_rate, 2) for p in prices_ngn]

print(clean_names)
print(prices_usd)

