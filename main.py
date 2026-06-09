x=0
while True:
    user_action = input("Type add, show, edit , complete or exit:")
    user_action = user_action.strip()

    match user_action:

        case add if user_action.startswith("add") is True or user_action.startswith("new") is True:
            todo=list(add)[3:]
            todo=str("".join(todo))+"\n"
            todo=todo.lstrip(" ")
            with open("todos.txt","a+") as obj:
                obj.write(todo)

        case show if user_action.startswith("show") is True:
            with open("todos.txt","r") as obj:
                for i in obj.readlines():
                    row = f"{x + 1}-{i}"                           # fstrings[new]
                    print(row,end="")
                    x = x + 1
                x=0

        case edit if user_action.startswith("edit") is True:
            try:
                for i in edit:
                    if i.isdigit():
                        num=int(i)
                num = num - 1
                new_todo = input("Enter new todo: ")
                with open("todos.txt", "r") as file:
                    todos = file.readlines()
                todos[num] = new_todo + "\n"

                with open("todos.txt", "w") as file:
                    file.writelines(todos)
            except:
                print("Give the no. of the todo you want to edit !")
                continue

        case complete if user_action.startswith("complete") is True:
            try:
                for i in complete:
                    if i.isdigit():
                        num=int(i)
                with open("todos.txt","r") as file:
                    todos=file.readlines()
                i=num-1
                todo_to_be_completed = todos[i]
                todo_to_be_completed = todo_to_be_completed.replace("\n","")
                todos.pop(i)

                with open("todos.txt","w") as file:
                    file.writelines(todos)

                print(f"The todo '{todo_to_be_completed}', has been completed !")
            except:
                print("Give the no. of the todo you want to complete !")
                continue

        case exit if user_action.startswith("exit") is True:
            break

        case _:
            print("Invalid command !?")

print("Bye!")