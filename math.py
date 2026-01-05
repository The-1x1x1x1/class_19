import math

n=float(input("enter number: "))
print(f"floor and ceiling values: {str(math.floor(n))} and {str(math.ceil(n))}")

x=10
y=-15
print('value of x after copysign from y: ' + str(math.copysign(x,y)) )

n1=int(input("enter number: "))
n2=int(input("enter number: "))
print("absolute value of ",n1, "and",n2, "are: "+str(math.fabs(n1))+" and "+str(math.fabs(n2)))
print("gcd of ",n1, "and",n2, "are: "+str(math.gcd(n1,n2)))