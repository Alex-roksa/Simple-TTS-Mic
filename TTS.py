import pyttsx3
import tkinter as tk
import threading
import pythoncom

is_speaking = False

def speak(text):
    global is_speaking
    if is_speaking or not text.strip():
        return

    def run():
        global is_speaking
        is_speaking = True
        pythoncom.CoInitialize()
        try:
            engine = pyttsx3.init()
            engine.setProperty('rate', 175)
            engine.setProperty('volume', 1.0)
            engine.say(text)
            engine.runAndWait()
        finally:
            is_speaking = False
            pythoncom.CoUninitialize()

    threading.Thread(target=run, daemon=True).start()

def send_input():
    user_text = text_box.get()
    speak(user_text)

def delete_text():
    text_box.delete(0, tk.END)

def say_hello():
    speak("Hello!")
    
def say_onesec():
    speak("One second")
    
def say_okay():
    speak("Okay")
    
def say_no():
    speak("No")
    
def say_yes():
    speak("Yes")

root = tk.Tk()
root.title("TTS Mic")
root.geometry("300x350")
root.config(bg="grey20")
root.attributes("-topmost", True)
root.resizable(False, False)

text_box = tk.Entry(
    root,
    width=22,
    font=("arial", 16),
    bg="black",
    fg="lightgrey",
    insertbackground="white"
    )
text_box.pack(pady=5)

send_button = tk.Button(root, text="Say", command=send_input)
send_button.pack(pady=5)

delete_button = tk.Button(root, text="Clear text", command=delete_text)
delete_button.pack(pady=5)

soundboard_label = tk.Label(root, text="Soundboard (Press to say)", bg="grey20", fg="lightgrey")
soundboard_label.pack(pady=2)

soundboard2_label = tk.Label(root, text="Make sure to wait for the first button you-", bg="grey20", fg="lightgrey", font=("arial", 8))
soundboard2_label.pack(pady=1)

soundboard3_label = tk.Label(root, text="pressed to finish talking before pressing another", bg="grey20", fg="lightgrey", font=("arial", 8))
soundboard3_label.pack(pady=1)

btn1 = tk.Button(root, text="Hello", command=say_hello, width=6, height=1)
btn1.pack(pady=2)

btn2 = tk.Button(root, text="One sec", command=say_onesec)
btn2.pack(pady=2)

btn3 = tk.Button(root, text="Okay", command=say_okay)
btn3.pack(pady=2)

btn4 = tk.Button(root, text="No", command=say_no)
btn4.pack(pady=2)

btn5 = tk.Button(root, text="Yes", command=say_yes)
btn5.pack(pady=2)

root.mainloop()
