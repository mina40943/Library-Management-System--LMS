# library-store
**Description**
The library store is a python-based prorgam that helps the library owner to orgainze the processes that happen in the library. It allows the owner to add books, register members, and keep track of borrowed and returned books.




## Features
- Add new books to the library
- Remove books from the library 
- Display all available books 
- Search for books by thier names or authors.
- Register new members.
- Display all registered members.
- Search for members.
- Reomve members.
- Borrow and return books.
- Limit each member to borrowing a maximum of three books.
- Display all members who have borrowed a specific book.
- Save books and members' information using JSOn, so the data is not lost when thr program is closed.



## Technologies Used
- **Python**: Used to build the program and implement its functions.
- **JSON:** Used to store and load books and members" inormation


## How to Run
### Option 1: run directly

- ***Go into the repo releases and download the ".bat" file and then run it, no other files needed***

### Option 2: run in IDE / terminal
1. Make sure Python installed on your computer.
```bash
winget install Python.Python.3.14
```
2. Download or clone the project.
```bash
git clone https://github.com/mina40943/library-store
```
3. Open the project folder in your terminal.
4. Run the follownig command:
```bash
    python main.py
```
5. Enter the password to access the system.
*(dont tell anyone but its "!@#$")*



## Data Storage
The program uses a JSON file (library.json) to store information about books and member. When the program starts, it loads the saved data. Any changes made during the session are saved automatically, allowing the information to remain available when the program is opened again.
