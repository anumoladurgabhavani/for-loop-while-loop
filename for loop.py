#loops
#for(),while(),range(),continue(),pass()
a=[10,20,30,40,50]
for i in a:
    print(i)

a=[10,20,30,40,50,60]
for i in a:
    print(i)
    
a=[10,20,30,40,50]
for i in a:
    print(i,end=" ")

    
a=[10,20,30,40,50]
for i in a:
    print(i)
    print(type(a))
    print(type(i))


    
a=(10,20,30,40,50)
for i in a:
    print(i)
    print(type(a))
    print(type(i))

a={4,5,6,7,8,9}
for i in a:
    print(i)
    print(type(a))
    print(type(i))
a={"name":"pooja","year":2026,"month":3}
for i in a:
    print(i)
    for i in a.key():
        print(i)
        print(type(a))
        print(type(i))
for i in a.value():
    print(i)
    print(type(a))
    print(type(i))
for i in a.items():
    print(i)
    print(type(a))
    print(type(i))

a="codegnan"
for i in a:
     print(i)
        


a="codegnan"
for i in a:
     print(i,end=" ")
     print(type(a))
     print(type(i))

#realtime        
a=["code","python","course"]
#["CODE","PYTHON","COURSE"]
b=str(a)
print(b.upper())

a=["code","python","course"]
#["CODE","PYTHON","COURSE"]
for i in a:
    print(i.upper(),end=" ")


#while loop
a=10
while a>1:
    print(a)


a=20
while a>1:
    print(a)
    a=a-1

a=20
while a>=1:
    print(a)
    a=a-1

a=20
while a>1:
    a=a-1
    print(a)

a=20
while a>1:
    a=a-1
print(a)

a=15
while a>2:
    print(a)
    a+=1

a=15
while a>=2:
    print(a)
    a-=1

a=3
while a<18:
    print(a)
    a*=1
#voting
while True:
    age=int(input("enter the age"))
    if age>=18:
        print("eligible for vote")
    else:
        print("not eligible for vote")

        
        
