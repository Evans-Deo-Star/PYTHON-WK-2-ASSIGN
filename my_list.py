# Step 1: Create an empty list
my_list = []
print("Step 1 - created empty list:", my_list)

# Step 2: Append 10, 20, 30, 40
for val in (10, 20, 30, 40):
    my_list.append(val)
print("Step 2 - after appending 10, 20, 30, 40:", my_list)

# Step 3: Insert 15 at the second position (index 1)
my_list.insert(1, 15)
print("Step 3 - after inserting 15 at index 1:", my_list)

# Step 4: Extend with another list [50, 60, 70]
my_list.extend([50, 60, 70])
print("Step 4 - after extending with [50, 60, 70]:", my_list)

# Step 5: Remove the last element
removed_element = my_list.pop()
print(f"Step 5 - removed last element ({removed_element}):", my_list)

# Step 6: Sort the list in ascending order
my_list.sort()
print("Step 6 - after sorting:", my_list)

# Step 7: Find and print the index of 30
index_of_30 = my_list.index(30)
print("Step 7 - index of 30:", index_of_30)

 