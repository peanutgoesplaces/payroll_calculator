from tkinter import *
import pandas as pd
import string
from datetime import datetime
from tkinter import messagebox
from tkinter import Toplevel, Text, END


global clock_in
global total_payroll
global state

from pathlib import Path

# Set folder for saved payroll files
base_dir = Path.home() / "Documents" / "Payroll Calculator" / "Payroll Hours"
base_dir.mkdir(parents=True, exist_ok=True)

# Letters list to check against numeric input
letters = list(string.ascii_lowercase)

# Dataframe where each employees hours are stored
payroll_df = pd.DataFrame(columns=['name', 'day', 'time_in', 'time_out', 'time_worked'])

# Dataframe where just their total weekly hours are saved
hours_worked_df = pd.DataFrame(columns=['Name', 'Hours Worked'])

# Initialize Tkinter
window = Tk()
window.title("Payroll Calculator")
window.minsize(450, 400)
window.config(padx=5, pady=20)

days_list = ["Mon", "Tues", "Wed", "Thu", "Fri",
             "Sat", "Sun"]

clock_in_entries = []
clock_out_entries = []

selected_am_list = []
selected_pm_list = []

# Enter Employee Name
employee = Entry(width=23)
employee.insert(0, "Employee Name")
employee.grid(column = 0, row = 8, columnspan=4)

# Clears default text when you click
def clear(event):
    if employee.get() == "Employee Name":
        employee.delete(0, END)
employee.bind("<FocusIn>", clear)

# Creates Weekday Label
for i, day in enumerate(days_list):
    weekday_label = Label(text = day + ":")
    weekday_label.grid(column = 0, row = i+ 1)

# Creates Clock In Input Boxes
for i, day in enumerate(days_list):
    clock_in_input= Entry(width =10)
    clock_in_input.grid(column =2, row = i + 1, pady = 5)
    clock_in_entries.append (clock_in_input)

# Creates Clock Out Input Boxes
for i, day in enumerate(days_list):
    clock_out_input = Entry(width=10)
    clock_out_input.grid(column=4, row=i + 1, pady=5, padx=20)
    clock_out_entries.append (clock_out_input)

# Creates AM/PM boxes set to AM for Clock In
for i, day in enumerate(days_list):
    selected_option_am = StringVar()
    selected_option_am.set("AM") # default value

    am_pm_box = OptionMenu(window, selected_option_am, "AM", "PM")
    am_pm_box.config(font=("Arial", 8))
    am_pm_box.grid(column=3, row=i + 1, pady=5)
    selected_am_list.append(selected_option_am)

# Creates AM/PM boxes for clock out set to PM
for i, day in enumerate(days_list):
    selected_option_pm = StringVar()
    selected_option_pm.set("PM")  # default value

    am_pm_box = OptionMenu(window, selected_option_pm, "AM", "PM")

    am_pm_box.config(font = ("Arial", 8))
    am_pm_box.grid(column=5, row = i + 1, pady = 5)

    selected_pm_list.append(selected_option_pm)


print_box = Text(height=10, width=25)
print_box.grid(column = 4, row = 8, columnspan=4)

# Formats string input to military time then returns datetime format. Accounts for midnight.
def clocking_in(in_time, i):
    global clock_in
    global t1
    for char in in_time:
        if char in letters:
            print_box.insert(END, "Invalid Input \n")
            return None

    if in_time == "":
        return None

    if len(in_time) < 3:
        in_time = in_time + "00"
    if len(in_time) > 4:
        print_box.insert(END, "Invalid Input \n")

    if selected_am_list[i].get().lower() == "pm":
        in_time = in_time[:-2] + ":" + in_time[-2:]
        split_time = in_time.split(":")
        if int(split_time[0]) > 12:
            print_box.insert(END, "Invalid Input \n")
        if int(split_time[1])>60:
            print_box.insert(END, "Invalid Input \n")
        if split_time[0] != "12":
            pm_time = int(split_time[0]) + 12
            clock_in = str(pm_time) + ":" + split_time[1]
            if pm_time > 24:
                pm_time = pm_time - 24
                clock_in = str(pm_time) + ":" + split_time[1]
        if split_time[0] == "12":
            clock_in = str(split_time[0]) + ":" + split_time[1]

    if selected_am_list[i].get().lower() == "am":
        in_time = in_time[:-2] + ":" + in_time[-2:]
        if int(in_time.split(":")[1]) > 60:
            print_box.insert(END, "Invalid Input \n")
        if int(in_time.split(":")[0]) > 12:
            print_box.insert(END, "Invalid Input \n")
        if in_time.split(":")[0] == "12":
            clock_in = int(in_time.split(":")[0]) - 12
            clock_in = "0" + str(clock_in) + ":" + in_time.split(":")[1] # 00:30


        else:
            clock_in = in_time
    return datetime.strptime(clock_in, "%H:%M")


