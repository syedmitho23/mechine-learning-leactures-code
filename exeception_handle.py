#exeception handling in python
# try:
#     age = int(input("Enter your age: "))
#     print(f"Your age is: {age}")
# except ValueError:
#     print("Please enter a valid integer for your age.")

# print("This will always be printed, regardless of whether an exception occurred or not.")

#final and exit block
#finally:

# file not found error handling

file = open("filename12.txt" , "r")
# file.write("This is a sample text. \n new line \n another line")


# file.write("hello line1 words are in file \n")
# file.write("hello line2 some words are in file \n")
# file.write("hello line3 words are in file \n")
# file.write("hello line4 words are in file")




# file.close()

# data = file.read()
# data = file.readline()
data = file.readlines()
print(data)
# file.close()