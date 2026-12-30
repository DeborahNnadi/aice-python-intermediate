num = [3, 6, 14, 35, 7, 25, 5, 12, 35, 49]
squared = [n **2 for n in num]

print(squared)

#Double each number
doubled = [n *2 for n in num]

#Only odd numbers - filtering
num = list(range(1, 50))
odds = [n for n in num if n % 3 == 0
]

print(odds)
