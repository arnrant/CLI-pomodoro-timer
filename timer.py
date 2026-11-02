import subprocess
import os

os.system('cls' if os.name == 'nt' else 'clear')
print("Terminal Pomodoro timer")
print("Q to skip block/break")
print()
study_block = input("Study block lenght in minutes: ")
short_break = input("Short break lenght in minutes: ")
long_break = input("Long break lenght in minutes: ")
print()

start = input("start session? Y/N: ")
if start == "Y":
	repeat = True
	while repeat == True:
		int_study_block = int(study_block)
		
		subprocess.run(["termdown", f"{study_block}m", "-T", "study"]) 
		subprocess.run(["termdown", f"{short_break}m", "-T", "break"]) 
		
		subprocess.run(["termdown", f"{study_block}m", "-T", "study"]) 
		subprocess.run(["termdown", f"{short_break}m", "-T", "break"]) 
		
		subprocess.run(["termdown", f"{study_block}m", "-T", "study"]) 
		subprocess.run(["termdown", f"{short_break}m", "-T", "break"]) 
		
		subprocess.run(["termdown", f"{study_block}m", "-T", "study"]) 
		subprocess.run(["termdown", f"{long_break}m", "-T", "break"]) 
		
		repeat_input = input("Repeat session? Y/N: ")
		if repeat_input != "Y":
			repeat = False
			
