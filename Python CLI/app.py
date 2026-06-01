import sys
import json

# Try to load the data from file using context manager
data = []
try:
    with open("data.json", "r") as f:
        data = json.load(f)
except:
    # If the file does not exist, start with an empty list
    pass

# Check the command line arguments
print(sys.argv)
if len(sys.argv) > 1:
    cmd = sys.argv[1]
else:
    cmd = ""

if cmd == "add":
    # Ask for inputs one by one
    student_id = int(input("Enter ID: "))
    name = input("Enter Name: ")
    score = float(input("Enter Score: "))
    age = int(input("Enter Age: "))
    
    # Create the student dictionary
    new_student = {
        "id": student_id,
        "name": name,
        "average_score": score,
        "age": age
    }
    
    # Add to list and save using context manager
    data.append(new_student)
    with open("data.json", "w") as f:
        json.dump(data, f, indent=2)
    print("Data is Added")

elif cmd == "list":
    # Loop and print each student
    for s in data:
        print("ID:", s["id"], "Name:", s["name"], "Score:", s["average_score"], "Age:", s["age"])

elif cmd == "update":
    uid = int(input("Enter ID to update: "))
    # Find student and update
    for s in data:
        if s["id"] == uid:
            # Ask for new name
            new_name = input("New Name (" + s["name"] + "): ")
            if new_name != "":
                s["name"] = new_name
                
            # Ask for new score
            new_score = input("New Score (" + str(s["average_score"]) + "): ")
            if new_score != "":
                s["average_score"] = float(new_score)
                
            # Ask for new age
            new_age = input("New Age (" + str(s["age"]) + "): ")
            if new_age != "":
                s["age"] = int(new_age)
                
            # Save data with context manager
            with open("data.json", "w") as f:
                json.dump(data, f, indent=2)
            print("Data is Updated.")

elif cmd == "delete":
    uid = int(input("Enter ID to delete: "))
    # Find the student and remove it
    for s in data:
        if s["id"] == uid:
            data.remove(s)
            
            # Save data with context manager
            with open("data.json", "w") as f:
                json.dump(data, f, indent=2)
            print("Deleted.")
            break

else:
    print("Usage: python app.py [add | list | update | delete]")
