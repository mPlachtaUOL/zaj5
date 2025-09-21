import sqlite3

conn = sqlite3.connect('sales.db')
cursor = conn.cursor()
cursor.execute('SELECT * FROM sales')
rows = cursor.fetchall()

print('a:')
for row in rows:
    if row[1] == 'Laptop':
        print(row)

print('b:')
for row in rows:
    if row[4] == '2025-05-07' or row[4] == '2025-05-08':
        print(row)

print('c:')
for row in rows:
    if row[3]/row[2] >= 200:
        print(row)



print('d:')
products = {}
for row in rows:
    if row[1] in products:
        products[row[1]] += row[3]*row[2]
    else:
        products[row[1]] = row[3]*row[2]

for product in products:
    print(f'{product}: {products[product]}$')


print('e:')
days = {}
for row in rows:
    if row[4] in days:
        days[row[4]] += row[2]
    else:
        days[row[4]] = row[2]

big_day = max(days, key=days.get)
print(f'{big_day}: {days[big_day]}')

conn.close()