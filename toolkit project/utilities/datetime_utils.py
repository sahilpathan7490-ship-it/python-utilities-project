import datetime

def show_datetime():
    now = datetime.datetime.now()
    print("Current Date & Time:", now.strftime("%Y-%m-%d %H:%M:%S"))

def calculate_work_hours():
    start = input("Enter start time (HH:MM): ")
    end = input("Enter end time (HH:MM): ")

    start_time = datetime.datetime.strptime(start, "%H:%M")
    end_time = datetime.datetime.strptime(end, "%H:%M")

    diff = end_time - start_time
    print("Working Hours:", diff)