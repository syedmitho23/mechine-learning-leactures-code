print("hello world")

num = int(input("Enter number :"))

store_list = []

for i in range(num):
    if i%2 == 0:
        store_list.append(i)
        print("Even Number :" ,i)
    else:
        print("Odd number :" ,i)
#print(store_list)