# Formats string input to military time then returns datetime format. Accounts for midnight.
def clocking_out(out_time, i):
    global clock_out
    global t2
    for char in out_time:
        if char in letters:
            print_box.insert(END, "Invalid Input \n")
            return None

    if out_time == "":
        return None

    if len(out_time) < 3:
        out_time = out_time + "00"
    if len(out_time) > 4:
        print_box.insert(END, "Invalid Input \n")

    if selected_pm_list[i].get().lower() == "pm":
        out_time = out_time[:-2] + ":" + out_time[-2:]
        split_time = out_time.split(":")
        if int(split_time[0]) > 12:
            print_box.insert(END, "Invalid Input \n")
        if int(split_time[1])>60:
            print_box.insert(END, "Invalid Input \n")
        if split_time[0] != "12":
            pm_time = int(split_time[0]) + 12
            clock_out = str(pm_time) + ":" + split_time[1]
            if pm_time > 24:
                pm_time = pm_time - 24
                clock_out = str(pm_time) + ":" + split_time[1]
        if split_time[0] == "12":
            clock_out = str(split_time[0]) + ":" + split_time[1]

    if selected_pm_list[i].get().lower() == "am":
        out_time = out_time[:-2] + ":" + out_time[-2:]
        if out_time.split(":")[0] == "12":
            clock_out = int(out_time.split(":")[0]) - 12
            clock_out = "0" + str(clock_out) + ":" + out_time.split(":")[1]
        elif int(out_time.split(":")[1]) > 60:
            print_box.insert(END, "Invalid Input \n")
        elif int(out_time.split(":")[0]) > 12:
            print_box.insert(END, "Invalid Input \n")

        else:
            clock_out = out_time

    return datetime.strptime(clock_out, "%H:%M")



# Calculates time worked for each day and displays in print box with a sum of hours worked - but does not save
def calculate_hours():
    global payroll_df
    global new_row
    global employee_name
    global total_week_worked
    global payroll_copy

    print_box.delete("1.0", END)

    print_box.insert(END, f"{employee.get().capitalize()}")
    print_box.insert(END, "\n")

    for i, day in enumerate(days_list):
        employee_name = employee.get().capitalize()

        # ✅ FIX: use entry lists, NOT overwritten lists
        in_raw = clock_in_entries[i].get()
        out_raw = clock_out_entries[i].get()

        # Returns military times
        t1 = clocking_in(in_raw,i)
        t2 = clocking_out(out_raw,i)

        if t1 is None or t2 is None:
            continue


        difference = abs(t2 - t1)

        # Returns Whole Number of difference.seconds divided by an hour
        # For example if 8.5hrs or 30420 seconds then divided by how many seconds in an hour = 8.45 - remainder 8 hours
        hours = difference.seconds // 3600
        # 8 hours is 28,800

        # Modulo returns Remainder of difference
        # I.E. 30420 seconds modulo 3600 is 1620. 30420 is 8 hours and 1620 seconds
        minutes = (difference.seconds % 3600) // 60
        # 1620 seconds is 27 minutes

        time_worked = round(hours + minutes / 60, 2)
        # 8.27 hours is 8 + (27/60) = 8.45 hours

        new_row = {
            'name': employee_name,
            'day': day,
            'time_in': t1,
            'time_out': t2,
            'time_worked': time_worked
        }

        payroll_df = pd.concat(
            [payroll_df, pd.DataFrame([new_row])],
            ignore_index=True
        )

        total_week_worked = payroll_df['time_worked'].sum()
        print_box.insert(END, f"{day}: {time_worked} hrs\n")


        payroll_copy = payroll_df.copy()

        payroll_copy['time_in'] = pd.to_datetime(payroll_copy['time_in'], format="%H:%M")
        payroll_copy['time_out'] = pd.to_datetime(payroll_copy['time_out'], format="%H:%M")
        payroll_copy['time_in'] = payroll_copy['time_in'].dt.strftime("%#I:%M %p").fillna("Off")
        payroll_copy['time_out'] = payroll_copy['time_out'].dt.strftime("%#I:%M %p").fillna("Off")
        payroll_copy['time_worked'] = payroll_copy['time_worked'].apply(lambda x: f"{x:.2f}")
        payroll_copy['name'] = payroll_copy['name'].apply(lambda x: f"{x.capitalize()}")


    payroll_df = payroll_df.iloc[0:0]


    #print(payroll_copy)
    print_box.insert(END, "\n")
    print_box.insert(END, f"{total_week_worked:.2f} hours")

