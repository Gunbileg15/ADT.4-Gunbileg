# Exercise 1
Queue = [-1, -1, -1, -1, -1]
HeadPointer = -1
TailPointer = -1
NumberItems = 0
def IsEmpty():
    global NumberItems
    return NumberItems == 0

def IsFull():
    global NumberItems
    return NumberItems == 5


# Exercise 2
def Enqueue(Data):
    global Queue, HeadPointer, TailPointer, NumberItems
    if IsFull():
        return False
    if IsEmpty():
        HeadPointer = 0
        TailPointer = 0
    else:
        TailPointer = TailPointer + 1
        if TailPointer == 5:
            TailPointer = 0
    Queue[TailPointer] = Data
    NumberItems = NumberItems + 1
    return True


# Exercise 3
def Dequeue():
    global Queue, HeadPointer, TailPointer, NumberItems
    if IsEmpty():
        return -1
    Data = Queue[HeadPointer]
    Queue[HeadPointer] = -1
    HeadPointer = HeadPointer + 1
    if HeadPointer == 5:
        HeadPointer = 0
    NumberItems = NumberItems - 1
    if NumberItems == 0:
        HeadPointer = -1
        TailPointer = -1
    return Data


# Exercise 4
def Peek():
    global Queue, HeadPointer, NumberItems
    if IsEmpty():
        return -1
    return Queue[HeadPointer]

def ShowQueue():
    global Queue, HeadPointer, NumberItems
    if IsEmpty():
        return ""
    Result = ""
    Index = HeadPointer
    for i in range(NumberItems):
        if Result != "":
            Result = Result + " "
        Result = Result + str(Queue[Index])
        Index = Index + 1
        if Index == 5:
            Index = 0
    return Result


# Exercise 5
def Playlist(Songs, Plays):
    global Queue, HeadPointer, TailPointer, NumberItems
    Queue = [-1, -1, -1, -1, -1]
    HeadPointer = -1
    TailPointer = -1
    NumberItems = 0
    for Song in Songs:
        Enqueue(Song)
    PlayedSongs = []
    for i in range(Plays):
        Song = Dequeue()
        if Song == -1:
            break
        PlayedSongs.append(Song)
        Enqueue(Song)
    return PlayedSongs
