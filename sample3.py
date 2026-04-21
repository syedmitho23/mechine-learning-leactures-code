#words = ['python','java', 'cpp', 'javascript','php', 'CSHARP']

#print(len(words))

#for index ,item in enumerate(words , start=1):
#    print(f"value of {index} is : {item}")

books = ['english','math', 'Physics' , 'chemistry ', 'biolyyyyyogy']
max_length = books[0]
max_index = 0
for index , item in enumerate(books , start=1):
    if len(item) > len(max_length):
        max_length = item
        max_index = index
print(f"the long word is : {max_length} and its idex is :{max_index}")

     

