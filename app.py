import requests
import sqlite3
from datetime import datetime

conn = sqlite3.connect('quotes.db')
cursor = conn.cursor()

cursor.execute('''
create table if not exists favorites (
id integer primary key autoincrement,
quote text not null,
author text,
date_saved text default current_timestamp) ''')

conn.commit()
print("database and table ready.")

def get_random_quote():
    url = "https://zenquotes.io/api/random"
    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        data = response.json()
        quote = data[0]["q"]
        author = data[0]["a"]
        print(f'\n "{quote}" - {author}')
        return quote, author
    else:
        print("Error fetching quote:", response.status_code)
        return None, None
    
def save_quote(quote, author):
    cursor.execute("Insert into favorites (quote, author, date_saved) values(?, ?, ?)", 
                   (quote, author, datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
    conn.commit()
    print("Quote saved successfully!")

def view_saved_quotes():
    cursor.execute("select * from favorites order by date_saved desc")
    rows = cursor.fetchall()

    if not rows:
        print("\n No Saved Quotes Yet.")
    else:
        print("\n Your Favorite Quotes:")
        for row in rows:
            print(f"{row[0]}. \"{row[1]}\" - {row[2]} ({row[3]})")

def menu():
    while True:
        print("\n===== Random quote Generator =====")
        print("1. Get Random Quote")
        print("2. View Saved Quotes")
        print("3. Exit")

        choice = input("Enter Your Choice 1/2/3: ")

        if choice == '1':
            quote, author = get_random_quote()
            if quote:
                save_choice = input("Do you want to save this quote? (y/n): ").lower()
                if save_choice == 'y':
                    save_quote(quote, author)
        elif choice == '2':
            view_saved_quotes()
        elif choice == '3':
            print('Exiting... Have a inspired day!')
            break
        else:
            print('Invalid choice try again')
menu()
conn.close() 