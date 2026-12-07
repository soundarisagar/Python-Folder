from tkinter import *
from datetime import date

# Create the main window
root = Tk()
root.title("Age Calculator")
root.geometry("400x350")

# Function to calculate age
def calculate_age():
    try:
        day = int(day_entry.get())
        month = int(month_entry.get())
        year = int(year_entry.get())

        today = date.today()
        dob = date(year, month, day)

        if dob > today:
            result_label.config(text="Date of birth cannot be in future!")
            return

        age_years = today.year - dob.year
        age_months = today.month - dob.month
        age_days = today.day - dob.day

        if age_days < 0:
            age_months -= 1
            from calendar import monthrange
            previous_month = today.month - 1 or 12
            previous_year = today.year if today.month > 1 else today.year - 1
            age_days += monthrange(previous_year, previous_month)[1]

        if age_months < 0:
            age_years -= 1
            age_months += 12

        result_label.config(
            text=f"Your Age is:\n{age_years} Years, "
                 f"{age_months} Months, {age_days} Days"
        )

    except ValueError:
        result_label.config(text="Please enter a valid date!")

# Heading
heading = Label(root, text="AGE CALCULATOR",
                font=("Arial", 18, "bold"))
heading.pack(pady=15)

# Day input
Label(root, text="Enter Day:").pack()
day_entry = Entry(root)
day_entry.pack(pady=5)

# Month input
Label(root, text="Enter Month:").pack()
month_entry = Entry(root)
month_entry.pack(pady=5)

# Year input
Label(root, text="Enter Year:").pack()
year_entry = Entry(root)
year_entry.pack(pady=5)

# Calculate button
Button(root, text="Calculate Age",
       command=calculate_age).pack(pady=15)

# Result
result_label = Label(root, text="Your Age will appear here",
                     font=("Arial", 12, "bold"))
result_label.pack(pady=10)

# Run the application
root.mainloop()