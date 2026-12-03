import subprocess
import os

speed=1000
rule_toggle=True
cwd=os.getcwd()

with open("rockyou.txt") as file: # rockyou.txt is in gitignore becaus its to bit to push to cloud
    lines=sum(1 for _ in file)
with open("rules/best66.rule") as rules: # best66 is a mangling rule
    rules=sum(1 for _ in rules)

def check_password_lists(password):
    password_check = subprocess.run(f"{cwd}/check_password {password}")

    if int(password_check ==  0):
        print(f"At the speed of {speed} hashes per second, your password would take {lines/speed} seconds to crack, which is {(lines/speed)/60} minutes and {((lines/speed)/60)/60} hours")
    elif int(password_check == 1):
        if rule_toggle:
            print("Your password would not be found in a dictionary based attack")
            while True:
                use_rules = input("Would you like to atempt a rule based attack?(y or n):")
                if use_rules == "y" or "Y":
                    with open("temp2.txt", "w") as temp2:
                        temp2.write(password)
                    
                    command=subprocess.run("hashcat -m 99999 -a 0 temp2.txt rockyou.txt -r rules/best64.rule")
                    if command.returncode == 0:
                        print(f"At the speed of {speed} hashes per second, your password would take {lines*rules/speed} seconds to crack using a rules-based attack, which is {(lines*rules/speed)/60} minutes and {((lines*rules/speed)/60)/60}")
                        break
                    else:
                        print("Your password would not be found in a dictionary or rules-based attack using our wordlist")
                        break
                elif use_rules == "n" or "N":
                    break
                else:
                    print("ERORR: Unrecognised input")
    elif int(password_check == 2):
        print("error in the file, recheck check_password.cpp for the right file path") 

def estimate_time(password, check_speed):
    N=0
    for character in password:
        if character in "abcdefghijklmnopqrstuvwxyz":
            N = N + 26
    #Let's find out if this password contains uppercase characters
        if character in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            N = N + 26
    #Let's find out if this password contains number digits
        if character in "0123456789":
            N = N + 10
    #Let's find out if this password contains punctuation signs
        if character in r"!""#$%&'()*+,-./:;<=>?@[\\]^_`{|}~":
            N = N + 32
        if character in " ":
            N+=1
    
    L=len(password)
    combinations=N**L
    seconds = combinations/check_speed
    return seconds #RETURNS float

def check_password_lists_cli(password, check_speed):
    password_check = subprocess.run(f"{cwd}/check_password {password}")

    if int(password_check ==  0):
        #print(f"At the speed of {speed} hashes per second, your password would take {lines/speed} seconds to crack, which is {(lines/speed)/60} minutes and {((lines/speed)/60)/60} hours")
        return {"time":lines/check_speed, "needed":"dictionary"}
    elif int(password_check == 1):
        if rule_toggle:
            #print("Your password would not be found in a dictionary based attack")
                with open("temp2.txt", "w") as temp2:
                    temp2.write(password)
                
                command=subprocess.run("hashcat -m 99999 -a 0 temp2.txt rockyou.txt -r rules/best64.rule")
                if command.returncode == 0:
                    #print(f"At the speed of {speed} hashes per second, your password would take {lines*rules/speed} seconds to crack using a rules-based attack, which is {(lines*rules/speed)/60} minutes and {((lines*rules/speed)/60)/60}")
                    return {"time": (lines*rules)/check_speed, "needed":"rules"}
        else:
            return {"time": estimate_time(password), "needed":"bruteforce"}
        
    elif int(password_check == 2):
        # print("error in the file, recheck check_password.cpp for the right file path") 
        return {"time": -1, "needed": "error"}


def format_time(seconds): #RETURNS STRING WATCH OUT
    if seconds < 0.001:
        return "a few milliseconds"
    if seconds < 60:
        return str(int(seconds)) + " seconds" 
    minutes = seconds / 60
    if minutes < 60:
        return str(int(minutes)) + " minutes"
    hours = minutes / 60
    if hours < 24:
        return str(int(hours)) + " hours"
    days = hours / 24
    if days < 365:
        return str(int(days)) + " days"
    months = days / 30
    if months<12:
        return str(int(months)) + " months"
    years = days / 365
    return str(int(years)) + " years"

# ------ Actualy use the fuctions -------
if __name__ == "__main__":
    print(cwd)
    password_input = input("Enter Password: ")

    print(f"Using brute force methods your password would take {format_time(estimate_time(password_input))} to compleat")

    check_password_lists(password_input)