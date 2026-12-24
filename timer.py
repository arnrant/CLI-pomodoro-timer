import subprocess
import os
import sys

def ask_number(question):
    while True:
        answer = input(question)
        if answer.isdecimal() and int(answer) > 0:
            return int(answer)
        print("Please enter a whole number above 0")

def timer(minutes, title):
    code = "from termdown.cli import main; main()"
    subprocess.run([sys.executable, "-c", code, f"{minutes}m", "-T", title])

os.system("cls" if os.name == "nt" else "clear")

print("===== Terminal Pomodoro timer =====")
print("Q to skip block/break")
print()

study = ask_number("Study block length in minutes: ")
short_break = ask_number("Short break length in minutes: ")
long_break = ask_number("Long break length in minutes: ")
blocks = ask_number("Number of study blocks: ")

answer = input("Start session? y/n: ")

while answer.lower() == "y":
    for i in range(blocks):
        timer(study, "study")

        if i == blocks - 1:
            timer(long_break, "break")
        else:
            timer(short_break, "break")

    answer = input("Repeat session? y/n: ")