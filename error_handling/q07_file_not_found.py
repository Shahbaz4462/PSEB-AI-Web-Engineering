# Muhammad Shahbaz | IUB SE 4M | PSEB AI Web Engineering
# Q7: Handle missing file (FileNotFoundError)
try:
    with open("missing_file.txt") as f:
        print(f.read())
except FileNotFoundError:
    print("File does not exist yet.")
finally:
    print("Program finished safely.")
