a=[1,2,3,4,5,6,7,8,9,0]

print("List : ",a)
print("Length of the List :",len(a))
d=int(input("Enter Element to append :"))
a.append(d)
print(a)
print("Length of the List :",len(a))
b=int(input("Enter index to display : "))

print(a[b])



i=int(input("Enter Index to Insert :"))
c=int(input("Enter Element :"))
a.insert(i,c)
print(a)

b=int(input("Enter index to modify :"))
e=int(input("Enter Element :"))

a[b]=e

print(a)
b=int(input("Enter Element to remove  :"))
a.remove(b)
print(a)
print("Length of the List :",len(a))

b=int(input("Enter index  to pop :"))
a.pop(3)


print(a)
print("Length of the List :",len(a))

a.reverse()
print("List After Reversing ")
print(a)
a.sort()
print("List after sorting")
print(a)

while 1:
    print("Choose one of following options")
    print("1.Insert")
    print("2.Delete")
    print("3.Display")
    print("4.Exit")

    m=int(input("Enter Your Choice : "))

    match m:
        case 1:
            n=int(input("Enter index :"))
            p=int(input("Enter Element :"))
            a.insert(n,p)
        
            print("List After Operation")
            print(a)
        case 2:
             q=int(input("Enter Element index to be Deleted :"))
             a.pop(q)
             print("List After Operation")
             print(a)
        case 3:
         print(a)
        case 4:
            break
        case _:
         print("Option Not Available")
    
    


        
        
        
        
        
        