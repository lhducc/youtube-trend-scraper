from .define import *

class App():
    def __init__(self, windows):
        windows.geometry("{}x{}+{}+{}".format(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_POSITION_RIGHT, WINDOW_POSITION_DOWN))
        windows.title("Youtube Trending Scraper")
        windows.iconbitmap(os.path.join(PATH_IMAGES, "golang.ico"))
        # windows['background'] = COLOR_PINK
        # windows.resizable(False, False)