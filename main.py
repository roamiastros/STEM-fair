import crackTime
import subprocess
from pathlib import Path

current_path = Path(__file__).resolve().parent

def check_password_lists_bulk(passwords, wordlist, check_speed):
    subprocess.run(f"./check_password -2 {passwords} {wordlist}", cwd=current_path)

    with open("ouput.txt", "r") as input:
         with open("stage2.txt", "w") as stage2:
              with open("pythonoutput.txt", "w") as output:
                for line in input:
                    if (line[len(line)-2] == "-"):
                        stage2.write(line[:len(line)-3]+"\n")
                    else:
                        output.write(f"{line}\n")

    command=subprocess.run(f"hashcat -m 99999 -a 0 stage2.txt {wordlist} -r rules/best64.rule -o temp2.txt --outfile-format=2", shell=True)

    with open("temp2.txt", "r") as temp:
        with open("pythonoutput.txt", "w") as output:
            with open("stage2.txt", "r") as stage2:

                for stageline in stage2:

                    password = stageline.rstrip("\r\n")

                    temp.seek(0)
                    
                    if any(line.rstrip("\r\n") == password for line in temp):   #1 means fonud in dictionary, 2 means found in rules, 3 means not found followed by seconds to crak
                        output.write(f"{password} 2\n")
                    else:
                        output.write(f"{password} 3 {crackTime.estimate_time(password)}\n")
