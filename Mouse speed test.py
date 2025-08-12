import tkinter as tk
import time
import math

root = tk.Tk()
root.title("Mouse Speed Test")
root.geometry("400x300")

info = tk.StringVar(value="Click 'Start Test' to begin.")

start_time = None
last_x, last_y = None, None
distance = 0
testing = False

def start_test():
    global start_time, distance, last_x, last_y, testing
    distance = 0
    last_x, last_y = None, None
    start_time = time.time()
    testing = True
    info.set("Move your mouse around! 5 seconds left...")
    root.after(5000, end_test)  # Run test for 5 seconds

def track_mouse(event):
    global last_x, last_y, distance
    if not testing:
        return
    if last_x is not None and last_y is not None:
        dx = event.x - last_x
        dy = event.y - last_y
        distance += math.sqrt(dx**2 + dy**2)
    last_x, last_y = event.x, event.y

def end_test():
    global testing
    testing = False
    elapsed = time.time() - start_time
    speed = distance / elapsed if elapsed > 0 else 0
    info.set(f"Distance: {int(distance)} px\nAvg Speed: {int(speed)} px/sec")

label = tk.Label(root, textvariable=info, font=("Arial", 12))
label.pack(pady=20)

start_btn = tk.Button(root, text="Start Test", command=start_test, font=("Arial", 12))
start_btn.pack()

root.bind("<Motion>", track_mouse)

root.mainloop()