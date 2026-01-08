from tkinter import *
from urllib.request import urlopen
from io import BytesIO
from PIL import Image, ImageTk
import webbrowser


def open_video_preview(video):
    popup = Toplevel()
    popup.title("Video Preview")
    popup.geometry("640x520")
    popup.resizable(False, False)

    frame = Frame(popup, padx=16, pady=16)
    frame.pack(fill=BOTH, expand=True)

    # ===== Thumbnail =====
    video_id = video.link.split("v=")[-1]
    thumb_url = f"https://img.youtube.com/vi/{video_id}/hqdefault.jpg"

    try:
        raw = urlopen(thumb_url).read()
        img = Image.open(BytesIO(raw))
        img = img.resize((480, 270))
        photo = ImageTk.PhotoImage(img)

        lbl = Label(frame, image=photo)
        lbl.image = photo
        lbl.pack(pady=(0, 12))
    except Exception as e:
        Label(frame, text=f"Không tải được thumbnail\n{e}").pack()

    # ===== Info =====
    Label(frame, text=video.title, font=("Segoe UI", 13, "bold"),
          wraplength=580, justify=LEFT).pack(anchor="w")

    Label(frame, text=f"Kênh: {video.channel}", font=("Segoe UI", 11)).pack(anchor="w", pady=(4, 0))
    Label(frame, text=f"Lượt xem: {video.views:,}", font=("Segoe UI", 11)).pack(anchor="w")
    Label(frame, text=f"Score: {video.score:.2f}", font=("Segoe UI", 11)).pack(anchor="w")

    # ===== Buttons =====
    btn_frame = Frame(frame)
    btn_frame.pack(pady=16)

    Button(
        btn_frame,
        text="Mở trên YouTube",
        width=18,
        command=lambda: webbrowser.open(video.link)
    ).pack(side=LEFT, padx=8)

    Button(
        btn_frame,
        text="Copy Link",
        width=14,
        command=lambda: popup.clipboard_append(video.link)
    ).pack(side=LEFT, padx=8)
