# Muhammad Shahbaz | IUB SE 4M | PSEB AI Web Engineering
# Q3: Append a new student without deleting old data
with open("students.txt", "w") as f:
    f.write("Ali\nFatima\n")
with open("students.txt", "a") as f:
    f.write("Hassan\n")
with open("students.txt") as f:
    print(f.read())
