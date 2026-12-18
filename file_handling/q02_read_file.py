# Muhammad Shahbaz | IUB SE 4M | PSEB AI Web Engineering
# Q2: Read a file and print each line with its number
with open("students.txt", "w") as f:
    f.write("Ali\nFatima\nAhmed\n")
with open("students.txt", "r") as f:
    for i, line in enumerate(f, start=1):
        print(i, line.strip())
