# # Exercise 1
# Queue = []
# HeadPointer = -1
# TailPointer = -1
# NumberItems = 0
# for x in range (5):
#     Queue.append(-1)
#
# def IsEmpty():
#     global NumberItems
#     if NumberItems == 0:
#         return True
#     else:
#         return False
#
# def IsFull():
#     global NumberItems
#     if NumberItems==5:
#         return True
#     else:
#         return False
from tkinter.constants import NUMERIC

# # Exercise 2
# Queue = []
# HeadPointer = -1
# TailPointer = -1
# NumberItems = 0
# for x in range (5):
#     Queue.append(-1)
#
# def Enqueue(Data):
#     global NumberItems,HeadPointer,TailPointer,Queue
#     if NumberItems==5:
#         return False
#     if NumberItems==0:
#         HeadPointer=0
#         TailPointer=0
#     else:
#         TailPointer += 1
#         if TailPointer==5:
#             TailPointer=0
#     Queue[TailPointer] = Data
#     NumberItems += 1
#     return True
#
# def Dequeue():
#     global Queue, HeadPointer, TailPointer,NumberItems
#     if NumberItems == 0:
#         return -1
#     item = Queue[HeadPointer]
#     HeadPointer += 1
#     if HeadPointer == 5:
#         HeadPointer = 0
#     NumberItems -= 1
#     if NumberItems == 0:
#         HeadPointer = -1
#         HeadPointer = -1
#     return item

# # Exercise 3
# def Dequeue():
#     global Queue, HeadPointer, TailPointer, NumberItems
#     if NumberItems == 0:
#         return -1
#     Item = Queue[HeadPointer]
#     HeadPointer = HeadPointer + 1
#     if HeadPointer == 5:
#         HeadPointer = 0
#     NumberItems = NumberItems - 1
#     if NumberItems == 0:
#         HeadPointer = -1
#         TailPointer = -1
#     return Item

# Exercise 4
def Peek():
    global Queue, HeadPointer, NumberItems
    if NumberItems == 0:
        return -1
    return Queue[HeadPointer]

def ShowQueue():
    global Queue, HeadPointer, NumberItems
    if NumberItems == 0:
        return ""
    Result = ""
    Index = HeadPointer
    for i in range(NumberItems):
        Result = Result + str(Queue[Index])
        if i < NumberItems - 1:
            Result = Result + " "
        Index = Index + 1
        if Index == 5:
            Index = 0
    return Result

for x in [10, 20, 30, 40, 50]:
    Enqueue(x)
Dequeue()
Dequeue()
Enqueue(60)
print(Peek())
print(ShowQueue())

for x in [10, 20, 30, 40, 50]:
    Enqueue(x)
Dequeue()
Dequeue()
Enqueue(60)
print(Peek())
print(ShowQueue())


# Exercise 5
def Playlist(Songs, Plays):
    # Write your code here
    pass
