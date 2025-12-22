s = input("Enter a list: ")
items = s.split()

freq = {}

for item in items:
    if item in freq:
        freq[item] += 1
    else:
        freq[item] = 1

print(freq)

max_count = 0
popular = ""

for item, count in freq.items():
    if count > max_count:
        max_count = count
        popular = item

print("Most popular item:", popular)

once_items = []
for item, count in freq.items():
    if count == 1:
        once_items.append(item)

print("Purchased once:", " ".join(once_items))

print("Sorted by frequency:")

items_list = []
for item in freq:
    items_list.append((item, freq[item]))

for i in range(len(items_list)):
    for j in range(i + 1, len(items_list)):
        if items_list[j][1] > items_list[i][1]:
            items_list[i], items_list[j] = items_list[j], items_list[i]

for item, count in items_list:
    print(item, count)
