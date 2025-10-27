toDoList = [
    {
        "name":"Daniel",
        "due_date":"30/07/25",
        "status":"pending"
    },
    {
        "name":"David",
        "due_date":"23/07/25",
        "status":"pending"
    },
    {
        "name":"John",
        "due_date":"12/07/25",
        "status":"pending"
    },
    {
        "name":"Michael",
        "due_date":"10/07/25",
        "status":"01/07/25"
    },
    {
        "name":"Michael",
        "due_date":"10/07/25",
        "status":"01/07/25"
    }
]

#to read items from list
def viewListItems():
    index = 1
    print("To Do Items:")
    for item in toDoList:
        print(f'{index}. {item["name"]} - {item["due_date"]} - {item["status"]}')
        index += 1
#viewListItems()


#to add items to the list
def addNewItem(itemName, dueDate, status):
    toDoList.append({"name":itemName, "due_date":dueDate, "status":status})
    print("New item has been added!")

# addNewItem("Metting", "28/07/2025: 4pm", "Pending")
# viewListItems()    


# to delete items from list
def deleteItem(index):
    del toDoList[index]
    print("One item has been deleted from the list")
    