state = {}

# Saves each employees total work week hours to new dataframe
def save_employee():
    global hours_worked_df
    global total_payroll


    new_row2 = {
        "Name": employee_name,
        "Hours Worked": round(total_week_worked,2)
    }
    # Rewrites employee hours if name already exists
    if employee_name in hours_worked_df['Name'].values:
        hours_worked_df.loc[
            hours_worked_df["Name"] == employee_name,'Hours Worked'] = total_week_worked

    else:
        hours_worked_df = pd.concat([hours_worked_df, pd.DataFrame([new_row2])], ignore_index=True)

    global total_payroll
    total_payroll = hours_worked_df['Hours Worked'].sum()
    state['Total Payroll'] = hours_worked_df['Hours Worked'].sum()


    #print(hours_worked_df)


    print_box.insert(END, "\n"
                     "\n")
    print_box.insert(END, f"{employee_name}: {total_week_worked:.2f} hrs\n")





calc_button = Button(text = "Calculate Payroll \n"
                     " Hours", command = calculate_hours)
calc_button.config(width=13)
calc_button.grid(column=2, row=9)

append_button = Button(text = " Add  \n"
                     "   Employee", command = save_employee)
append_button.config(width=12)
append_button.grid(column = 2, row = 10)

def delete_entry():
    global hours_worked_df
    hours_worked_df = hours_worked_df.loc[
        ~(hours_worked_df['Name'] == remove_entry.get().strip().title())]
    text.delete(1.0, END)
    text.insert(END,f"{hours_worked_df.to_string(index=False)}" )
    text.insert(END, "\n")
    total_payroll = hours_worked_df['Hours Worked'].sum()
    text.insert(END, f"Total Payroll: {total_payroll:.2f} Hours")
    remove_popup.destroy()
    #return total_payroll, hours_worked_df

# Allows removal of employee's payroll entry by typing out the exact name
def remove_entry_window():
    global remove_entry
    global remove_popup
    remove_popup = Toplevel()
    remove_popup.title("Remove Entry by Name")
    remove_popup.geometry("300x100")
    remove_popup.resizable(width = False, height = False)

    remove_entry = Entry(remove_popup, width = 20)
    remove_entry.pack()

    remove_button = Button(remove_popup, text = "Delete Entry", command = delete_entry)
    remove_button.pack()

    remove_label = Label(remove_popup, text = "Choose Name")
    remove_label.pack()

# Displays Pop Up with Employee Name and Total Hours Worked
def show_df():
    global text
    global hours_worked_df
    global total_payroll
    popup = Toplevel()
    popup.title("Payroll Data")

    text = Text(popup, width=60, height=20)
    text.pack()
    total_payroll = hours_worked_df['Hours Worked'].sum()
    text.insert(END, hours_worked_df.to_string(index=False))
    text.insert(END, "\n")
    text.insert(END, f"Total Payroll: {total_payroll:.2f} Hours")


    button_frame = Frame(popup)
    button_frame.pack(side = BOTTOM, pady = 10)

    remove_button = Button(button_frame, text="Remove Entry", command=remove_entry_window)
    remove_button.pack()


