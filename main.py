from email.message import EmailMessage
from tkinter import *
import pandas as pd
import string
from datetime import datetime

global total_payroll

#Initalize Global Variables
letters = list(string.ascii_lowercase)
payroll_df = pd.DataFrame(columns=['name', 'day', 'time_in', 'time_out', 'time_worked'])
hours_worked_df = pd.DataFrame(columns=['Name', 'Hours Worked'])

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

#Employee Name Entry Input
employee = Entry(width=23)
employee.insert(0, "Employee Name")
employee.grid(column = 0, row = 8, columnspan=4)

#Clears Default Text When Input is Clicked
def clear(event):
    if employee.get() == "Employee Name":
        employee.delete(0, END)
employee.bind("<FocusIn>", clear)

#Set Mon - Sun Labels
for i, day in enumerate(days_list):
    weekday_label = Label(text = day + ":")
    weekday_label.grid(column = 0, row = i+ 1)

#Create Clock In Inputs
for i, day in enumerate(days_list):
    clock_in_input= Entry(width =10)
    clock_in_input.grid(column =2, row = i + 1, pady = 5)
    clock_in_entries.append (clock_in_input)

#Create Clock Out Inputs
for i, day in enumerate(days_list):
    clock_out_input = Entry(width=10)
    clock_out_input.grid(column=4, row=i + 1, pady=5, padx=20)
    clock_out_entries.append (clock_out_input)

#Create AM/PM Box Clock Ins
for i, day in enumerate(days_list):
    selected_option_am = StringVar()
    selected_option_am.set("AM")

    am_pm_box = OptionMenu(window, selected_option_am, "AM", "PM")
    am_pm_box.config(font=("Arial", 8))
    am_pm_box.grid(column=3, row=i + 1, pady=5)
    selected_am_list.append(selected_option_am)

#Create AM/PM Clock Outs
for i, day in enumerate(days_list):
    selected_option_pm = StringVar()
    selected_option_pm.set("PM")  # default value

    am_pm_box = OptionMenu(window, selected_option_pm, "AM", "PM")
    am_pm_box.config(font = ("Arial", 8))
    am_pm_box.grid(column=5, row = i + 1, pady = 5)
    selected_pm_list.append(selected_option_pm)

#Create Box with All Print Statements
print_box = Text(height=10, width=25)
print_box.grid(column = 4, row = 8, columnspan=4)

#Clock In Algorithm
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

    if selected_am_list[i].get().lower() == "pm":
        in_time = in_time[:-2] + ":" + in_time[-2:]
        split_time = in_time.split(":")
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
        if in_time.split(":")[0] == "12":
            clock_in = int(in_time.split(":")[0]) - 12
            clock_in = "0" + str(clock_in) + ":" + in_time.split(":")[1]

        else:
            clock_in = in_time
    return datetime.strptime(clock_in, "%H:%M")

#Clock Out Algorithm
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

    if selected_pm_list[i].get().lower() == "pm":
        out_time = out_time[:-2] + ":" + out_time[-2:]
        split_time = out_time.split(":")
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

        else:
            clock_out = out_time

    return datetime.strptime(clock_out, "%H:%M")



#
def calculate_hours():
    global payroll_df
    global new_row
    global employee_name
    global total_week_worked
    global payroll_copy

    #Resets Print Box After Each Calculation
    print_box.delete("1.0", END)

    print_box.insert(END, f"{employee.get().capitalize()}")
    print_box.insert(END, "\n")

    for i, day in enumerate(days_list):
        employee_name = employee.get().capitalize()

        in_raw = clock_in_entries[i].get()
        out_raw = clock_out_entries[i].get()

        t1 = clocking_in(in_raw,i)
        t2 = clocking_out(out_raw,i)

        if t1 is None or t2 is None:
            continue

        difference = abs(t2 - t1)

        hours = difference.seconds // 3600
        minutes = (difference.seconds % 3600) // 60

        time_worked = round(hours + minutes / 60, 2)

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

        #Creates a Formatted DataFrame for Displaying
        payroll_copy = payroll_df.copy()
        payroll_copy['time_in'] = pd.to_datetime(payroll_copy['time_in'], format="%H:%M")
        payroll_copy['time_out'] = pd.to_datetime(payroll_copy['time_out'], format="%H:%M")
        payroll_copy['time_in'] = payroll_copy['time_in'].dt.strftime("%#I:%M %p").fillna("Off")
        payroll_copy['time_out'] = payroll_copy['time_out'].dt.strftime("%#I:%M %p").fillna("Off")
        payroll_copy['time_worked'] = payroll_copy['time_worked'].apply(lambda x: f"{x:.2f}")
        payroll_copy['name'] = payroll_copy['name'].apply(lambda x: f"{x.capitalize()}")

    #Resets DataFrame After Each Input
    payroll_df = payroll_df.iloc[0:0]


    #Displays Employee Total for Week
    print_box.insert(END, "\n")
    print_box.insert(END, f"{total_week_worked:.2f} hours")

