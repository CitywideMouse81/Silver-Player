import os
import sys
from mutagen.id3 import ID3, APIC
from PIL import Image, ImageTk
from io import BytesIO

def format_time(seconds):
    minutes, seconds = divmod(int(seconds), 60)
    return f"{minutes:02d}:{seconds:02d}"

def get_resource_path(filename):
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(base_path, filename)


def update_album_art(path, album_art_label):
    try:
        audio = ID3(path)
        for tag in audio.values():
            if isinstance(tag, APIC):
                img_data = tag.data
                img = Image.open(BytesIO(img_data))
                break
        else:
            raise FileNotFoundError
    except:
        fallback_path = get_resource_path("NoAlbumCover.jpg")
        img = Image.open(fallback_path)

    img.thumbnail((400, 400))
    img = ImageTk.PhotoImage(img)
    album_art_label.config(image=img)
    album_art_label.image = img
