class Node:
    def __init__(self,data):
        self.data=data
        self.addr=None

class Single_linked_list:
    def __init__(self):
        self.head=None

    def insertion_at_last(self,val):
        newNode=Node(val)
        if self.head is None:
            self.head=newNode
        else:
            temp=self.head
            while temp.addr!=None:
                temp=temp.addr
            temp.addr=newNode

    def insertion_at_first(self,val):
        newNode=Node(val)
        if self.head is None:
            self.head=newNode
        else:
            newNode.addr=self.head
            self.head=newNode


    def insertion_at_loc(self,val,loc):
        newNode=Node(val)
        if loc<=0:
            print("Enter the location above 0")
        elif loc==1:
            newNode.addr=self.head
            self.head=newNode
        elif loc == self.length() + 1:
            temp=self.head
            while temp.addr!=None:
                temp=temp.addr
            temp.addr=newNode  
        elif loc > self.length():
            print("Enter the location less than ->",self.length())  
        else:
            temp=self.head
            count=1
            while temp.addr!=None and count < loc-1:
                temp=temp.addr
                count+=1
            newNode.addr=temp.addr
            temp.addr=newNode                         



    def Display(self):
        if self.head is None:
            print("NO data")    
        else:
            temp=self.head
            while temp:
                print(temp.data)
                temp=temp.addr

    def length(self):
        if self.head is None:
            print("NO node's to count ")
        else:
            temp=self.head
            count=0
            while temp:
                count+=1
                temp=temp.addr
            return count    

    def delete_at_last(self):
        if self.head is None:
            print("No node's to remove ")  
        else:
            temp=self.head
            while temp.addr.addr !=None:
                temp=temp.addr
            temp.addr=None      


    def delete_at_first(self):
        if self.head is None:
            print("No node's to remove ")  
        else:
            self.head=self.head.addr

    def delete_at_loc(self,loc):
        if self.head is None:
            print("No node's to remove ")  
        elif loc<=0:
            print("Enter the location above 0")
        elif loc==1:
           self.delete_at_first()
        elif loc == self.length():
           self.delete_at_last()
        elif loc > self.length():
            print("Enter the location less than ->",self.length())  
        else:    
            temp=self.head
            cnt=1
            while temp.addr!=None and cnt < loc -1 :
                temp=temp.addr
            temp.addr=temp.addr.addr



s1=Single_linked_list()   
while True:
    print("-----------Single Linked List Operations--------------")
    print("1.Insertion at Last\n2.Insertion at first\n3.Insertion at location\n4.Display\n5.Length\n6.Delete at Last\n7.Delete at First\n8.Delete at LOcation")  
    opt=int(input("Entert your Option: "))
    match opt:
     case 1:
        val = int(input("Enter the value: "))
        s1.insertion_at_last(val)

     case 2:
        val = int(input("Enter the value: "))
        s1.insertion_at_first(val)

     case 3:
         val = int(input("Enter the value: "))
         loc = int(input("Enter the Location: "))
         s1.insertion_at_loc(val,loc)
     case 4:
         s1.Display()   
     case 5:
         s1.length()  
     case 6:
         s1.delete_at_last()
     case 7:
         s1.delete_at_first()
     case 8:
          loc = int(input("Enter the Location: "))
          s1.delete_at_loc(loc)
     case _:
            print("Invaild Option")  
            exit()   

               

                                                  

