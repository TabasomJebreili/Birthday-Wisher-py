import datetime as dt
import smtplib
import pandas
import random
import os
from dotenv import load_dotenv

load_dotenv()

now = dt.datetime.now()
month = now.month
day = now.day

my_email = os.getenv("MY_EMAIL")
my_password = os.getenv("MY_PASSWORD")
birthday_table = pandas.read_csv("birthdays.csv")
birthday_dict = birthday_table.to_dict(orient="records")
print(birthday_dict)

list_of_letters = []
for n in range(1, 4):
    with open(f"letter_templates/letter_{n}.txt", "r") as file:
        list_of_letters.append(file.read())

for people in birthday_dict:
    if int(people["month"]) == month and int(people["day"]) == day:
        to_email = people["email"]
        default_letter = random.choice(list_of_letters)
        my_letter = default_letter.replace("[NAME]", people["name"])
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(my_email, my_password)
            connection.sendmail(from_addr=my_email, to_addrs=to_email, msg=f"Subject:HBD\n\n{my_letter}")

