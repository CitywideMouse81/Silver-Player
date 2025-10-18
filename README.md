Silver Player 🎵

A feature-rich, cross-platform music player with a sleek interface, playlist management, and album art display.
✨ Features

  Audio Playback

      Supports MP3, WAV, OGG formats

      Play, pause, stop, next, previous controls

      Progress bar with click-to-seek functionality

      Volume control

  Playlist Management

      Add individual songs or entire folders

       Save and load playlists in JSON format

       Remove songs from playlist

       Shuffle and repeat modes

   Media Information

       ID3 tag reading (title, artist)

       Album art extraction and display

       Fallback "No Album Cover" image

       Song duration and progress tracking

  User Interface

      Light and dark theme support

      Keyboard shortcuts for quick control

      Responsive layout with album art display

      Professional styling with custom themes

🛠️ Installation

  Prerequisites

        Python 3.6 or higher

        Required packages (install via requirements.txt)

  Install dependencies
  bash

    pip install -r requirements.txt

Run the application
bash

    python main.py

🚀 Usage

    Adding Music: Use File menu → Add Song or Add Folder

    Playback Controls: Use buttons or keyboard shortcuts

    Playlist Management: Save/Load playlists via File menu

    Themes: Toggle between light and dark mode

    Keyboard Shortcuts:

        Space: Play/Pause

        Left/Right: Previous/Next

        S: Toggle shuffle

        R: Toggle repeat

        X: Stop

📁 Project Structure
text

    silver-player/
    ├── main.py              # Application entry point
    ├── ui.py               # Main user interface
    ├── player.py           # Music playback controller
    ├── playlist.py         # Playlist management
    ├── themes.py           # UI theme definitions
    ├── utils.py            # Utility functions (album art, etc.)
    ├── NoAlbumCover.jpg    # Fallback album art
    └── requirements.txt    # Project dependencies

🏗️ Architecture

The application uses a Model-View-Controller pattern:

    View: ui.py (Tkinter interface)

    Controller: player.py (playback logic)

    Model: playlist.py (data management)

    Utilities: themes.py, utils.py (supporting functions)

🎯 Key Features

    Cross-platform compatibility

    Modular design for easy maintenance

    Extensible architecture for adding new features

    Professional UI with theme support

    Comprehensive media format support
