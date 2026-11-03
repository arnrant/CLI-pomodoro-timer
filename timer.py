import subprocess
import os

os.system('cls' if os.name == 'nt' else 'clear')

print("=================================")
print("=====Terminal Pomodoro timer=====")
print("=================================")
print("Q to skip block/break")
print()
study_block = input("Study block lenght in minutes: ")
short_break = input("Short break lenght in minutes: ")
long_break = input("Long break lenght in minutes: ")
study_block_num = int(input("Number of study blocks: "))
print()

start = input("start session? Y/N: ")
if start == "Y":
	repeat = True
	while repeat == True:
		int_study_block = int(study_block)
		
		for i in range(study_block_num - 1):
			subprocess.run(["termdown", f"{study_block}m", "-T", "study"]) 
			subprocess.run(["termdown", f"{short_break}m", "-T", "break"]) 
		
		subprocess.run(["termdown", f"{study_block}m", "-T", "study"]) 
		subprocess.run(["termdown", f"{long_break}m", "-T", "break"]) 
		
		repeat_input = input("Repeat session? Y/N: ")
		if repeat_input != "Y":
			repeat = False
			
