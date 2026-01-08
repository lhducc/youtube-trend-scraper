from tkinter import messagebox, filedialog
from core.services.youtube import search_with_fallback_days
from core.services.excel import export_videos_to_excel
from core.services.video_repository import save_videos
from .preview_popup import open_video_preview
import os 
from pymongo.errors import ServerSelectionTimeoutError




class AppController:
    PAGE_SIZE = 50

    def __init__(self, ui, api_key):
        self.ui = ui
        self.api_key = api_key
        self.current_videos = []
        self.current_page = 1
        self._bind_events()

    def _bind_events(self):
        self.ui.btn_search.config(command=self.on_search)
        self.ui.entry_keyword.bind("<Return>", self.on_search)

        self.ui.btn_choose_excel.config(command=self.on_choose_excel)
        self.ui.btn_export_excel.config(command=self.on_export_excel)
        self.ui.btn_save_db.config(command=self.on_save_db)

        self.ui.btn_first.config(command=self.goto_first)
        self.ui.btn_prev.config(command=self.goto_prev)
        self.ui.btn_next.config(command=self.goto_next)
        self.ui.btn_last.config(command=self.goto_last)

        self.ui.tree.bind("<Double-1>", self.on_row_double_click)

    # ================= SEARCH =================
    def on_search(self, event=None):
        keyword = self.ui.entry_keyword.get().strip()
        if not keyword:
            messagebox.showerror("Lỗi", "Chưa nhập từ khóa")
            return

        if not self.api_key:
            messagebox.showerror("Thiếu API KEY", "Chưa set YOUTUBE_API_KEY")
            return

        limit = int(self.ui.var_limit.get())
        region = self.ui.var_region.get().strip().upper()

        try:
            self.current_videos = search_with_fallback_days(
                api_key=self.api_key,
                keyword=keyword,
                region_code=region,
                limit=limit
            )
            self.current_page = 1
            self.render_table()
        except Exception as e:
            messagebox.showerror("Lỗi gọi YouTube API", str(e))

    # ================= TABLE =================
    def render_table(self):
        tree = self.ui.tree
        tree.delete(*tree.get_children())

        start = (self.current_page - 1) * self.PAGE_SIZE
        end = start + self.PAGE_SIZE

        for i, v in enumerate(self.current_videos[start:end], start=start + 1):
            tree.insert("", "end", values=(
                i,
                v.published_at.replace("T", " ").replace("Z", ""),
                v.title,
                f"{v.views:,}",
                v.channel,
                f"{v.score:.2f}",
                v.link
            ))

        total = len(self.current_videos)
        total_pages = max(1, (total + self.PAGE_SIZE - 1) // self.PAGE_SIZE)
        self.ui.lbl_page_info.config(
            text=f"Trang {self.current_page}/{total_pages} – Tổng {total} videos"
        )

    # ================= EXPORT =================
    def on_choose_excel(self):
        folder = filedialog.askdirectory(
            title="Chọn thư mục lưu file Excel"
        )

        if not folder:
            return  

        file_name = "youtube_trending.xlsx"
        path = os.path.normpath(os.path.join(folder, file_name))

        self.ui.entry_excel_path.delete(0, "end")
        self.ui.entry_excel_path.insert(0, path)

    def on_export_excel(self):
        if not self.current_videos:
            messagebox.showwarning("Chưa có dữ liệu", "Bạn chưa search dữ liệu.")
            return

        path = self.ui.entry_excel_path.get().strip()
        if not path:
            messagebox.showerror("Thiếu đường dẫn", "Chưa chọn đường dẫn Excel.")
            return

        try:
            saved = export_videos_to_excel(self.current_videos, path)
            messagebox.showinfo("OK", f"Đã xuất Excel:\n{saved}")
        except Exception as e:
            messagebox.showerror("Xuất Excel lỗi", str(e))

    # ================= SAVE DB =================
    def on_save_db(self):
        if not self.current_videos:
            messagebox.showwarning("Chưa có dữ liệu", "Bạn chưa search dữ liệu.")
            return

        try:
            count = save_videos(
                videos=self.current_videos,
                keyword=self.ui.entry_keyword.get().strip(),
                region=self.ui.var_region.get().strip().upper()
            )
            messagebox.showinfo("Lưu thành công", f"Đã lưu {count} video.")
        
        except ServerSelectionTimeoutError:
            messagebox.showerror(
                "Không kết nối được MongoDB", 
                "Vui lòng kiểm tra cấu hình kết nối database."
            )

        except PyMongoError as e:
            # Bắt các lỗi khác liên quan MongoDB, hiện log thực tế
            messagebox.showerror("Lỗi lưu DB", "Không thể lưu dữ liệu. Vui lòng thử lại sau.")
        
        except Exception as e:
            # Bắt các lỗi ngoài MongoDB, để tránh crash app
            messagebox.showerror("Lỗi lưu DB",  "Có lỗi xảy ra. Vui lòng thử lại.")

    # ================= PAGINATION =================
    def goto_first(self):
        self.current_page = 1
        self.render_table()

    def goto_prev(self):
        if self.current_page > 1:
            self.current_page -= 1
            self.render_table()

    def goto_next(self):
        if self.current_page * self.PAGE_SIZE < len(self.current_videos):
            self.current_page += 1
            self.render_table()

    def goto_last(self):
        self.current_page = max(
            1,
            (len(self.current_videos) + self.PAGE_SIZE - 1) // self.PAGE_SIZE
        )
        self.render_table()

    # ================= PREVIEW =================
    def on_row_double_click(self, event):
        selected = self.ui.tree.focus()
        if not selected:
            return

        idx = int(self.ui.tree.item(selected, "values")[0]) - 1
        if idx < 0 or idx >= len(self.current_videos):
            return

        open_video_preview(self.current_videos[idx])
