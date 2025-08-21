import smtplib
import datetime as dt
import pandas
import random
my_mail="unnathie3@gmail.com"
password="-----------------"

bday=pandas.read_csv("birthdays.csv")
for index,row in bday.iterrows():
    month=row["month"]
    day=row["day"]
    name=row["name"]
    to_mail=row["email"]
    now = dt.datetime.now()
    if now.day ==day and now.month==month:
        file=f"letter_templates/letter_{random.randint(1,9)}.txt"
        with open(file,"r") as letter:
            wish=letter.read()
            new_letter=wish.replace("[NAME]",name.upper())
            print(new_letter)
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(user=my_mail,password=password)
            connection.sendmail(from_addr=my_mail,to_addrs=to_mail,msg=f"Subject:HAPPY BIRTHDAYYY {name.upper()}\n\n"
                                                                       f"{new_letter}")