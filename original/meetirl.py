import csv
from datetime import date
#the main lists
friends = []
groups = []
meetups = []
#starting counter for Ids
next_friend_id = 1
next_group_id = 1
next_meetup_id = 1

def welcome_screen():
    # Welcome screen
    print("\n===================================")
    print("          WELCOME TO MEET IRL")
    print("===================================")

    # Explain what the program does
    print("A Program for Organising Meetups")
    print("with your friends and groups.")

    print("\nYou can use this program to:")
    print(" Add and manage friends")
    print(" Create and manage groups")
    print(" Organise meetups")
    print(" View your upcoming plans")

    print("\n===================================")

    # Makes te user wait before continuing
    input("Press ENTER to continue...")

# Input validation for all program
#checks if the user has entered something
def no_empty_input(message):
    while True:
        answer = input(message).strip()

        # checking if answer is empty
        if answer == "":
            print("Error: This input cannot be empty.")
        else:
            return answer


# Input validation for numbers
#checks if the user has entered a valid number
def number_check(message):
    while True:
        try:
            number = int(input(message))

            # checks that number is bigger than 0
            if number <= 0:
                print("Error: Enter a number greater than 0.")
            else:
                return number

        except ValueError:
            print("Error: Please enter a valid number.")


# Checks that the user enters a valid date
def get_valid_date(message):
    while True:
        try:
            date_text = input(message)

            # Convert the entered text into a date
            meetup_date = date.fromisoformat(date_text)

            # Check that the date is not in the past
            if meetup_date < date.today():
                print("Error: The meetup date cannot be in the past.")
            else:
                return date_text

        except ValueError:
            print("Error: Enter the date as YYYY-MM-DD.")


# Checks that the user enters a valid time
def get_valid_time(message):
    while True:
        try:
            time_text = input(message)

            # Check that the time follows the HH:MM format
            hour, minute = map(int, time_text.split(":"))

            if 0 <= hour <= 23 and 0 <= minute <= 59:
                return time_text
            else:
                print("Error: Enter a valid time between 00:00 and 23:59.")

        except ValueError:
            print("Error: Enter the time in HH:MM format.")

# Finds a friend using their ID
def find_friend(friend_id):
    for friend in friends:
        if friend["id"] == friend_id:
            return friend

    return None


# Finds a group using its ID
def find_group(group_id):
    for group in groups:
        if group["id"] == group_id:
            return group

    return None


# Finds a meetup using its ID
def find_meetup(meetup_id):
    for meetup in meetups:
        if meetup["id"] == meetup_id:
            return meetup

    return None


# Saves all the program's data into CSV files
def save_data():

    # Save friends into friends.csv
    with open("friends.csv", "w", newline="") as file:
        writer = csv.writer(file)

        # Write the column headings
        writer.writerow(["id", "name"])

        # Write each friend's information
        for friend in friends:
            writer.writerow([friend["id"], friend["name"]])

    # Save groups into groups.csv
    with open("groups.csv", "w", newline="") as file:
        writer = csv.writer(file)

        # Write the column headings
        writer.writerow(["id", "name", "members"])

        # Write each group's information
        for group in groups:
            members = ";".join(map(str, group["members"]))
            writer.writerow([group["id"], group["name"], members])

    # Save meetups into meetups.csv
    with open("meetups.csv", "w", newline="") as file:
        writer = csv.writer(file)

        # Write the column headings
        writer.writerow(["id", "title", "date", "time", "location", "participants"])

        # Write each meetup's information
        for meetup in meetups:
            participants = ";".join(
                participant["type"] + ":" + str(participant["id"])
                for participant in meetup["participants"]
            )

            writer.writerow([
                meetup["id"],
                meetup["title"],
                meetup["date"],
                meetup["time"],
                meetup["location"],
                participants
            ])

    print("Data saved successfully!")


