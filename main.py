from tkinter import Tk
from dotenv import load_dotenv
import os

from gui.ui import MainUI
from gui.controller import AppController
from gui.app import App

def run():
    load_dotenv()
    api_key = os.getenv("YOUTUBE_API_KEY")

    root = Tk()
    App(root)
    ui = MainUI(root)
    AppController(ui, api_key)

    root.mainloop()

if __name__ == "__main__":
    run()
