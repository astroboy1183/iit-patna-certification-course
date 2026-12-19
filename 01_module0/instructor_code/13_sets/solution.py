# set_tasks.py

# 1. Remove Duplicates from a List
nums = [1, 2, 2, 3, 4, 4, 5]
unique_nums = sorted(set(nums))
print("1. List without duplicates (sorted):", unique_nums)

# 2. Find Common Items Between Two Lists
list1 = [1, 2, 3, 4]
list2 = [3, 4, 5, 6]
common_elements = set(list1) & set(list2)
print("2. Common elements between list1 and list2:", common_elements)

# 3. Set Difference
a = [1, 2, 3, 4, 5]
b = [3, 4, 6]
diff_a_b = set(a) - set(b)
print("3. Elements in a but not in b:", diff_a_b)

# 4. Fast Membership Check
words = ["apple", "banana", "grape", "orange"]
words_set = set(words)
print("4. Is 'grape' in the set?", "grape" in words_set)
