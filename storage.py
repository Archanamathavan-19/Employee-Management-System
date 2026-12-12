FILE = "employees.txt"

def read_data():
        with open(FILE, "r") as f:
            return [x.strip() for x in f if x.strip()]

def save_data(data):
    with open(FILE, "w") as f :
        f.write("\n".join(data) + "\n")

def add_data(record):
    with open(FILE, "a") as f:
        f.write(record + "\n")                