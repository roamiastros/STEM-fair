import string
import random

def random_password(num_char):
    password = str
    for i in range(0, num_char):
        password = password + str(string.printable[random.random(0, len(string.printable))])
    return password