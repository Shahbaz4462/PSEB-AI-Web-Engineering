# Muhammad Shahbaz | IUB SE 4M | PSEB AI Web Engineering
# Q4: Count words and lines in a file
text = "Python is easy\nPython is powerful\nI love Python"
with open("notes.txt", "w") as f:
    f.write(text)
with open("notes.txt") as f:
    content = f.read()
print("Lines:", len(content.splitlines()))
print("Words:", len(content.split()))
