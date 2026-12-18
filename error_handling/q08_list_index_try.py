# Muhammad Shahbaz | IUB SE 4M | PSEB AI Web Engineering
# Q8: List index error handling (IndexError)
cities = ["Bahawalpur", "Lahore", "Karachi"]
for index in [0, 2, 5]:
    try:
        print(index, cities[index])
    except IndexError:
        print(index, "is out of range")
