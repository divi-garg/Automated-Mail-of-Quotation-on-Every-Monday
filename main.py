import smtplib
import datetime as dt
import random
import os
rn = dt.datetime.now()
day_of_the_week = rn.weekday()

with open("quotes.txt","r")as quotes_file:
    quotes = [line.strip() for line in quotes_file if line.strip()]

current_quote = random.choice(quotes)

my_email = os.environ.get("EMAIL")
password = os.environ.get("EMAIL_PASSWORD")

connection = smtplib.SMTP("smtp.gmail.com")
connection.starttls()
connection.login(user=my_email,password=password)

if day_of_the_week == 0:
    connection.sendmail(from_addr=my_email,to_addrs = os.environ.get("TO_EMAIL"),msg=f"Subject:Today's Quote\n\n{current_quote} ")
connection.close()
