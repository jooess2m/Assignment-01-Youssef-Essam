items = {}

while True:
    try:
        item = input().lower()
    except EOFError:
        break

    items[item] = items.get(item, 0) + 1

for item in sorted(items):
    print(items[item], item.upper())