#Creates New DataFrame of Employee Total Weekly Hours
def save_employee():
    global hours_worked_df
    global total_payroll

    new_row2 = {
        "Name": employee_name,
        "Hours Worked": round(total_week_worked,2)
    }

    #Appends or Updates Employee Weekly Hours
    if employee_name in hours_worked_df['Name'].values:
        hours_worked_df.loc[
            hours_worked_df["Name"] == employee_name,
            'Hours Worked'] = total_week_worked

    else:
        hours_worked_df = pd.concat([hours_worked_df, pd.DataFrame([new_row2])], ignore_index=True)

    total_payroll = hours_worked_df['Hours Worked'].sum()

    print_box.insert(END, "\n"
                     "\n")
    print_box.insert(END, f"{employee_name}: {total_week_worked:.2f} hrs\n")

#Caclulate & Add Employee to DataFrame Button
calc_button = Button(text = "Calculate Payroll \n"
                     " Hours", command = calculate_hours)
calc_button.config(width=13)
calc_button.grid(column=2, row=9)

append_button = Button(text = " Add  \n"
                     "   Employee", command = save_employee)
append_button.config(width=12)
append_button.grid(column = 2, row = 10)


from tkinter import Toplevel, Text, END

#Creates Pop Up Window to View Total Employee Hours
def show_df():
    popup = Toplevel()
    popup.title("Payroll Data")

    text = Text(popup, width=60, height=20)
    text.pack()

    text.insert(END, hours_worked_df.to_string(index=False))
    text.insert(END, "\n")
    text.insert(END, f"Total Payroll: {total_payroll:.2f} Hours")

#View Employee Totals Button
view_df_button = Button(text="View Hours"
                        , command=show_df,width=10, height=0,
                        font=("Arial", 12), pady=2 )
view_df_button.grid(column=4, row=9, columnspan=3)

#Clears all Inputs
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


#Reset Button
clear_button = Button(text="Reset"
                        , command=reset,width=3, height=0,
                        font=("Arial", 12), pady=2, padx=30)
clear_button.grid(column=3, row=10, columnspan=3)

#Function to Email Employee Total DataFrame
def send_email():
    hours_worked_df.loc[len(hours_worked_df)] ={
        "Name": "Total Hours",
        "Hours Worked": total_payroll
    }

    save_file_name = input("What would you like to name the file? ")
    save_file_name = save_file_name.strip()
    if not save_file_name.endswith(".csv"):
        save_file_name += ".csv"

    hours_worked_df.to_csv("Meyers Payroll - " + save_file_name, index=False)
    print("File saved as \n"
          f"Meyers Payroll - {save_file_name}")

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

    csv_name = f"Meyers Payroll - {save_file_name}"

    # Attach the CSV file
    file_path = csv_name
    with open(file_path, "rb") as f:
        file_data = f.read()
        file_name = f.name

    msg.add_attachment(file_data, maintype="application", subtype="csv", filename=file_name)

    # Send the email
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender, password)
        smtp.send_message(msg)

    print("Your CSV file has been sent successfully")

#Email Button
email_button = Button(text="Email"
                        , command=send_email,width=10, height=0,
                        font=("Arial", 12), pady=2 )
email_button.grid(column=5, row=10, columnspan=3)

window.mainloop()