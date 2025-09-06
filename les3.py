#step1 start from 0 index of the list, check if the key = value of the 0 index
#step2 if value=key, number found then stop the search
#step3 if value does not match with the key,go to the next item in the list
#step4, repeat step 2 and step 3 untill number=found
#step5, if you reach the last item of the list and number is still not found, then number not found

list1=[]
k=int(input('Enter the key number '))
# count=int(input('Enter the range '))

# for i in range(count):
#      n=int(input('Enter the number '))
#      list.append(n)
list1=list(map(int,input('Enter you values with commas to seperate them').split(',')))
print(list1)
found=False
for item in list1:
    if item == k:
        found=True
        i=list1.index(item)
        break
if found==True:
        print('number found at '+str(i))
else:
    print('number not found')



# list1=[]
# list1=list(map(int,input('Enter your values with commas to seperate them') .split(',')))
# print(list1)


