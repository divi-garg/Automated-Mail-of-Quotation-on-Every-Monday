import smtplib
import datetime as dt
import random

rn = dt.datetime.now()
day_of_the_week = rn.weekday()

with open("quotes.txt","r")as quotes_file:
    quotes = [line.strip() for line in quotes_file if line.strip()]

current_quote = random.choice(quotes)

my_email = "divishag118@gmail.com"
password = "xaoe cohx tvfa fhiq"
connection = smtplib.SMTP("smtp.gmail.com")
connection.starttls()
connection.login(user=my_email,password=password)

if day_of_the_week == 0:
    connection.sendmail(from_addr=my_email,to_addrs="csaiml22071@glbitm.ac.in",msg=f"Subject:Today's Quote\n\n{current_quote} ")
connection.close()