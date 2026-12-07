tasks = []
while True:
    print("1.Add a Task\n2.Remove a Task\n3.Mark as Done Task\n4.View All task\n5.Exit")
    choice = int(input("Enter the Choice:"))
    if choice == 1:
        task =input("enter the task")
        tasks.append({"name":task,"done":False}) 
        print("task is added sucessfully")
    elif choice == 2:
        task =input("enter the task")
        found = False
        for t in tasks:
            if t["name"] ==task:
                tasks.remove(t)
                found = True
                print("task is removed sucessfully")
        if not found:
            print("task not found")
    elif choice == 3:
        task =input("Enter the Task")
        found = False
        for t in tasks:
            if t["name"] == task:
                t["done"] = True
                found = True
                print("task is marked as done") 
        if not found:
            print("task not found")
    elif choice == 4:
        for t in tasks:
            if t["done"]:
                print(f"{t['name']}--DONE")
            else:
                print(f"{t['name']}--PENDING")
    elif choice == 5:
        break
    else:
        print("Invalid Choice")
text = input("Enter a string: ").upper()
l = text.split()
freq = {}
for word in l:
    freq[word] = freq.get(word,0) +1
print("Unique Words in the String are:")
for word in freq:
    if freq[word] ==1:
        print(word)
