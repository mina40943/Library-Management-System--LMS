import json
# asking the user to enter a passwrod
#strip() removes teh extra space from tboth sides of the text
password = input("what is the password? ").strip()
#checking whether the entered password is correct or not 
if password == "!@#$":
    pass
else:
    #display a message then closing the program
    print("wrong password. get away from the system you pig. ")
    exit()
print()
#displaying the main menu
print("1. Add a book")
print("2. remove a book")
print("3. show all books")
print("4. search for a book")
print("5. register a member")
print ("6. show all members")
print ("7. borrow a book")
print ("8. return a book")
print ("9. search a member")
print ("10. remove a member")
print ("11. display the borrowers of one book")
print("Any thing else. Exit")
#json: trying to open a file that have previously saved data in it.
try:
    # r means reading mod.
    with open ("library.json","r")as file:
        #read the json data and convert it into a python dictionary.
        data = json.load(file)
        #retrive the books and members from the dictionasy.
        books = data["books"]
        members = data["members"]
except FileNotFoundError:
    #if the file doesnot exist, start with empty list.
    books = []
    members = []
#creating empty dictionaries.
book  = {}

member={}
#this function saves the current books and members.
def save_data():
    #store both books and members.
    #also storing the lists inside one dictionary.
    data = {
        "books":books,
        "members":members
    }
    # open the json fie in writing mode.
    # w replaces the previous content.
    with open("library.json","w")as file:
        # convert the python dictionasy into json and save it.
        # indent = 4 makes the fild easier to read.
        json.dump(data, file ,indent =4)

def main():
    #the main functoin controls the program.
    # keep siplaying the options until teh user choose to exit.

    while True:
        #asking the user to select an option.
        option = input("what do you want? ")
        if option == "1":
            # first option isadding a new book.
            add_books()
        elif option == "2":
        #second option is removing an existing book.
            remove_book()
        elif option == "3":
            #check whether the books list contains any books.
            #Third option displaying all the books.
            if books:
                for book in books:
                    #going through every book in the list.
                    print ("name:",book["name"], "author:",book["author"],"year published:",book["year"],"books avalabile:",book["availability"])
            else:
                print ("there are no books.")
        elif option == "4":
            #fourht option is searching for a specific book.
            search_book()
        elif option == "5":
            #registeing a new member.
            add_members()
        elif option =="6":
            # display all the registerd members.
            for member in members:
                #going through every memberin the members list.
                print ("member name:",member["mname"] ,"member age :",member["age"] , "member job:", member["job"], " browed books: ", member["broowed books"])
        elif option == "7":
            # borrowing a book.
            borrow_book()
        elif option == "8":
            # returning a book .
            return_book()
        elif option == "9":
            # searching for a member.
            Name = input(" what is the name of the member")
            # assuming the member doesnot exist.
            found = False
            for member in members:
                #compare each member's name with the entered name.
                if member["mname"]== Name:
                    # displaying all member information.
                    print ("member name:",member["mname"] ,"member age :",member["age"] , "member job:", member["job"], " browed books: ", member["broowed books"])
                    # the member has been found.
                    found = True
                    break
            if not found:
                # if no matching member was found, display a message.
                print ("there no such a member")
        elif option == "10":
            # removing a member.
            #asking for the name of the member.
            Name = input("what is the name of the member you want to delete? ")
            #tracking wether the member exists.
            found = False
            #search for all the members.
            for member in members:
                if member["mname"] == Name:
                    found = True
                    # a member can only be deleted if they have no borrowed books.
                    if len(member["broowed books"]) == 0:
                        members.remove(member)
                        #removing the memeber of the list.
                        #json save the updated members list.
                        save_data()
                        print ("The member was deleted succefuly.")
                    else:
                        print("This member has browed books you canot delete the member until the returning of the books.")
            if found == False:
                #display a message if the member doesnot exist.

                print ("There are no such a member.")
        elif option == "11":
            #display the borrowrs of a specific book 
            one_book_borrowers()
            
        else:
            # if the user enters anything else exit the loop.
            break
#this functoin adds new book to the library.
def add_books():
    #ask for the book name.
    name = input (" what is the name of the book? ")
    #checking wether the book already exists.
    for book in books:
        if book["name"] == name:
            print (" that book already exist.")    
            return
    #creating a dictionary containing the book's information.
    book = {"name":name
            ,"author":input("who is te author? ")
            ,"year": 0
            ,"availability":0}
    
    #keep asking for the publication year until vaild input is entered.
    while True:
        try:
            year = int(input (" when was the book published? "))
            #cheking wether the year is positive and not greater than 2026
            if 0 < year <= 2026:
             
                 break
            else:
                print ("this is imposible")
            #handling cases where the user enters somthing that is not a number.
        except ValueError:
            print ("please type a number. ")
    #store the valid publication year.
    book["year"] = year
    #asking for available copies.
    while True:
        try:
            availability = int(input("How much books are there? "))
            #the number of the books must be positive.
            if 0 < availability:
                break
            else:
                print("This is imposile. ")
        except ValueError:
            print ("Please enter a number. ")
    #srote the number of books available.
    book["availability"] = availability

    #Add the book dictionary to the books list.
    books.append(book)
    #json saves the updated books list.
    save_data()
    for book in books:
        #displaying all the books after adding a new one.
        print ( "name=",book["name"], "author=", book["author"], "year_pulished=",book ["year"],"books avalabile=",book ["availability"] )