# Loads saved information from CSV files
def load_data():

    global next_friend_id, next_group_id, next_meetup_id

    # Load friends from friends.csv
    try:
        with open("friends.csv", "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                friends.append({
                    "id": int(row["id"]),
                    "name": row["name"]
                })

    except FileNotFoundError:
        print("Friends file not found. Starting with an empty list.")

    # Load groups from groups.csv
    try:
        with open("groups.csv", "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                members = []

                if row["members"]:
                    members = [
                        int(member_id)
                        for member_id in row["members"].split(";")
                    ]

                groups.append({
                    "id": int(row["id"]),
                    "name": row["name"],
                    "members": members
                })

    except FileNotFoundError:
        print("Groups file not found. Starting with an empty list.")

    # Load meetups from meetups.csv
    try:
        with open("meetups.csv", "r", newline="") as file:
            reader = csv.DictReader(file)

            for row in reader:
                participants = []

                if row["participants"]:
                    for participant in row["participants"].split(";"):
                        participant_type, participant_id = participant.split(":")

                        participants.append({
                            "type": participant_type,
                            "id": int(participant_id)
                        })

                meetups.append({
                    "id": int(row["id"]),
                    "title": row["title"],
                    "date": row["date"],
                    "time": row["time"],
                    "location": row["location"],
                    "participants": participants
                })

    except FileNotFoundError:
        print("Meetups file not found. Starting with an empty list.")

    # Set the next IDs to avoid reusing existing IDs
    if friends:
        next_friend_id = max(friend["id"] for friend in friends) + 1

    if groups:
        next_group_id = max(group["id"] for group in groups) + 1

    if meetups:
        next_meetup_id = max(meetup["id"] for meetup in meetups) + 1

    print("Data loaded successfully!")

# Adds a new friend to the friends list
def add_friend():

    global next_friend_id

    print("\n========== ADD A FRIEND ==========")

    # Ask the user to enter the friend's name
    name = no_empty_input("Enter your friend's name: ")

    # Create a dictionary to store the friend's information
    friend = {
        "id": next_friend_id,
        "name": name
    }

    # Add the friend to the friends list
    friends.append(friend)

    # Increase the ID for the next friend
    next_friend_id += 1

    # Save the updated information
    save_data()

    # confirmation message
    print(f"\n{name} has been added successfully!")
    print(f"Friend ID: {friend['id']}")
    # Adds a new friend to the friends list

# Displays all saved friends
def view_friends():

    print("\n========== YOUR FRIENDS ==========")

    # Check if the friends list is empty
    if not friends:
        print("You have not added any friends yet.")

    else:
        # Display each friend in the list
        for friend in friends:
            print(f"ID: {friend['id']} | Name: {friend['name']}")

    # Wait for the user before returning
    input("\nPress ENTER to return...")
#create a new group

def create_group():
    global next_group_id

    
def create_group():
    global next_group_id

    print("\n========== CREATE A GROUP ==========")

    name = no_empty_input("Enter the group name: ")

    members = []

    if len(friends) == 0:
        print("You have no friends added yet.")
        print("Add friends first using option 1.")

    else:
        print("\nAvailable friends:")

        for friend in friends:
            print(f"ID: {friend['id']} | Name: {friend['name']}")

        print("\nEnter the ID of each friend you want to add.")
        print("Type DONE when you have finished.")

        while True:
            choice = input("\nFriend ID or DONE: ").strip()

            if choice.lower() == "done":
                break

            if not choice.isdigit() or int(choice) <= 0:
                print("Please enter a valid friend ID.")
                continue

            friend_id = int(choice)
            friend = find_friend(friend_id)

            if friend is None:
                print("Friend not found. Try again.")

            elif friend_id in members:
                print("This friend is already in the group.")

            else:
                members.append(friend_id)
                print(f"{friend['name']} added successfully!")

    group = {
        "id": next_group_id,
        "name": name,
        "members": members
    }

    groups.append(group)
    next_group_id += 1

    save_data()

    print(f"\nGroup '{name}' created successfully!")
    print(f"Members added: {len(members)}")


#display all groups
def view_groups():
    print("\n========== YOUR GROUPS ==========")

    if not groups:
        print("You have not created any groups yet.")

    else:
        # Go through every group
        for group in groups:

            print(f"\nGroup ID: {group['id']}")
            print(f"Group Name: {group['name']}")
            print("Members:")

            # Check if the group has any members
            if not group["members"]:
                print("No members yet.")

            else:
                # Find and display each member
                for member_id in group["members"]:
                    friend = find_friend(member_id)

                    if friend:
                        print(f"- {friend['name']}")

    # Pause before returning
    input("\nPress ENTER to return...")

# Adds an existing friend to a group
def add_friend_to_group():

    print("\n========== ADD FRIEND TO GROUP ==========")

    # Check that friends and groups exist
    if not friends:
        print("You need to add friends first.")
        return

    if not groups:
        print("You need to create a group first.")
        return

    # Display all groups
    print("\nAvailable groups:")

    for group in groups:
        print(f"ID: {group['id']} | Name: {group['name']}")

    # Ask which group the user wants
    group_id = number_check("Enter the group ID: ")

    group = find_group(group_id)

    if group is None:
        print("Error: Group not found.")
        return

    # Display all friends
    print("\nAvailable friends:")

    for friend in friends:
        print(f"ID: {friend['id']} | Name: {friend['name']}")

    # Ask which friend to add
    friend_id = number_check("Enter the friend ID: ")

    friend = find_friend(friend_id)

    if friend is None:
        print("Error: Friend not found.")
        return

    # Check if the friend is already in the group
    if friend_id in group["members"]:
        print("This friend is already in the group.")
        return

    # Add the friend's ID to the group's members list
    group["members"].append(friend_id)

    # Save the updated group
    save_data()

    print(f"{friend['name']} has been added to {group['name']}!")

# Removes a friend from an existing group
def remove_friend_from_group():

    print("\n========== REMOVE FRIEND FROM GROUP ==========")

    if not groups:
        print("There are no groups available.")
        return

    # Display all groups
    for group in groups:
        print(f"ID: {group['id']} | Name: {group['name']}")

    group_id = number_check("Enter the group ID: ")
    group = find_group(group_id)

    if group is None:
        print("Group not found.")
        return

    # Check whether the group has members
    if not group["members"]:
        print("This group has no members.")
        return

    # Display the group's members
    print("\nGroup members:")

    for member_id in group["members"]:
        friend = find_friend(member_id)

        if friend:
            print(f"ID: {friend['id']} | Name: {friend['name']}")

    # Ask which friend to remove
    friend_id = number_check("Enter the friend ID to remove: ")

    if friend_id not in group["members"]:
        print("This friend is not in the group.")
        return

    # Remove the friend from the group
    group["members"].remove(friend_id)

    # Save the changes
    save_data()

    print("Friend removed from the group successfully!")

# Allows the user to select meetup participants
def get_meetup_participants():

    participants = []

    print("\n========== SELECT PARTICIPANTS ==========")
    print("You can add individual friends or entire groups.")
    print("Type DONE when you have finished selecting.")

    while True:

        # Ask what type of participant to add
        choice = input("\nAdd FRIEND, GROUP or DONE: ").strip().lower()

        if choice == "done":

            if not participants:
                print("Please select at least one participant.")
            else:
                return participants

        elif choice == "friend":

            # Display available friends
            for friend in friends:
                print(f"ID: {friend['id']} | Name: {friend['name']}")

            friend_id = number_check("Enter the friend ID: ")
            friend = find_friend(friend_id)

            if friend is None:
                print("Friend not found.")

            else:
                participant = {"type": "friend", "id": friend_id}

                if participant in participants:
                    print("This friend has already been selected.")
                else:
                    participants.append(participant)
                    print(f"{friend['name']} added successfully.")

        elif choice == "group":

            # Display available groups
            for group in groups:
                print(f"ID: {group['id']} | Name: {group['name']}")

            group_id = number_check("Enter the group ID: ")
            group = find_group(group_id)

            if group is None:
                print("Group not found.")

            else:
                participant = {"type": "group", "id": group_id}

                if participant in participants:
                    print("This group has already been selected.")
                else:
                    participants.append(participant)
                    print(f"{group['name']} added successfully.")

        else:
            print("Invalid choice. Enter FRIEND, GROUP or DONE.")

# Creates and saves a new meetup
def organize_meetup():

    global next_meetup_id

    print("\n========== ORGANISE A MEETUP ==========")

    # Check that friends or groups exist
    if not friends and not groups:
        print("You need to add friends or create groups first.")
        return

    # Collect meetup information
    title = no_empty_input("Enter the meetup title: ")

    meetup_date = get_valid_date("Enter the date (YYYY-MM-DD): ")

    meetup_time = get_valid_time("Enter the time (HH:MM): ")

    location = no_empty_input("Enter the meetup location: ")

    # Select the participants
    participants = get_meetup_participants()

    # Create a dictionary containing the meetup details
    meetup = {
        "id": next_meetup_id,
        "title": title,
        "date": meetup_date,
        "time": meetup_time,
        "location": location,
        "participants": participants
    }

    # Add the meetup to the meetups list
    meetups.append(meetup)

    # Increase the next meetup ID
    next_meetup_id += 1

    # Save the updated information
    save_data()

    print("\nMeetup organised successfully!")
    print(f"Meetup ID: {meetup['id']}")

# Displays all upcoming meetups
def view_meetups():

    print("\n========== UPCOMING MEETUPS ==========")

    # Check whether any meetups exist
    if not meetups:
        print("You have not organised any meetups yet.")

    else:
        upcoming_found = False

        # Go through every saved meetup
        for meetup in meetups:

            # Convert the meetup date into a date object
            meetup_date = date.fromisoformat(meetup["date"])

            # Check whether the meetup is today or in the future
            if meetup_date >= date.today():

                upcoming_found = True

                print("\n-----------------------------------")
                print(f"Meetup ID: {meetup['id']}")
                print(f"Title: {meetup['title']}")
                print(f"Date: {meetup['date']}")
                print(f"Time: {meetup['time']}")
                print(f"Location: {meetup['location']}")

                print("Participants:")

                # Display each participant
                for participant in meetup["participants"]:

                    if participant["type"] == "friend":
                        friend = find_friend(participant["id"])

                        if friend:
                            print(f"- {friend['name']}")

                    elif participant["type"] == "group":
                        group = find_group(participant["id"])

                        if group:
                            print(f"- Group: {group['name']}")

        # Check whether any upcoming meetups were found
        if not upcoming_found:
            print("There are no upcoming meetups.")

    # Pause before returning
    input("\nPress ENTER to return...")

# Updates an existing friend's name
def update_friend():

    print("\n========== UPDATE FRIEND ==========")

    if not friends:
        print("There are no friends to update.")
        return

    # Display all friends
    for friend in friends:
        print(f"ID: {friend['id']} | Name: {friend['name']}")

    # Ask which friend to update
    friend_id = number_check("Enter the friend ID: ")
    friend = find_friend(friend_id)

    if friend is None:
        print("Friend not found.")
        return

    # Ask for the new name
    new_name = no_empty_input("Enter the new name: ")

    # Update the friend's name
    friend["name"] = new_name

    # Save the changes
    save_data()

    print("Friend updated successfully!")

# Updates an existing group's name
def update_group():

    print("\n========== UPDATE GROUP ==========")

    if not groups:
        print("There are no groups to update.")
        return

    # Display all groups
    for group in groups:
        print(f"ID: {group['id']} | Name: {group['name']}")

    # Ask which group to update
    group_id = number_check("Enter the group ID: ")
    group = find_group(group_id)

    if group is None:
        print("Group not found.")
        return

    # Ask for the new group name
    new_name = no_empty_input("Enter the new group name: ")

    # Update the group name
    group["name"] = new_name

    # Save the changes
    save_data()

    print("Group updated successfully!")

# Updates an existing meetup
def update_meetup():

    print("\n========== UPDATE MEETUP ==========")

    if not meetups:
        print("There are no meetups to update.")
        return

    # Display all meetups
    for meetup in meetups:
        print(f"ID: {meetup['id']} | Title: {meetup['title']}")

    # Ask which meetup to update
    meetup_id = number_check("Enter the meetup ID: ")
    meetup = find_meetup(meetup_id)

    if meetup is None:
        print("Meetup not found.")
        return

    # Display the update options
    print("\nWhat would you like to update?")
    print("1. Title")
    print("2. Date")
    print("3. Time")
    print("4. Location")
    print("5. Participants")

    choice = input("Enter your choice (1-5): ").strip()

    if choice == "1":
        meetup["title"] = no_empty_input("Enter the new title: ")

    elif choice == "2":
        meetup["date"] = get_valid_date("Enter the new date (YYYY-MM-DD): ")

    elif choice == "3":
        meetup["time"] = get_valid_time("Enter the new time (HH:MM): ")

    elif choice == "4":
        meetup["location"] = no_empty_input("Enter the new location: ")

    elif choice == "5":
        meetup["participants"] = get_meetup_participants()

    else:
        print("Invalid choice.")
        return

    # Save the updated meetup
    save_data()

    print("Meetup updated successfully!")

# Deletes a friend from the program
def delete_friend():

    print("\n========== DELETE FRIEND ==========")

    if not friends:
        print("There are no friends to delete.")
        return

    # Display all friends
    for friend in friends:
        print(f"ID: {friend['id']} | Name: {friend['name']}")

    # Ask which friend to delete
    friend_id = number_check("Enter the friend ID: ")
    friend = find_friend(friend_id)

    if friend is None:
        print("Friend not found.")
        return

    # Confirm the deletion
    confirm = input(
        f"Are you sure you want to delete {friend['name']}? (yes/no): "
    ).strip().lower()

    if confirm != "yes":
        print("Deletion cancelled.")
        return

    # Remove the friend from the friends list
    friends.remove(friend)

    # Remove the friend from all groups
    for group in groups:
        if friend_id in group["members"]:
            group["members"].remove(friend_id)

    # Remove the friend from individual meetup participants
    for meetup in meetups:
        meetup["participants"] = [
            participant
            for participant in meetup["participants"]
            if not (
                participant["type"] == "friend"
                and participant["id"] == friend_id
            )
        ]

    # Save the changes
    save_data()

    print("Friend deleted successfully!")

# Deletes an existing group
def delete_group():

    print("\n========== DELETE GROUP ==========")

    if not groups:
        print("There are no groups to delete.")
        return

    # Display all groups
    for group in groups:
        print(f"ID: {group['id']} | Name: {group['name']}")

    # Ask which group to delete
    group_id = number_check("Enter the group ID: ")
    group = find_group(group_id)

    if group is None:
        print("Group not found.")
        return

    # Confirm the deletion
    confirm = input(
        f"Are you sure you want to delete {group['name']}? (yes/no): "
    ).strip().lower()

    if confirm != "yes":
        print("Deletion cancelled.")
        return

    # Remove the group from the groups list
    groups.remove(group)

    # Remove this group from meetup participants
    for meetup in meetups:
        meetup["participants"] = [
            participant
            for participant in meetup["participants"]
            if not (
                participant["type"] == "group"
                and participant["id"] == group_id
            )
        ]

    # Save the changes
    save_data()

    print("Group deleted successfully!")

# Deletes an existing meetup
def delete_meetup():

    print("\n========== DELETE MEETUP ==========")

    if not meetups:
        print("There are no meetups to delete.")
        return

    # Display all meetups
    for meetup in meetups:
        print(f"ID: {meetup['id']} | Title: {meetup['title']}")

    # Ask which meetup to delete
    meetup_id = number_check("Enter the meetup ID: ")
    meetup = find_meetup(meetup_id)

    if meetup is None:
        print("Meetup not found.")
        return

    # Confirm the deletion
    confirm = input(
        f"Are you sure you want to delete {meetup['title']}? (yes/no): "
    ).strip().lower()

    if confirm != "yes":
        print("Deletion cancelled.")
        return

    # Remove the meetup from the list
    meetups.remove(meetup)

    # Save the changes
    save_data()

    print("Meetup deleted successfully!")

def update_delete_menu():
    while True:
        print("\n========== UPDATE / DELETE RECORDS ==========")
        print("1. Update a Friend")
        print("2. Update a Group")
        print("3. Update a Meetup")
        print("4. Delete a Friend")
        print("5. Delete a Group")
        print("6. Delete a Meetup")
        print("7. Remove Friend from Group")
        print("8. Return to Main Menu")

        choice = input("\nChoose an option (1-8): ").strip()

        if choice == "1":
            update_friend()
        elif choice == "2":
            update_group()
        elif choice == "3":
            update_meetup()
        elif choice == "4":
            delete_friend()
        elif choice == "5":
            delete_group()
        elif choice == "6":
            delete_meetup()
        elif choice == "7":
            remove_friend_from_group()
        elif choice == "8":
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 8.")

def main():
    # Load saved information from CSV files
    load_data()

    # Display the welcome screen
    welcome_screen()

    # Keep showing the menu until the user exits
    while True:
        print("\n===================================")
        print("          MEET IRL MAIN MENU")
        print("===================================")
        print("1. Add a Friend")
        print("2. View Friends")
        print("3. Create a Group")
        print("4. View Groups")
        print("5. Add Friend to Group")
        print("6. Organize a Meetup")
        print("7. View Upcoming Meetups")
        print("8. Update / Delete Records")
        print("9. Exit")
        print("===================================")

        choice = input("Choose an option (1-9): ").strip()

        if choice == "1":
            add_friend()
        elif choice == "2":
            view_friends()
        elif choice == "3":
            create_group()
        elif choice == "4":
            view_groups()
        elif choice == "5":
            add_friend_to_group()
        elif choice == "6":
            organize_meetup()
        elif choice == "7":
            view_meetups()
        elif choice == "8":
            update_delete_menu()
        elif choice == "9":
            save_data()
            print("\nThank you for using Meet IRL!")
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 9.")


# Run the program
if __name__ == "__main__":
    main()
