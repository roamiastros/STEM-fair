import terminal_menu as tm
import genorator

cursor_up = '\033[1A'
erase_line = '\033[2K'

password_type = tm.menu('What type of password would you like to genorate?', ['Secure Password(EG: !9xpXU9QUaJqnicMzXs3)', 'Passphrase (EG: vee-mama-answer)'], 'green')

if password_type == 0:

    num_char = tm.number_scrole('How many charicters do you want it to be?', (0, 20))
    password = genorator.random_password(num_char)

    print(password)