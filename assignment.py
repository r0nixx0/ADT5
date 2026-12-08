# You can remove 'pass' if you written code in the function
# Each node is a list: [Data, Pointer]. A pointer of -1 means "points to nothing".

# Exercise 1
LinkedList = []
FirstNode = -1
FirstEmpty = 0
# Write code here to fill LinkedList with 6 nodes (see README)


def IsEmpty():
    if FirstNode==-1:
        return True
    else:
        return False
def IsFull():
    if  FirstEmpty==-1:
        return True
    else:
        return False
# Exercise 2
def Traverse():
    answer=[]
    CurrentPointer=FirstNode
    while CurrentPointer!=-1:
        answer.append(LinkedList[CurrentPointer][0])
        CurrentPointer = LinkedList[CurrentPointer][1]
    return answer

# Exercise 3
def Search(Data):
    CurrentPointer=FirstNode
    while CurrentPointer!=-1:
        if LinkedList[CurrentPointer][0]==Data:
            return CurrentPointer
        CurrentPointer=LinkedList[CurrentPointer][1]
    return -1
    pass


def CountNodes():
    Count=0
    CurrentPointer=FirstNode
    while CurrentPointer!=-1:
        Count+=1
        CurrentPointer=LinkedList[CurrentPointer[1]]
    return Count

# Exercise 4
def InsertFront(Data):
    # Write your code here
    pass


# Exercise 5
def InsertEnd(Data):
    # Write your code here
    pass
