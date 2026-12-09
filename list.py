
# Q:- 1 

# list_a=[1,3,4,5,6,7]
# sum=0
# for i in list_a:
#     sum=sum+i
# print(sum)


# Q:- 2 
# numbers = [25, 11, 7, 75, 56]

# largest = numbers[0]
# smallest = numbers[0]

# for num in numbers:
#     if num > largest:
#         largest = num
#     if num < smallest:
#         smallest = num

# print("Largest number:", largest)
# print("Smallest number:", smallest)

# Q:-3
# items = [1, 2, 3, 2, 4, 5, 1, 6, 4]
# seen = []
# duplicates = []

# for item in items:
#     if item in seen and item not in duplicates:
#         duplicates.append(item)
#     else:
#         seen.append(item)

# print("Duplicate values:", duplicates)


# Q:- 4 
# original_list = [1, 1, 2, 3, 4, 4, 5, 1]
# first_part_length = 3

# part1 = original_list[:first_part_length]
# part2 = original_list[first_part_length:]
# result = (part1, part2)

# print("Splitted the said list into two parts:")
# print(result)

# Q:-5  

colors = ['red', 'green', 'white', 'black']

print("Traverse the said list in reverse order:")
for i in range(len(colors) - 1, -1, -1):
    print(f"Index {i}: {colors[i]}")
