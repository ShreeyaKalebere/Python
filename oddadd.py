num=int(input("Enter the number ::"))
i=0
total=0
while i<=num:
     if(i%2==1):
      total += i
      print(i,end=' ')
     i+=1
print("Sum of first", num, "even natural numbers is:", total)