#Simple and compound interest
#Sushmitha
p=int(input("Enter the amount"))
r=int(input("Enter the intrest"))
t=int(input("Enter the number of moinths"))
print("simple interest ",(p*r*t)/100)
s1=1+(r/100)
s2=pow(s1,t)
s3=p*(s2-1)
print("compund interst is",s3)
