import tkinter as tk
import RPi.GPIO as GPIO

# GPIO setup
GPIO.setmode(GPIO.BOARD)  # use physical pins

# Define GPIO pins for LEDs
GREEN1 = 29
RED = 31
GREEN2 = 33

# Assign pins for LEDs
PINS = [GREEN1, RED, GREEN2]   # Use GPIO GREEN1, RED, GREEN2 

pwms = []  # List to hold PWM instances
for pin in PINS:
    GPIO.setup(pin, GPIO.OUT)
    pwm = GPIO.PWM(pin, 1000)  # 1kHz frequency
    pwm.start(0)               # Start with 0% duty cycle (off)
    pwms.append(pwm)           # Add PWM instance to list

# Update LED brightness when slider is moved
def update_led(index, value):
    duty_cycle = int(value)  # Convert slider value to integer
    pwms[index].ChangeDutyCycle(duty_cycle)  # Update duty cycle

# GUI setup
root = tk.Tk()
root.title("LED Intensity Control")

# Create 3 sliders
for i in range(3):
    slider = tk.Scale(root,
                      from_=0, to=100,
                      orient=tk.HORIZONTAL,
                      label=f"LED {i+1} Brightness",
                      command=lambda val, idx=i: update_led(idx, val))
    slider.pack(pady=10)

# Clean exit
def on_closing():
    for pwm in pwms:
        pwm.stop()
    GPIO.cleanup()
    root.destroy()

root.protocol("WM_DELETE_WINDOW", on_closing)
root.mainloop()
