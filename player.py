import pygame
from mutagen.mp3 import MP3
import random
from utils import format_time, update_album_art

class PlayerController:
    def __init__(self, ui, playlist_manager):
        self.ui = ui
        self.playlist_manager = playlist_manager
        self.paused = False
        self.current_song_length = 0
        self.seek_offset = 0
        self.shuffle_mode = False
        self.repeat_mode = False

    def play_selected_song(self):
        if not self.ui.playlist_box.curselection():
            return
        idx = self.ui.playlist_box.curselection()[0]
        playlist = self.playlist_manager.playlist
        if not playlist:
            return
        path = playlist[idx]
        try:
            pygame.mixer.music.load(path)
            pygame.mixer.music.play()
            audio = MP3(path)
            self.current_song_length = audio.info.length
            tags = audio.tags or {}
            title = tags.get("TIT2", "Unknown")
            artist = tags.get("TPE1", "Unknown")
            self.paused = False
            self.seek_offset = 0
            self.ui.song_info_label.config(text=f"Playing: {title} - {artist}")
            self.ui.total_duration_label.config(text=format_time(self.current_song_length))
            update_album_art(path, self.ui.album_art_label)
            self.update_progress()
        except Exception as e:
            self.ui.song_info_label.config(text=f"Error: {str(e)}")

    def pause_music(self):
        if self.paused:
            pygame.mixer.music.unpause()
            self.paused = False
        else:
            pygame.mixer.music.pause()
            self.paused = True

    def stop_music(self):
        pygame.mixer.music.stop()
        self.ui.playlist_box.selection_clear(0, 'end')
        self.ui.song_info_label.config(text="Stopped")

    def next_song(self):
        playlist = self.playlist_manager.playlist
        if not playlist:
            return
        try:
            idx = self.ui.playlist_box.curselection()[0]
        except IndexError:
            idx = -1
        if self.shuffle_mode:
            idx = random.randint(0, len(playlist) - 1)
        else:
            idx = (idx + 1) % len(playlist)
        self.ui.playlist_box.selection_clear(0, 'end')
        self.ui.playlist_box.selection_set(idx)
        self.play_selected_song()

    def previous_song(self):
        playlist = self.playlist_manager.playlist
        if not playlist:
            return
        try:
            idx = self.ui.playlist_box.curselection()[0]
        except IndexError:
            idx = 0
        idx = (idx - 1) % len(playlist)
        self.ui.playlist_box.selection_clear(0, 'end')
        self.ui.playlist_box.selection_set(idx)
        self.play_selected_song()

    def update_progress(self):
        if self.current_song_length <= 0:
            return
        if pygame.mixer.music.get_busy():
            pos = pygame.mixer.music.get_pos() / 1000
            current = pos + self.seek_offset
            if current >= self.current_song_length:
                if self.repeat_mode:
                    self.play_selected_song()
                else:
                    self.next_song()
                return
            self.ui.elapsed_time_label.config(text=format_time(current))
            self.ui.progress_bar.config(value=(current / self.current_song_length) * 100)
            self.ui.root.after(1000, self.update_progress)
        else:
            if not self.paused and pygame.mixer.music.get_pos() == -1:
                if self.repeat_mode:
                    self.play_selected_song()
                else:
                    self.next_song()

    def seek_song(self, event):
        if self.current_song_length <= 0:
            return
        width = self.ui.progress_bar.winfo_width()
        click_x = event.x
        percent = click_x / width
        seek_time = self.current_song_length * percent
        self.seek_offset = seek_time
        pygame.mixer.music.play(start=seek_time)
        self.ui.progress_bar.config(value=percent * 100)
        self.ui.elapsed_time_label.config(text=format_time(seek_time))

    def toggle_shuffle(self):
        self.shuffle_mode = not self.shuffle_mode
        self.ui.update_toggle_buttons()

    def toggle_repeat(self):
        self.repeat_mode = not self.repeat_mode
        self.ui.update_toggle_buttons()
