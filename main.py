import tkinter as tk
import datetime
import os

window = tk.Tk()
window.title("Digital Clock")
window.geometry("400x200")

value = ""


def set_alarm():
    global value
    value = alarm.get()

def cur_time():

    x = datetime.datetime.now().strftime("%H:%M:%S")
    current_time.config(text=f"Current Time: {x}")
    if x == value:
        wait.config(text="Wake up")
        os.system("aplay alarm.wav")
    
    window.after(1000,cur_time)
    
    



label = tk.Label(window,text="Welcome To Digital Clock")
label.pack()

current_time = tk.Label(window,text="Current time: 00:00:00")
current_time.pack()

alarm = tk.Entry(window)
alarm.pack()


set_alarm_btn = tk.Button(window,command=set_alarm, text=("Set Alarm"))
set_alarm_btn.pack()

wait = tk.Label(window,text="Alarm Status")
wait.pack()
cur_time()
window.mainloop()