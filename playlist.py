import os
import json
from tkinter import filedialog
import tkinter as tk

class PlaylistManager:
    def __init__(self, ui):
        self.ui = ui
        self.playlist = []

    def add_song(self):
        song_path = filedialog.askopenfilename(filetypes=[("Audio", "*.mp3 *.wav *.ogg")])
        if song_path and song_path not in self.playlist:
            self.playlist.append(song_path)
            self.ui.playlist_box.insert(tk.END, os.path.basename(song_path))

    def add_folder(self):
        folder = filedialog.askdirectory()
        if folder:
            for file in os.listdir(folder):
                if file.endswith((".mp3", ".wav", ".ogg")):
                    full_path = os.path.join(folder, file)
                    if full_path not in self.playlist:
                        self.playlist.append(full_path)
                        self.ui.playlist_box.insert(tk.END, file)

    def remove_song(self):
        try:
            index = self.ui.playlist_box.curselection()[0]
            self.ui.playlist_box.delete(index)
            self.playlist.pop(index)
        except IndexError:
            pass

    def save_playlist(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json")]
        )
        if path:
            if not path.lower().endswith(".json"):
                path += ".json"
            with open(path, "w") as f:
                json.dump(self.playlist, f)

    def load_playlist(self):
        path = filedialog.askopenfilename(filetypes=[("JSON", "*.json")])
        if path:
            with open(path, "r") as f:
                self.playlist = json.load(f)
                self.ui.playlist_box.delete(0, tk.END)
                for song in self.playlist:
                    self.ui.playlist_box.insert(tk.END, os.path.basename(song))
