with open("student.txt", "w") as f:
    f.write("Adeola\n")
    f.write("Bobola\n")
    f. write("Abiola")

with open("student.txt", "r") as f:
    for line in f:
        print(line.strip())


def add(x, y):
    return(x+y)

def multiply(x, y):
    return(x ** y)