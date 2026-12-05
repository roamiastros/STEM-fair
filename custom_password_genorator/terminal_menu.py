# from textual.app import App
# from textual.widgets import Button, Static
# from textual.containers import ComposeResult

# class CounterApp(App):
#     def compose(self) -> ComposeResult:
#         yield Static("0", id="count")
#         yield Button("Add one", id="add")
#         yield Button("Reset", id="reset")

#     def on_button_pressed(self, event: Button.Pressed) -> None:
#         pass

# Source - https://stackoverflow.com/a/70520442
# Posted by name, modified by community. See post 'Timeline' for change history
# Retrieved 2026-12-03, License - CC BY-SA 4.0

import curses

# define the menu function
def menu(title, classes, color='white'):
  # define the curses wrapper
  def character(stdscr,):
    attributes = {}
    # stuff i copied from the internet that i'll put in the right format later
    icol = {
      1:'red',
      2:'green',
      3:'yellow',
      4:'blue',
      5:'magenta',
      6:'cyan',
      7:'white'
    }
    # put the stuff in the right format
    col = {v: k for k, v in icol.items()}

    # declare the background color

    bc = curses.COLOR_BLACK

    # make the 'normal' format
    curses.init_pair(1, 7, bc)
    attributes['normal'] = curses.color_pair(1)


    # make the 'highlighted' format
    curses.init_pair(2, col[color], bc)
    attributes['highlighted'] = curses.color_pair(2)


    # handle the menu
    c = 0
    option = 0
    while c != 10:

        stdscr.erase() # clear the screen (you can erase this if you want)

        # add the title
        stdscr.addstr(f"{title}\n", curses.color_pair(1))

        # add the options
        for i in range(len(classes)):
            # handle the colors
            if i == option:
                attr = attributes['highlighted']
            else:
                attr = attributes['normal']
            
            # actually add the options

            stdscr.addstr(f'> ', attr)
            stdscr.addstr(f'{classes[i]}' + '\n', attr)
        c = stdscr.getch()

        # handle the arrow keys
        if c == curses.KEY_UP and option > 0:
            option -= 1
        elif c == curses.KEY_DOWN and option < len(classes) - 1:
            option += 1
    return option
  return curses.wrapper(character)

def number_scrole(title, range):
    def character2(stdscr,):
        attributes = {}
        # stuff i copied from the internet that i'll put in the right format later
        icol = {
        1:'red',
        2:'green',
        3:'yellow',
        4:'blue',
        5:'magenta',
        6:'cyan',
        7:'white'
        }
        # put the stuff in the right format
        col = {v: k for k, v in icol.items()}

        # declare the background color

        bc = curses.COLOR_BLACK

        # make the 'normal' format
        curses.init_pair(1, 7, bc)
        attributes['normal'] = curses.color_pair(1)


        # handle the menu
        val = 10
        c = 0
        while c != 10:

            c = stdscr.getch()

            stdscr.erase() # clear the screen (you can erase this if you want)

            # add the title
            stdscr.addstr(f"{title}\n", curses.color_pair(1))

            # handle the arrow keys
            if c == curses.KEY_UP and val < range[1]:
                val += 1
            elif c == curses.KEY_DOWN and val > range[0]:
                val -= 1

            stdscr.addstr(f"|{val}|")

        return val
    return curses.wrapper(character2)

# ----- Testing Ground -----

# print(f"output:", menu('TEST', ['this will return 0','this will return 1', 'this is just to show that you can do more options then just two', 'test'], 'blue'))

# password_type = menu('What type of password would you like to genorate?', ['Secure Password(EG: !9xpXU9QUaJqnicMzXs3)', 'Passphrase (EG: vee-mama-answer)'], 'green')
# print(password_type)

# print(number_scrole('TEST', (0 ,10)))