#Create a list containing five student marks and convert it into a tuple
mark=[78,35,92,40,61]
mark_tuple=tuple(mark)

#Display both collections and their data types
print("List",mark, "|Type:", type(mark))
print("Tuple",mark_tuple, "|Type:", type(mark_tuple))

#Find and display the highest and lowest marks using appropriate built-in operations
print("Highest mark: ",max(mark_tuple))
print("Lowest mark: ",min(mark_tuple))

#Count how many students scored at least 40 marks
count=(mark[0]>=40 + mark[1]>=40 + mark[2]>=40 + mark[3]>=40 + mark[4]>=40)
print(f"No. of students who got atleast 40 marks: {count}")

#Check whether all marks are within the valid range of 0 to 100 and display the Boolean result
valid=min(mark)>=0 and max(mark)<=100
print("All marks within 0 to 100, valid: ",valid)

#Try changing one element in the list and one element in the tuple.
mark[0]=80
print("Modified list: ", mark)

# marks_tuple[0] = 80   # Causes an error: tuples are immutable
# Observation: The list accepts the change because it is mutable. The tuple
# does not allow item assignment, so Python raises a TypeError
# ("'tuple' object does not support item assignment"). Tuples are used when
# data should stay fixed, and lists when data needs to change.