view_df_button = Button(text="View Hours"
                        , command=show_df,width=10, height=0,
                        font=("Arial", 12), pady=2 )
view_df_button.grid(column=4, row=9, columnspan=3)

def reset():
    for entry in clock_in_entries:
        entry.delete(0, END)

    for entry in clock_out_entries:
        entry.delete(0, END)

    employee.delete(0, END)

    for var in selected_am_list:
        var.set("AM")
    for var in selected_pm_list:
        var.set("PM")



clear_button = Button(text="Reset"
                        , command=reset,width=3, height=0,
                        font=("Arial", 12), pady=2, padx=30)
clear_button.grid(column=3, row=10, columnspan=3)


#Option 1 (Best): Custom popup with 2 button
def save_prompt():
    global save_type
    global email_var

    save_type_popup = Toplevel()
    save_type_popup.title("Export Options")
    save_type_popup.geometry("300x130")

    save_type = StringVar(value="CSV")

    # Value gets store in variable
    Radiobutton(save_type_popup, text="CSV", variable=save_type, value="CSV").pack()
    Radiobutton(save_type_popup, text="TXT", variable=save_type, value="TXT").pack()

    email_var = BooleanVar(value=True)

    save_type_button = Button(save_type_popup, text="Save / Email", width=10, command=save_file)
    save_type_button.pack(pady=5)

    check_frame = Frame(save_type_popup)
    check_frame.pack(side=BOTTOM, fill=X, pady=10)
    Radiobutton(check_frame, text="Email", variable=email_var, value=True).pack(side=LEFT, padx=40)
    Radiobutton(check_frame, text="Don't Email", variable=email_var, value=False).pack(side=RIGHT, padx=40)

def send_email():
    # global save_type
    # global total_row

    total_row = {
        'Name': "Total Payroll",
        'Hours Worked': f"{total_payroll}:.2f"
    }

    export_df = pd.concat([hours_worked_df, pd.DataFrame([total_row])], ignore_index=True)

    filename = f"Payroll {datetime.now().month}-{datetime.now().day}.csv"
    file_path = base_dir / filename

    export_df.to_csv(file_path, index=False)

    import smtplib
    from email.message import EmailMessage

    # Email details
    sender = "DouglasSchwartz11@gmail.com"
    receiver = "DouglasSchwartz11@gmail.com"
    password = "xdaj kbls aarv gmrt"  # Use an App Password if using Gmail

    # Create the email
    msg = EmailMessage()
    msg['Subject'] = "Here is your CSV file"
    msg['From'] = sender
    msg['To'] = receiver
    msg.set_content("Hi, attached is the CSV file you requested.")

    # Attach the CSV file
    with open(file_path, "rb") as f:
        file_data = f.read()
        filename = f.name

    msg.add_attachment(file_data, maintype="application", subtype="csv", filename=filename)

    # Send the email
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender, password)
        smtp.send_message(msg)


        messagebox.showinfo("Success", "Your CSV file has been sent successfully")


save_button = Button(text="Save"
                        , command=save_prompt,width=10, height=0,
                        font=("Arial", 12), pady=2 )
save_button.grid(column=5, row=10, columnspan=3)

# Can choose to save payroll dataframe as CSV or TXT. TO email or not email/
def save_file():
    #global total_row
    global hours_worked_df

    total_row = {
        'Name': "Total Payroll",
        'Hours Worked': f"{total_payroll}:.2f"
    }

    export_df = pd.concat([hours_worked_df, pd.DataFrame([total_row])], ignore_index=True)


    if save_type.get() == "CSV":
        filename = f"Payroll {datetime.now().month}-{datetime.now().day}.csv"
        export_df.to_csv(base_dir / filename, index=False)
        messagebox.showinfo("Success", "Your CSV file has been saved successfully")

    if save_type.get() == "TXT":
        filename = f"Payroll {datetime.now().month}-{datetime.now().day}.txt"
        file_path = base_dir / filename

        with open(file_path, "w") as f:
            f.write(export_df.to_string(index=False))
            messagebox.showinfo("Success", "Your TXT file has been saved successfully")

    if email_var.get():
        send_email()


window.mainloop()