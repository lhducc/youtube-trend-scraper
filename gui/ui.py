from tkinter import *
from tkinter import ttk, font, filedialog
from .define import *

class MainUI:
    def __init__(self, root: Tk):
        self.root = root
        self._init_fonts()
        self._build()

    def _init_fonts(self):
        self.FONT_LABEL = font.Font(family="Segoe UI", size=14, weight="bold")
        self.FONT_HINT = font.Font(family="Segoe UI", size=9)
        self.FONT_BTN = font.Font(family="Segoe UI", size=11, weight="bold")
        self.FONT_ENTRY = font.Font(family="Segoe UI", size=14)

    def _build(self):
        self._build_search()
        self._build_options()
        self._build_excel_path()
        self._build_actions()
        self._build_table()
        self._build_pagination()

    def _build_search(self):
        Label(
            self.root,
            text="Keyword cần tìm:",
            font=self.FONT_LABEL,
            padx=20,
            pady=10
        ).pack(anchor=NW)

        frame = Frame(self.root)
        frame.pack(anchor=NW, padx=20, pady=(0, 14), fill=X)

        self.entry_keyword = Entry(frame, font=self.FONT_ENTRY)
        self.entry_keyword.pack(side=LEFT, expand=True, fill=X, ipady=6)

        self.btn_search = Button(
            frame,
            text="Tìm kiếm",
            font=self.FONT_BTN,
            bg=COLOR_RED,
            fg=COLOR_WHITE
        )
        self.btn_search.pack(side=LEFT, padx=10, ipady=6)

    def _build_options(self):
        frame = Frame(self.root)
        frame.pack(anchor=NW, padx=20, pady=(0, 14))

        Label(frame, text="Số lượng:", font=self.FONT_LABEL).pack(side=LEFT)

        self.var_limit = StringVar(value="10")
        ttk.Combobox(
            frame,
            textvariable=self.var_limit,
            values=("10", "20", "30", "40", "50", "100", "200", "500"),
            width=6,
            state="readonly"
        ).pack(side=LEFT, padx=(8, 20))

        Label(frame, text="Khu vực:", font=self.FONT_LABEL).pack(side=LEFT)

        self.var_region = StringVar(value="VN")
        ttk.Combobox(
            frame,
            textvariable=self.var_region,
            values=("VN", "US", "JP", "KR", "SG", "TH"),
            width=6,
            state="readonly"
        ).pack(side=LEFT, padx=8)

    def _build_excel_path(self):
        Label(
            self.root,
            text="Đường dẫn lưu Excel:",
            font=self.FONT_LABEL,
            padx=20,
            pady=6
        ).pack(anchor=NW)

        frame = Frame(self.root)
        frame.pack(anchor=NW, padx=20, fill=X)

        self.entry_excel_path = Entry(frame, font=self.FONT_ENTRY)
        self.entry_excel_path.pack(side=LEFT, expand=True, fill=X, ipady=6)

        self.btn_choose_excel = Button(
            frame,
            text="Chọn...",
            font=self.FONT_BTN
        )
        self.btn_choose_excel.pack(side=LEFT, padx=10, ipady=3)

    def _build_actions(self):
        frame = Frame(self.root)
        frame.pack(anchor=NW, padx=20, pady=(14, 0))

        self.btn_save_db = Button(
            frame,
            text="Lưu xuống DB",
            font=self.FONT_BTN,
            bg=COLOR_BLUE,
            fg=COLOR_WHITE,
            width=14
        )
        self.btn_save_db.pack(side=LEFT, padx=(0, 10), ipady=6)

        self.btn_export_excel = Button(
            frame,
            text="Xuất Excel",
            font=self.FONT_BTN,
            bg=COLOR_GREEN,
            fg=COLOR_WHITE,
            width=14
        )
        self.btn_export_excel.pack(side=LEFT, ipady=6)

    def _build_table(self):
        frame = ttk.Frame(self.root)
        frame.pack(fill=BOTH, expand=True, padx=10, pady=10)

        cols = ("STT", "date", "title", "views", "channel", "score", "link")
        self.tree = ttk.Treeview(frame, columns=cols, show="headings")

        for col in cols:
            self.tree.heading(col, text=col.capitalize())

        self.tree.pack(side=LEFT, fill=BOTH, expand=True)

        scrollbar = ttk.Scrollbar(frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side=RIGHT, fill=Y)

    def _build_pagination(self):
        frame = Frame(self.root)
        frame.pack(pady=(0, 10))

        self.btn_first = Button(frame, text="⏮ First")
        self.btn_prev = Button(frame, text="◀ Prev")

        self.lbl_page_info = Label(frame, text="Trang 0/0 – Tổng 0 videos", font=self.FONT_HINT)

        self.btn_next = Button(frame, text="Next ▶")
        self.btn_last = Button(frame, text="Last ⏭")

        self.btn_first.pack(side=LEFT, padx=4)
        self.btn_prev.pack(side=LEFT, padx=4)
        self.lbl_page_info.pack(side=LEFT, padx=12)
        self.btn_next.pack(side=LEFT, padx=4)
        self.btn_last.pack(side=LEFT, padx=4)
