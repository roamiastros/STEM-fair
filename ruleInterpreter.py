class RuleInterpreter:

    def __init__(self, rule_file):
        rules=rule_file

    def doTheRules(rules, password):
        with open(rules, "r") as file:
            results = []
            for line in file:
                line = line.strip()

                result = password

                skip=[]
                current = 0

                if line[0] == "#":
                    continue

                for char in line:
                    temp=""
                    if skip:
                        if current in skip:
                            current+=1
                            continue

                    #https://hashcat.net/wiki/doku.php?id=rule_based_attack        this is what we are based on
                    
                    if char == ":":
                        pass
                    if char == "l":
                        result=result.lower()
                    if char == "u":
                        result=result.upper()
                    if char == "c":
                        result=(result.capitalize())
                    if char == "C":
                        result=result.upper()
                        result=result[0].lower()+result[1:]
                    if char == "t":
                        result=result.swapcase()
                    if char == "T":
                        skip.append(current+1)
                        result = result[:current+1] + result[current+1].swapcase() + result[current+2:]
                    if char == "r":
                        result=result[::-1]
                    if char == "d":
                        result=(result+result)
                    if char == "p": 
                        skip.append(current+1)
                        for i in range(int(line[current+1])):
                            result+=result
                    if char == "f":
                        result=(result+result[::-1])
                    if char == "{":
                        result=result[1:]+result[0]
                    if char == "}":
                        result = result[len(result)-1] + result[:len(result)-1]
                    if char == "$":
                        skip.append(current+1)
                        result = result + line[current+1]
                    if char == "^":
                        skip.append(current+1)
                        result=line[current+1] + result
                    if char == "[":
                        result=result[1:]
                    if char == "]":
                        result = result[:len(result)-1]
                    if char == "D":
                        skip.append(current+1)
                        result = result[:current+1] + result[current+2:]
                    if char == "x":
                        skip.append(current+1)
                        skip.append(current+2)
                        result = result[int(line[current+1]):int(line[current+1])+int(line[current+2])+1]   

                    
                    current+=1
                results.append(result)

