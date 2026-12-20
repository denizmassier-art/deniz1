# Meet IRL - the data part (Deniz's original CSV code, almost unchanged).
# The lists live in memory while the app runs and are saved to three CSV files
# in DATA_DIR after every change. On the server DATA_DIR is /data; on your
# computer it is the folder "data" next to this file.
import csv
import os
from datetime import date

DATA_DIR = os.environ.get("DATA_DIR", "data")

# the main lists
friends = []
groups = []
meetups = []

# starting counter for Ids
next_friend_id = 1
next_group_id = 1
next_meetup_id = 1


def data_file(name):
    # Full path of one CSV file, for example /data/friends.csv
    return os.path.join(DATA_DIR, name)


# ---------- Checks (the web version of no_empty_input, get_valid_date, get_valid_time) ----------
# Each check returns an error message, or None when the value is fine.

def check_not_empty(text, what):
    if text.strip() == "":
        return f"{what} cannot be empty."
    return None


def check_date(date_text):
    try:
        meetup_date = date.fromisoformat(date_text)
    except ValueError:
        return "Enter the date as YYYY-MM-DD."
    # Check that the date is not in the past
    if meetup_date < date.today():
        return "The meetup date cannot be in the past."
    return None


def check_time(time_text):
    try:
        hour, minute = map(int, time_text.split(":"))
    except ValueError:
        return "Enter the time in HH:MM format."
    if 0 <= hour <= 23 and 0 <= minute <= 59:
        return None
    return "Enter a valid time between 00:00 and 23:59."


# ---------- Finding things by ID ----------

def find_friend(friend_id):
    for friend in friends:
        if friend["id"] == friend_id:
            return friend
    return None


def find_group(group_id):
    for group in groups:
        if group["id"] == group_id:
            return group
    return None


def find_meetup(meetup_id):
    for meetup in meetups:
        if meetup["id"] == meetup_id:
            return meetup
    return None


# ---------- Saving and loading ----------

def save_data():
    os.makedirs(DATA_DIR, exist_ok=True)

    # Save friends into friends.csv
    with open(data_file("friends.csv"), "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["id", "name"])
        for friend in friends:
            writer.writerow([friend["id"], friend["name"]])

    # Save groups into groups.csv
    with open(data_file("groups.csv"), "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["id", "name", "members"])
        for group in groups:
            members = ";".join(map(str, group["members"]))
            writer.writerow([group["id"], group["name"], members])

    # Save meetups into meetups.csv
    with open(data_file("meetups.csv"), "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["id", "title", "date", "time", "location", "participants"])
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


def load_data():
    global next_friend_id, next_group_id, next_meetup_id

    # Load friends from friends.csv
    try:
        with open(data_file("friends.csv"), "r", newline="") as file:
            for row in csv.DictReader(file):
                friends.append({"id": int(row["id"]), "name": row["name"]})
    except FileNotFoundError:
        print("Friends file not found. Starting with an empty list.")

    # Load groups from groups.csv
    try:
        with open(data_file("groups.csv"), "r", newline="") as file:
            for row in csv.DictReader(file):
                members = []
                if row["members"]:
                    members = [int(member_id) for member_id in row["members"].split(";")]
                groups.append({"id": int(row["id"]), "name": row["name"], "members": members})
    except FileNotFoundError:
        print("Groups file not found. Starting with an empty list.")

    # Load meetups from meetups.csv
    try:
        with open(data_file("meetups.csv"), "r", newline="") as file:
            for row in csv.DictReader(file):
                participants = []
                if row["participants"]:
                    for participant in row["participants"].split(";"):
                        participant_type, participant_id = participant.split(":")
                        participants.append({"type": participant_type, "id": int(participant_id)})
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


# ---------- Adding, changing and deleting (what the menu options did) ----------

def add_friend(name):
    global next_friend_id
    friend = {"id": next_friend_id, "name": name}
    friends.append(friend)
    next_friend_id += 1
    save_data()
    return friend


def create_group(name, members):
    global next_group_id
    group = {"id": next_group_id, "name": name, "members": members}
    groups.append(group)
    next_group_id += 1
    save_data()
    return group


def organize_meetup(title, meetup_date, meetup_time, location, participants):
    global next_meetup_id
    meetup = {
        "id": next_meetup_id,
        "title": title,
        "date": meetup_date,
        "time": meetup_time,
        "location": location,
        "participants": participants
    }
    meetups.append(meetup)
    next_meetup_id += 1
    save_data()
    return meetup


def delete_friend(friend):
    friend_id = friend["id"]
    friends.remove(friend)

    # Remove the friend from all groups
    for group in groups:
        if friend_id in group["members"]:
            group["members"].remove(friend_id)

    # Remove the friend from individual meetup participants
    for meetup in meetups:
        meetup["participants"] = [
            participant for participant in meetup["participants"]
            if not (participant["type"] == "friend" and participant["id"] == friend_id)
        ]
    save_data()


def delete_group(group):
    group_id = group["id"]
    groups.remove(group)

    # Remove this group from meetup participants
    for meetup in meetups:
        meetup["participants"] = [
            participant for participant in meetup["participants"]
            if not (participant["type"] == "group" and participant["id"] == group_id)
        ]
    save_data()


def delete_meetup(meetup):
    meetups.remove(meetup)
    save_data()


def upcoming_meetups():
    # Meetups from today on, soonest first
    upcoming = [m for m in meetups if date.fromisoformat(m["date"]) >= date.today()]
    return sorted(upcoming, key=lambda m: (m["date"], m["time"]))


def participant_names(meetup):
    # The names to show for a meetup: friends by name, groups as "Group: name"
    names = []
    for participant in meetup["participants"]:
        if participant["type"] == "friend":
            friend = find_friend(participant["id"])
            if friend:
                names.append(friend["name"])
        elif participant["type"] == "group":
            group = find_group(participant["id"])
            if group:
                names.append("Group: " + group["name"])
    return names
