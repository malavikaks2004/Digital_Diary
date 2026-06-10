condition=True

def add_entry():
    n=input("enter your diary entry")
    m=open("diary.txt","a")
    m.write(n+"\n")
    m.close()
def view_entry():
    h=open("diary.txt","r")
    c=h.read()
    print(c)
    h.close()

while condition:
    print("\n")
    print("===================================")
    print("       Digital Diary CLI      ")
    print("===================================")
    print("1.add entry")
    print("2.view entry")
    print("3.exit")
    try:
        choice=int(input("enter your choice:"))
    except ValueError:
        print("invalid input")
        continue
    if choice==1:
        add_entry()
    elif choice==2:
        view_entry()  
    elif choice==3:
        condition=False
    else:
        print("Invalid choice")
   
        

