from textual.app import App
from textual.widgets import Button, Static
from textual.containers import ComposeResult

class CounterApp(App):
    def compose(self) -> ComposeResult:
        yield Static("0", id="count")
        yield Button("Add one", id="add")
        yield Button("Reset", id="reset")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        pass