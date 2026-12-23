#ARITHMETIC OPERATORS
a=9
b=5
print('a+b=',a+b)
print('a-b=',a-b)
print('a*b=',a*b)
print('a/b=',a/b)
print('a%b=',a%b)
print('a//b=',a//b)
print('a**b=',a**b)

#ASSIGNMENT OPERATORS
x=4
print("Initial value:",x)
x+=2
print("After addition:",x)
x-=3
print("After subtraction:",x)
x*=4
print("After multiplication:",x)
x/=2
print("After division:",x)
x%=4
print("After modulus:",x)
x//=2
print("After floor division:",x)
x**=4
print("After exponent:",x)

#COMPARISION OPERATORS
p=45
q=65
print("p>q:",p>q)
print("p<q:",p<q)
print("p==q:",p==q)
print("p!=q:",p!=q)
print("p>=q:",p>=q)
print("p<=q:",p<=q)

#LOGICAL OPERATORS 
r=50
s=20
t=70
print("r>t and s<r:",r>t and s<r)
print("t>s or t<s:",t>s or t<s)
print("not(r<t)",not(r<t))

#IDENTITY OPERATORS
u={"Kavya","Maha","Gova","Arjun"}
v={"Seetha","Ram","Krishna","Radha"}
w=u
print("w is v",w is v)
print("v is u",v is u)
print("w is u",w is u)

#MEMBERSHIP OPERATORS
i=[45,78,23,56,69]
j=[50,20,70,40,60]
print("26 in j:",26 in j)
print("99 not in i:",99 not in i)
print("23 in i:",23 in i)

#BITWISE OPERATORS
m=9
n=7
print("Bitwise AND:",m&n)
print("Bitwise OR:",m|n)
print("Bitwise NOT:",~m)
print("Bitwise XOR:",m^n)
print("Bitwise left shift:",m<<n)
print("Bitwise rightshift:",m>>n)