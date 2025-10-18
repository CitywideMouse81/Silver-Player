import tkinter as tk
from tkinter import ttk
import pygame
from themes import light_theme, dark_theme
from playlist import PlaylistManager
from player import PlayerController

class SilverPlayerUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Silver Player")
        self.root.geometry("1000x600")
        pygame.mixer.init()
        self.style = ttk.Style()

        self.current_theme_name = "light"
        self._setup_ui()
        self.playlist_manager = PlaylistManager(self)
        self.player = PlayerController(self, self.playlist_manager)
        self._setup_menus()
        self._bind_shortcuts()
        self.apply_theme(light_theme)

    def _setup_ui(self):
        self.menubar = tk.Menu(self.root)
        self.root.config(menu=self.menubar)

        self.main_frame = tk.Frame(self.root)
        self.main_frame.pack(fill=tk.BOTH, expand=True)

        self.playlist_frame = tk.Frame(self.main_frame)
        self.album_frame = tk.Frame(self.main_frame, width=240, height=240, bg='black')
        self.controls_frame = tk.Frame(self.root)
        self.status_frame = tk.Frame(self.root)

        self.playlist_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.album_frame.pack(side=tk.LEFT, padx=10, pady=10)
        self.controls_frame.pack(side=tk.BOTTOM, fill=tk.X, pady=5)
        self.status_frame.pack(side=tk.BOTTOM, fill=tk.X)

        self.playlist_scrollbar = tk.Scrollbar(self.playlist_frame)
        self.playlist_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        self.playlist_box = tk.Listbox(
            self.playlist_frame,
            yscrollcommand=self.playlist_scrollbar.set,
            bg="black", fg="white", selectbackground="gray", selectforeground="white"
        )
        self.playlist_box.pack(fill=tk.BOTH, expand=True)
        self.playlist_scrollbar.config(command=self.playlist_box.yview)

        self.album_art_label = tk.Label(self.album_frame, bg='black')
        self.album_art_label.pack(padx=10, pady=10)

        self.remove_song_btn = tk.Button(self.controls_frame, text="Remove", command=None)
        self.prev_btn = tk.Button(self.controls_frame, text="◀◀", command=None)
        self.play_btn = tk.Button(self.controls_frame, text="▶", command=None)
        self.pause_btn = tk.Button(self.controls_frame, text="❚❚", command=None)
        self.stop_btn = tk.Button(self.controls_frame, text="■", command=None)
        self.next_btn = tk.Button(self.controls_frame, text="▶▶", command=None)
        self.shuffle_btn = tk.Button(self.controls_frame, text="🔀 Shuffle", command=None)
        self.repeat_btn = tk.Button(self.controls_frame, text="🔁 Repeat", command=None)
        self.theme_btn = tk.Button(self.controls_frame, text="🌙 Theme", command=self.toggle_theme)

        for btn in [self.remove_song_btn, self.prev_btn, self.play_btn, self.pause_btn, self.stop_btn, self.next_btn,
                    self.shuffle_btn, self.repeat_btn, self.theme_btn]:
            btn.pack(side=tk.LEFT, padx=5)

        def set_volume(val): pygame.mixer.music.set_volume(float(val))
        self.volume_slider = ttk.Scale(self.controls_frame, from_=0.0, to=1.0, orient=tk.HORIZONTAL,
                                       command=set_volume, length=150)
        self.volume_slider.set(1.0)
        self.volume_slider.pack(side=tk.RIGHT, padx=10)

        self.progress_bar = ttk.Progressbar(self.status_frame, orient=tk.HORIZONTAL, mode='determinate', maximum=100)
        self.progress_bar.pack(fill=tk.X, expand=True, padx=5, pady=5)
        self.progress_bar.bind("<Button-1>", self._handle_seek)

        label_frame = tk.Frame(self.status_frame)
        label_frame.pack(fill=tk.X, expand=True, padx=5)
        self.total_duration_label = tk.Label(label_frame, text="00:00", anchor=tk.W)
        self.separator_label = tk.Label(label_frame, text="/")
        self.elapsed_time_label = tk.Label(label_frame, text="00:00", anchor=tk.E)
        for w in [self.total_duration_label, self.separator_label, self.elapsed_time_label]:
            w.pack(side=tk.RIGHT)

        self.song_info_label = tk.Label(self.status_frame, text="Welcome to Silver Player", relief=tk.SUNKEN, anchor=tk.W)
        self.song_info_label.pack(side=tk.RIGHT, fill=tk.X, expand=True)

    def _setup_menus(self):
        file_menu = tk.Menu(self.menubar, tearoff=0)
        file_menu.add_command(label="Add Song", command=self.playlist_manager.add_song)
        file_menu.add_command(label="Add Folder", command=self.playlist_manager.add_folder)
        file_menu.add_separator()
        file_menu.add_command(label="Load Playlist", command=self.playlist_manager.load_playlist)
        file_menu.add_command(label="Save Playlist", command=self.playlist_manager.save_playlist)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        self.menubar.add_cascade(label="File", menu=file_menu)

        help_menu = tk.Menu(self.menubar, tearoff=0)
        help_menu.add_command(label="About", command=self.show_about_window)
        self.menubar.add_cascade(label="Help", menu=help_menu)

        # Bind commands now buttons exist
        self.remove_song_btn.config(command=self.playlist_manager.remove_song)
        self.prev_btn.config(command=self.player.previous_song)
        self.play_btn.config(command=self.player.play_selected_song)
        self.pause_btn.config(command=self.player.pause_music)
        self.stop_btn.config(command=self.player.stop_music)
        self.next_btn.config(command=self.player.next_song)
        self.shuffle_btn.config(command=self.player.toggle_shuffle)
        self.repeat_btn.config(command=self.player.toggle_repeat)

    def _bind_shortcuts(self):
        self.root.bind("<space>", lambda e: self.player.pause_music())
        self.root.bind("<Right>", lambda e: self.player.next_song())
        self.root.bind("<Left>", lambda e: self.player.previous_song())
        self.root.bind("s", lambda e: self.player.toggle_shuffle())
        self.root.bind("r", lambda e: self.player.toggle_repeat())
        self.root.bind("x", lambda e: self.player.stop_music())

    def apply_theme(self, theme):
        self.root.config(bg=theme["bg"])
        for frame in [self.main_frame, self.playlist_frame, self.album_frame, self.controls_frame, self.status_frame]:
            frame.config(bg=theme["frame_bg"])
        self.album_frame.config(bg=theme["frame_bg"])
        self.album_art_label.config(bg=theme["frame_bg"])
        self.playlist_box.config(
            bg=theme["listbox_bg"], fg=theme["listbox_fg"],
            selectbackground=theme["select_bg"], selectforeground=theme["select_fg"],
            highlightbackground=theme["frame_bg"], highlightcolor=theme["frame_bg"]
        )
        for lbl in [self.song_info_label, self.elapsed_time_label, self.total_duration_label, self.separator_label]:
            lbl.config(bg=theme["frame_bg"], fg=theme["fg"])
        self.separator_label.master.config(bg=theme["frame_bg"])
        for btn in [
            self.remove_song_btn, self.prev_btn, self.play_btn, self.pause_btn, self.stop_btn,
            self.next_btn, self.shuffle_btn, self.repeat_btn, self.theme_btn
        ]:
            btn.config(bg=theme["button_bg"], fg=theme["button_fg"], activebackground=theme["button_active_bg"])
        self.style.theme_use('default')
        self.style.configure("Custom.Horizontal.TProgressbar",
                             troughcolor=theme["frame_bg"],
                             background=theme["progress_fg"],
                             bordercolor=theme["frame_bg"],
                             lightcolor=theme["progress_fg"],
                             darkcolor=theme["progress_fg"],
                             thickness=10)
        self.progress_bar.config(style="Custom.Horizontal.TProgressbar")
        self.style.configure("TScale",
                             background=theme["slider_active"],
                             troughcolor=theme["slider_trough"])
        self.volume_slider.config(style="TScale")
        self.update_toggle_buttons()

    def toggle_theme(self):
        if self.current_theme_name == "light":
            self.current_theme_name = "dark"
            self.apply_theme(dark_theme)
        else:
            self.current_theme_name = "light"
            self.apply_theme(light_theme)

    def update_toggle_buttons(self):
        from themes import dark_theme, light_theme
        theme = dark_theme if self.current_theme_name == "dark" else light_theme
        self.shuffle_btn.config(bg=theme["button_active_state"] if self.player.shuffle_mode else theme["button_bg"])
        self.repeat_btn.config(bg=theme["button_active_state"] if self.player.repeat_mode else theme["button_bg"])

    def _handle_seek(self, event):
        self.player.seek_song(event)

    def show_about_window(self):
        from themes import dark_theme, light_theme
        theme = dark_theme if self.current_theme_name == "dark" else light_theme
        about = tk.Toplevel(self.root)
        about.title("About Silver Player")
        about.geometry("300x150")
        about.config(bg=theme["bg"])
        tk.Label(about, text="Silver Player\nVersion 1.0", bg=theme["bg"], fg=theme["fg"]).pack(pady=20)
        tk.Button(about, text="OK", command=about.destroy,
                  bg=theme["button_bg"], fg=theme["button_fg"],
                  activebackground=theme["button_active_bg"]).pack()
