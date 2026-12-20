# Meet IRL - the web part. Each page of the old menu is now a web page.
#
# How it works: a browser asks for an address (a "route", like /friends).
# Flask runs the function under @app.route(...) and sends back an HTML page
# made from a file in the templates folder.
# GET = show a page.  POST = a form was sent (add, change or delete something).
#
# Rules the server needs: keep /healthz, and listen on port 8000 (gunicorn
# does that, see the Dockerfile).
import os

from flask import Flask, flash, redirect, render_template, request, url_for

import data

app = Flask(__name__)
# Needed for the green/red messages at the top of a page (flash).
app.secret_key = os.environ.get("SECRET_KEY") or os.urandom(24)

# Read the CSV files once when the app starts.
data.load_data()


def selected_ids(field):
    # The ticked checkboxes of a form, as a list of numbers
    return [int(value) for value in request.form.getlist(field) if value.isdigit()]


def show_error(message):
    flash(message, "error")


# ---------- Home: welcome and upcoming meetups ----------

@app.route("/")
def home():
    return render_template("home.html", meetups=data.upcoming_meetups(),
                           participant_names=data.participant_names)


@app.route("/healthz")
def healthz():
    # The server checks this after every deploy. Keep it!
    return "ok"


# ---------- Friends ----------

@app.route("/friends", methods=["GET", "POST"])
def friends():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        error = data.check_not_empty(name, "The name")
        if error:
            show_error(error)
        else:
            friend = data.add_friend(name)
            flash(f"{name} has been added successfully! Friend ID: {friend['id']}")
        return redirect(url_for("friends"))
    return render_template("friends.html", friends=data.friends)


@app.route("/friends/<int:friend_id>", methods=["GET", "POST"])
def edit_friend(friend_id):
    friend = data.find_friend(friend_id)
    if friend is None:
        show_error("Friend not found.")
        return redirect(url_for("friends"))

    if request.method == "POST":
        new_name = request.form.get("name", "").strip()
        error = data.check_not_empty(new_name, "The name")
        if error:
            show_error(error)
            return redirect(url_for("edit_friend", friend_id=friend_id))
        friend["name"] = new_name
        data.save_data()
        flash("Friend updated successfully!")
        return redirect(url_for("friends"))
    return render_template("edit_friend.html", friend=friend)


@app.route("/friends/<int:friend_id>/delete", methods=["POST"])
def delete_friend(friend_id):
    friend = data.find_friend(friend_id)
    if friend:
        data.delete_friend(friend)
        flash(f"{friend['name']} deleted successfully!")
    return redirect(url_for("friends"))


# ---------- Groups ----------

@app.route("/groups", methods=["GET", "POST"])
def groups():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        # Only keep IDs of friends that exist
        members = [i for i in selected_ids("members") if data.find_friend(i)]
        error = data.check_not_empty(name, "The group name")
        if error:
            show_error(error)
        else:
            data.create_group(name, members)
            flash(f"Group '{name}' created successfully! Members added: {len(members)}")
        return redirect(url_for("groups"))
    return render_template("groups.html", groups=data.groups, friends=data.friends,
                           find_friend=data.find_friend)


@app.route("/groups/<int:group_id>", methods=["GET", "POST"])
def edit_group(group_id):
    group = data.find_group(group_id)
    if group is None:
        show_error("Group not found.")
        return redirect(url_for("groups"))

    if request.method == "POST":
        new_name = request.form.get("name", "").strip()
        error = data.check_not_empty(new_name, "The group name")
        if error:
            show_error(error)
            return redirect(url_for("edit_group", group_id=group_id))
        group["name"] = new_name
        # The ticked boxes are the new member list (adds and removes friends in one go)
        group["members"] = [i for i in selected_ids("members") if data.find_friend(i)]
        data.save_data()
        flash("Group updated successfully!")
        return redirect(url_for("groups"))
    return render_template("edit_group.html", group=group, friends=data.friends)


@app.route("/groups/<int:group_id>/delete", methods=["POST"])
def delete_group(group_id):
    group = data.find_group(group_id)
    if group:
        data.delete_group(group)
        flash(f"Group {group['name']} deleted successfully!")
    return redirect(url_for("groups"))


# ---------- Meetups ----------

def meetup_from_form():
    # Reads the meetup form. Returns (details, list of error messages).
    title = request.form.get("title", "").strip()
    meetup_date = request.form.get("date", "").strip()
    meetup_time = request.form.get("time", "").strip()
    location = request.form.get("location", "").strip()

    participants = []
    for friend_id in selected_ids("friends"):
        if data.find_friend(friend_id):
            participants.append({"type": "friend", "id": friend_id})
    for group_id in selected_ids("groups"):
        if data.find_group(group_id):
            participants.append({"type": "group", "id": group_id})

    errors = [
        data.check_not_empty(title, "The title"),
        data.check_date(meetup_date),
        data.check_time(meetup_time),
        data.check_not_empty(location, "The location"),
    ]
    if not participants:
        errors.append("Please select at least one participant.")
    errors = [e for e in errors if e]  # keep only real errors

    details = {"title": title, "date": meetup_date, "time": meetup_time,
               "location": location, "participants": participants}
    return details, errors


@app.route("/meetups", methods=["GET", "POST"])
def meetups():
    if request.method == "POST":
        details, errors = meetup_from_form()
        if errors:
            for error in errors:
                show_error(error)
            # Show the form again with what was typed
            return render_template("meetups.html", meetups=data.upcoming_meetups(),
                                   friends=data.friends, groups=data.groups,
                                   participant_names=data.participant_names, form=details)
        meetup = data.organize_meetup(details["title"], details["date"], details["time"],
                                      details["location"], details["participants"])
        flash(f"Meetup organised successfully! Meetup ID: {meetup['id']}")
        return redirect(url_for("meetups"))
    return render_template("meetups.html", meetups=data.upcoming_meetups(),
                           friends=data.friends, groups=data.groups,
                           participant_names=data.participant_names, form=None)


@app.route("/meetups/<int:meetup_id>", methods=["GET", "POST"])
def edit_meetup(meetup_id):
    meetup = data.find_meetup(meetup_id)
    if meetup is None:
        show_error("Meetup not found.")
        return redirect(url_for("meetups"))

    if request.method == "POST":
        details, errors = meetup_from_form()
        if errors:
            for error in errors:
                show_error(error)
            return redirect(url_for("edit_meetup", meetup_id=meetup_id))
        meetup.update(details)
        data.save_data()
        flash("Meetup updated successfully!")
        return redirect(url_for("meetups"))
    return render_template("edit_meetup.html", meetup=meetup, friends=data.friends,
                           groups=data.groups)


@app.route("/meetups/<int:meetup_id>/delete", methods=["POST"])
def delete_meetup(meetup_id):
    meetup = data.find_meetup(meetup_id)
    if meetup:
        data.delete_meetup(meetup)
        flash(f"Meetup {meetup['title']} deleted successfully!")
    return redirect(url_for("meetups"))


# Run on your own computer with:  python app.py   then open http://127.0.0.1:8000
if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=True)