#this function removes a book from the library.
def remove_book():
    #ask for the name of the book the user want to remove/
    name = input("what is the name of the book you want to delete? ")
    #searching for the name of the book 
    for book in books:
        if book["name"] == name:
            for member in members:
                #cheknig whether any members has borrowed this book.
                if book["name"] in member["broowed books"]:
                    print ("You can not delete this book until the borrowers return the same book")
                    return
            books.remove(book)
            #removing the book if no one has borrowed it.
            save_data()
            #json save the updated book list.
            print ("book", name ,"removed succesfully")
            return
    #this message appear if the was not found.
    print ("that book doesnot exist")
    #this function searches for a book by its name or author
def search_book():
    print ("you want to search it by what?")
    print ("1. name")
    print ("2.author")
    #asking the user which saearch method they want.
    answer = input("")
    
    if answer == "1":
        #seaching by the book name.
        name1 = input ("what is the name of the book? ")
        for book in books:
            if book["name"]== name1:
                #displaying the matching book
                print ("name=", book ["name"],"author=", book ["author"],"year_published",book ["year"],"books avalabile=", book["availability"])
                return
        print ("this book doesnot exist")

    elif answer == "2":
        #seach by the book's author.
        found = False
        #track wether any book bythis author is found.
        author1 = input("what is the name of the author? ")
        #check every book because an authore may have more thana one book.
        for book in books: 
            if book["author"] == author1:
                print ("name=", book["name"],"author=",book ["author"],"year_published",book["year"],"books avalabile=", book["availability"])
                found = True       
        if found == False:
            #display a message if no books by this author exist.        
            print ("This book doesnot exist.")
#this function registers a new member.
def add_members():
    #asking for the member's name.

    mname = input("what is the name of the member?")
    #check wether the member is already registered
    for member in members :
        if member["mname"] == mname:
            print ("that member already exist")
            return
    #creating a dictionary containing the member's information.
    member = {"mname" : mname
               ,"age": 0
               ,"job":input ("what is the jop of the member?")
               , "broowed books":[]}
    #keep asking for the age until a vaild number if entered.
    while True:
        try:
            age = int(input("What is the age of the member? "))
            #check the age is between 1 and 100.
            if 0 < age <= 100:
                break
            else:
                print("please enter a vaild age. ")
        except ValueError:
            print ("Please enter a number. ")
    #sroring the vaild age.
    member["age"]= age
    #adding the memberdictionary to members list.
    members.append(member)
    #json update the new members list.
    save_data()
#this function allows a member to borrow a book.
def borrow_book():
    #asking for the book's name and the borrower's name.

    bookk = input("what is the name of the book you want to borrow?")
    borrower = input("whowant to borrow the book? ")
    #searching for the member.
    for member in members:
        if member["mname"] == borrower:
            #search for the requested book.
    
            for book in books:
                if book["name"]== bookk:
                    #prevent the same member from borrowing the same book twice.
                    if bookk in member["broowed books"]:
                        print ("The customer alredy borrowed this book. ")
                        return
                    if len(member["broowed books"]) ==3:
                        print ("You cannot boorow more books. please return some of your books.")
                        return
                    #checking wether the at least one copy is avalible
                    if book["availability"] > 0:
                        #derease the available copies by one.
                        book["availability"] = book["availability"] - 1
                        #add the book's name the the member's borrowed books.
                        member["broowed books"].append(bookk)
                        #json save the updated book and memeber inforamtion.
                        save_data()
                        print("you just borrowed ",book["name"])
                        return
                    else:
                        print ("there are no books now wait until someone return the same book. ")
                        return
            
            print("That book desnot exist")
            return
            #the member exists but the requested book does not.
    print("there are no members that have this name")
    #display a message if the member does not exist.

    return ("there are no members that have this name. ")
#this functoin allows a member to return a borrowed book.
def return_book():
    #assking the member's name.
    name_member = input("Who whant to return a book? ")
    for member in members:
        #seach for the member.
        if member["mname"] == name_member:
            #asking for the name of the returned book.
            returned_book = input("What is the name of the book the member want to return.")
            #check wether the member has borrowed this book.
            if returned_book in member["broowed books"]:
                #remove the book from the members aborrowed books.
                member["broowed books"].remove(returned_book)
                for book in books:
                    #find the book in the library.
                    if book["name"] == returned_book:

                        #increase the available copies by one.
                        book["availability"] = book["availability"]+1
                        #json saves the updated information.
                        save_data()
                        print ("You returned the book succesfully.")
                        return
            else: 
                print("The member didnot borrow this book. ")
                return
    #display a message if the member does not exist.
    print("This member doesnot exist. ")
    return
#this function displays all memers who currently borrowed a specific book.
def one_book_borrowers():
    #ask for  the name of the book.
    book2 = input("what is the name of the book you want to search? ")
    #track wether the book exists.
    book_found=False
    #track wether any member borrowed the book.
    member_found =False
    #search for the book.
    for book in books:
        if book["name"]== book2:
            
            book_found =True
            #check every member's books.
            for member in members:
                if book["name"] in member["broowed books"]:
                    #display the borrower's name.
                    print (member["mname"], " borrowed", book["name"])
                    member_found = True
    #if te book does not exist, display a message.
    if book_found == False:
        print("This book doesnot exist. ")

        return
    #if the book exists but nobody has borrowed it, display a message.
    if member_found == False:
        print ("No member has ever borrowed this book. ")
        return
    


            


#start the prorgam by calling the main function.

main()

