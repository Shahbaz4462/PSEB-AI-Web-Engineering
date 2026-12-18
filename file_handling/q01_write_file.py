# Muhammad Shahbaz | IUB SE 4M | PSEB AI Web Engineering
# Q1: Write names of 5 students into a file
names = ["Ali", "Fatima", "Ahmed", "Ayesha", "Bilal"]
with open("students.txt", "w") as f:
    for name in names:
        f.write(name + "\n")
print("students.txt written with", len(names), "names")
