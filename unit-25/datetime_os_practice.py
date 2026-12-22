import datetime
import os

#Display current date
today = datetime.date.today()
print(f"Today's date : {today}")

#Display current time
now = datetime.datetime.now()
print(f"Current time : {now}")

formatted = now.strftime("%d %m %Y, %H:%M:%S %p")
print(f"Formatted : {formatted}")

#calculate a deadline
deadline = today + datetime.timedelta(days=30)
print(f"Deadline(25days) : {deadline}")

#Check the current working directory
current_dir = os.getcwd()
print(f"Current directory : {current_dir}")


