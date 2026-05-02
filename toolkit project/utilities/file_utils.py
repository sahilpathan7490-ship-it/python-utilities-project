def write_log(data):

    with open("logs.txt", "a") as file:
        file.write(data + "\n")

    print("Data saved to file")

def read_log():

    try:
        with open("logs.txt", "r") as file:
            print(file.read())
    except:
        print("No log file found")