import sqlite3

user_connect = str(input("Location of database to connect: "))
cnct = sqlite3.connect(f"{user_connect}")
cur = cnct.cursor()

category = str(input("Input a category to open: "))
cur.execute(f"SELECT * FROM '{category}'")
table = cur.fetchall()
print(table)

user_input = input("Open (-1 to exit): ")
while user_input != "-1":
    cur.execute(f"SELECT * FROM '{user_input}'")
    table = cur.fetchall()
    print(table)    
    user_input = input("Open (-1 to exit): ")

print("farewell!")
cnct.close()