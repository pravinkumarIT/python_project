# Hostel Room Allotment System

A command-line program in Python for managing hostel rooms and student allotments. It supports adding rooms, allotting rooms by preference, vacating, changing rooms, searching students and viewing block-wise occupancy reports. All data is saved to plain text files, so it is still there the next time you run the program.

## Features

- **Add room**: create a room with a number, block (A/B/C), floor and type (Single/Double/Triple).
- **Allot**: register a student and automatically assign the best available room for their preferred block and room type.
- **Vacate**: remove a student from their room and free the bed.
- **Change room**: move a student to another room that has a free bed.
- **Report**: for each block, shows vacancies by room type and the occupancy percentage.
- **Search**: look up a student by register number to see their room, block, floor, room type and roommates.
- **Persistent storage**: data is saved automatically after every action.

## Requirements

- Python 3.6 or later (uses f-strings)
- No external libraries

## How to Run

```bash
python hostel_room.py
```

The program creates `rooms.txt` and `allotment.txt` in the folder you run it from. Always run it from the same folder, or it will start with empty data.

**First run:** there are no rooms yet, so use option `1` to add rooms before allotting students.

## Menu

```
1.Add room 2.Allot 3.Vacate 4.Change room 5.Report 6.Search 7.Exit
```

| Option | Action | Inputs asked |
|--------|--------|--------------|
| 1 | Add room | Room no, block, floor, type |
| 2 | Allot | Register no, name, year, preferred block, preferred type |
| 3 | Vacate | Register no |
| 4 | Change room | Register no, new room no |
| 5 | Report | None |
| 6 | Search | Register no |
| 7 | Exit | None |

## Room Types and Capacity

| Type | Beds |
|------|------|
| Single | 1 |
| Double | 2 |
| Triple | 3 |

## How Allotment Works

When you allot a student, the program looks for a room with a free bed in this order:

1. Same block **and** same room type as preferred
2. Same block **or** same room type
3. Any room with a free bed

If no room has a free bed, it prints `No free beds`.

## Input Handling

- Room numbers and register numbers are converted to uppercase, so `a101` and `A101` are the same.
- Block and type are case-insensitive (`single` becomes `Single`). Invalid values are asked again until valid.
- A student who already has a room cannot be allotted a second one.
- A room number that already exists cannot be added again.
- Room changes are rejected if the new room does not exist, is the same room, or is full.

## Data Files

Both files use `|` as the separator, one record per line.

**rooms.txt**
```
RoomNo|Block|Floor|Type|Capacity
```

**allotment.txt**
```
RoomNo|RegisterNo|Name|Year
```

Example:
```
A101|A|1|Double|2
A101|2026UIT1020|Pravin|1
```

Avoid using the `|` character in names, since it would break the file format.

## Project Structure

```
.
├── hostel_room.py    # the program
├── rooms.txt         # created automatically
└── allotment.txt     # created automatically
```

## Code Overview

| Part | Purpose |
|------|---------|
| `Room` class | Stores room details, capacity and the list of students; `free()` returns the vacant beds |
| `Student` class | Stores register no, name, year and the assigned room |
| `get_choice()` | Repeats a prompt until the input is one of the valid options |
| `find_room()` | Picks the best free room using the preference order above |
| `add()` | Links a student and a room |
| `save()` | Writes all rooms and allotments to the text files |

## Known Limitations

- Rooms cannot be deleted or edited once added.
- `allotment.txt` depends on `rooms.txt`. If a room is removed from `rooms.txt` by hand, loading will fail.
- Floor and year are stored as plain text and are not validated.
- There is no login, so anyone who runs the program can change the data.

## Possible Improvements

- Validate floor and year as numbers
- Add an option to list all students
- Use a database (such as SQLite) or JSON instead of text files
- Add a menu option to remove or edit rooms
