import random

users = ["admin", "Alua", "Anel", "Nursulu", "Samat", "Damir"]
objects = ["File_1", "File_2", "File_3", "CD-RW", "Flash_drive"]

# rights: read = 4, write = 2, grant = 1  (7 = all, 0 = nothing)
rights = {"read": 4, "write": 2, "grant": 1}

# 1. Create the access matrix
matrix = []
for user in users:
    if user == "admin":
        matrix.append([7, 7, 7, 7, 7])
    else:
        matrix.append([random.randint(0, 7) for o in objects])

print("Access matrix (read=4, write=2, grant=1):")
for i in range(len(users)):
    print(users[i], matrix[i])

# 2. User sessions
while True:
    name = input("\nUser: ")
    if name not in users:
        print("Identification failed.")
        continue
    u = users.index(name)
    print("Identification succeeded. Welcome!")
    for j in range(len(objects)):
        allowed = [r for r in rights if matrix[u][j] & rights[r]]
        print(objects[j], ":", allowed)

    while True:
        cmd = input("Command> ")
        if cmd == "quit":
            print("Goodbye,", name)
            break
        if cmd not in rights:
            print("Commands: read, write, grant, quit")
            continue
        j = int(input("Object number (1-5): ")) - 1

        if cmd == "grant":
            right = input("Which right: ")
            target = input("To which user: ")
            if matrix[u][j] & 1 and matrix[u][j] & rights[right] and target in users:
                t = users.index(target)
                matrix[t][j] = matrix[t][j] | rights[right]
                print("Operation succeeded.")
            else:
                print("Operation denied.")
        elif matrix[u][j] & rights[cmd]:
            print("Operation succeeded.")
        else:
            print("Operation denied.")
