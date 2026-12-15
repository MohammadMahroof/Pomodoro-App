from tkinter import *   # Import all Tkinter classes and functions for GUI development
import math             # Import math module for mathematical operations
# ---------------------------- CONSTANTS ------------------------------- #

# Define colours using hexadecimal colour codes
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"

FONT_NAME = "Courier"   # Font style used in the application

# Define timer durations in minutes
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20

# Global variables used to track the timer
reps = 0                # Counts the number of work/break sessions started
timer = None            # Stores the ID of the currently scheduled timer callback

# ---------------------------- TIMER RESET ------------------------------- # 

def reset_timer():
    global reps, timer

    # Check whether a countdown callback is currently scheduled
    if timer is not None:

        # Cancel the scheduled callback to stop the countdown
        window.after_cancel(timer)

        # Set timer to None because no countdown is now scheduled
        timer = None

    canvas.itemconfig(timer_text, text="00:00")
    title_label.config(text="Timer")
    check_marks.config(text="")
      
    reps = 0

# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps, timer

    #Prevent multiple countdowns from running simultaneously
    # If a timer is already scheduled, exit this function
    if timer is not None:
        return
    reps += 1

    # Convert all timer durations from minutes into seconds
    # Because 1 minute = 60 seconds
    work_sec = WORK_MIN * 60 
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60

    if reps % 8 == 0:
        title_label.config(text="Break", fg=RED)
        count_down(long_break_sec)
        
    elif reps % 2 == 0:
        title_label.config(text="Break", fg=PINK)
        count_down(short_break_sec)
        
    else:
        title_label.config(text="Work", fg=GREEN)
        count_down(work_sec)
        


# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):
    global timer

    #Converts remaining seconds into minutes
    # math.floor() removes the decimal part and returns an integer
    count_min = math.floor(count / 60)  
    count_sec = count % 60

    # Add a leading zero if seconds are less than 10
    # This keeps the timer display in MM:SS format
    if count_sec < 10:
        count_sec = f"0{count_sec}"     
    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")

    # Check whether the countdown has not reached zero
    if count > 0:

        # Schedule count_down() to execute again after 1000 milliseconds
        # 1000 milliseconds = 1 second
        # Pass count - 1 as the next function argument
        # after() returns an ID which we store in timer
        timer = window.after(1000, count_down, count - 1)         #Wait for one second, then call count_down() again with one second less.

    # Execute this block when the countdown reaches zero
    else:
        timer = None

        # Check whether the completed session was a work session
        # Odd repetition numbers represent work sessions
        if reps % 2 != 0:
            marks = ""

            # Calculate the total number of completed work sessions
            # Example: reps = 3, so (3 + 1) / 2 = 2 work sessions
            work_sessions = math.floor((reps+1)/2)
            for _ in range(work_sessions):
                marks += "✓"
            check_marks.config(text=marks)
        start_timer()

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=YELLOW)

title_label = Label(text="Timer", font=(FONT_NAME, 35, "bold"), fg=GREEN, bg=YELLOW)
title_label.grid(column=1, row=0) 

canvas = Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(100, 112, image=tomato_img)
timer_text = canvas.create_text(100, 130, text="00:00", fill="white", font=(FONT_NAME, 35, "bold"))
canvas.grid(column=1, row=1)

start_button = Button(text="Start", highlightthickness=0, command=start_timer)
start_button.grid(column=0, row=2)

reset_button = Button(text="Reset", highlightthickness=0, command=reset_timer)
reset_button.grid(column=2, row=2)

check_marks = Label(fg=GREEN, bg=YELLOW)
check_marks.grid(column=1, row=3)

window.mainloop()









