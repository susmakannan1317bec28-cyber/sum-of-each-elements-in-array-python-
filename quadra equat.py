#to find quadratic equation
#Sushmitha
x1=int(input("Enter the x^2:"))
x2=int(input("Enter the the x:"))
x3=int(input("Enter the constant:"))
c1=((x2**2)-(4*x1*x3))**0.5
c2=(-x2+c1)/(2*x1)
c3=(-x2-c1)/(2*x1)
print("The roots of the equation are ",c2,c3)
