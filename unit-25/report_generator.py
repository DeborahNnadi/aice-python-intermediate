import my_utils
import datetime
import random

def generate_report():
    now = datetime.datetime.now()
    date_str = now.strftime("%d %m %Y, %H:%M:%S,%p")
    random.seed(42)
    num_students = random.randint(20, 50)

    print(f"Date: {date_str}")
    print(f"Students: {num_students}")

if __name__ == "__main__":
    generate_report()


