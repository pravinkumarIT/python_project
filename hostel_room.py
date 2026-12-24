BLOCKS=["A","B","C"]
TYPES=["Single","Double","Triple"]
class Room:
    def __init__(self,no,block,floor,rtype):
        self.no,self.block,self.floor,self.rtype=no,block,floor,rtype
        self.cap,self.students=TYPES.index(rtype)+1,[]
    def free(self):
        return self.cap-len(self.students)
class Student:
    def __init__(self,reg,name,year):
        self.reg,self.name,self.year,self.room=reg,name,year,None
def get_choice(message,options):
    while True:
        value=input(message).strip().title()
        if value in options:
            return value
        print("choose from",options)
def find_room(block,rtype):
    for want in (2,1,0):
        for r in rooms.values():
            if r.free()>0 and (r.block==block)+(r.rtype==rtype)==want:
                return r
def save():
    open("rooms.txt","w").write("".join(f"{r.no}|{r.block}|{r.floor}|{r.rtype}|{r.cap}\n" for r in rooms.values()))
    open("allotment.txt","w").write("".join(f"{s.room.no}|{s.reg}|{s.name}|{s.year}\n" for s in students.values()))
def add(student,room):
    student.room=room
    room.students.append(student)
    students[student.reg]=student
rooms,students={},{}
try:
    for line in open("rooms.txt"):
        no,block,floor,rtype,cap=line.strip().split("|")
        rooms[no]=Room(no,block,floor,rtype)
    for line in open("allotment.txt"):
        no,reg,name,year=line.strip().split("|")
        add(Student(reg,name,year),rooms[no])
except FileNotFoundError:
    pass
while True:
    choice=input("\n1.Add room 2.Allot 3.Vacate 4.Change room 5.Report 6.Search 7.Exit\nChoice: ")
    if choice=="1":
        no=input("Room no: ").upper()
        if no in rooms:
            print("Room already exists")
        else:
            block=get_choice("Block (A/B/C): ",BLOCKS)
            rooms[no]=Room(no,block,input("Floor: "),get_choice("Type (Single/Double/Triple): ",TYPES))
    elif choice in ("2","3","4","6"):
        reg=input("Register no: ").upper()
        if choice=="2" and reg not in students:
            student=Student(reg,input("Name: "),input("Year: "))
            room=find_room(get_choice("Preferred block: ",BLOCKS),get_choice("Preferred type: ",TYPES))
            if room is None:
                print("No free beds")
            else:
                add(student,room)
                print("Allotted room",room.no)
        elif choice=="2":
            print("Student already has room",students[reg].room.no)
        elif reg not in students:
            print("Student not found")
        else:
            s,r=students[reg],students[reg].room
            if choice=="3":
                r.students.remove(s)
                del students[reg]
                print("Vacated")
            elif choice=="4":
                new=input("New room no: ").upper()
                if new not in rooms or rooms[new]==r or rooms[new].free()==0:
                    print("Invalid or full room")
                else:
                    r.students.remove(s)
                    add(s,rooms[new])
                    print("Room changed")
            else:
                print(f"{s.name} ({s.year} year) - Room {r.no}, Block {r.block}, Floor {r.floor} ({r.rtype})")
                print("Roommate:",", ".join(m.name for m in r.students if m!=s) or "None")
    elif choice=="5":
        for block in BLOCKS:
            here=[r for r in rooms.values() if r.block==block]
            total=sum(r.cap for r in here)
            print("\nBlock",block)
            for rtype in TYPES:
                print(rtype,"vacancies:",sum(r.free() for r in here if r.rtype==rtype))
            print(f"Occupancy: {sum(len(r.students) for r in here)/(total or 1)*100:.1f}%")
    elif choice=="7":
        break
    save()
