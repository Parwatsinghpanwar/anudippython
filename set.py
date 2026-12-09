
print("Q:- 1 Ans ")

set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 50, 60, 70}

unique_items = set1.union(set2)
print(unique_items)

print("Q:- 2 Ans ")
set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 50, 60, 70}

result = set1.symmetric_difference(set2)
print(result)

print("Q:- 3 Ans ")
set1 = {10, 20, 30, 40, 50}
set2 = {60, 70, 80, 90, 10}

if set1.isdisjoint(set2):
    print("Two sets have no items in common")
else:
    print(set1.intersection(set2))


print("Q:- 4 Ans ")
set1 = {10, 20, 30, 40, 50}
set2 = {30, 40, 50, 60, 70}

set1.intersection_update(set2)
print(set1)






