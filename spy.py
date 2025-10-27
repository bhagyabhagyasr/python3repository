num=int(input("Enter number"))

sum=0

product=1

while num>0:
	dig=num%10
	sum=sum+dig
	product=product*dig
	num=num//10
if sum==product:
	print("The number is spy")
else:
	print("The number is not spy")

	