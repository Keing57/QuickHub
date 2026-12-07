# QuickHub

QuickHub is a lightweight desktop application built with Python and PyQt5 that combines a customizable local program launcher with a web series episode tracker in a single dark-themed interface.

## Features

### PC Program Launcher
- **Broad File Support:** Launches `.exe`, `.py`, `.pyw`, `.bat`, `.cmd`, `.ps1`, `.jar`, `.ahk`, and other system-associated files directly without opening scripts in a text editor.
- **Flexible Working Directory:** Configure programs to run in their own folder or prompt for a target working directory on every launch (remembers the last selected directory).
- **Command-Line Arguments:** Pass optional startup parameters to any executable or script.
- **Drag and Drop:** Drag any file directly onto the PC Programs view to pre-fill and add a new tile.
- **Live Search:** Filter programs by name or file path in real time.

### Web Series Tracker
- **Series and Episode Organization:** Group episode links under dedicated series cards with progress bars and watched counters.
- **Watch Status Tracking:** Automatically mark episodes as watched when opened, or toggle the auto-mark mode off to manage watched status manually via tile checkboxes.
- **Quick Resume:** Use the Next button inside any series to launch the first unwatched episode immediately.
- **Progress Reset:** Clear watch history for an entire series with a single confirmation.

### Interface and Customization
- **Multi-Language Support:** Built-in English (default), Hungarian, and German translations selectable from the settings menu and persisted automatically.
- **Tile Editing:** Right-click or long-press (left-click and hold) any tile to edit its properties or delete it.
- **Custom Icons:** Assign custom images (`.png`, `.jpg`, `.ico`, `.webp`) to individual tiles and the application window via the settings dialog, or rely on automatically generated monogram badges.
- **Local Persistence:** Automatically saves all entries and settings to `launcher_data.json` in the application directory.

## Requirements

- Python 3.8 or higher
- PyQt5

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/QuickHub.git
   cd QuickHub
   ```

2. Install the required dependency:
   ```bash
   pip install PyQt5
   ```

3. Run the application:
   ```bash
   python hub.py
   ```

## Building a Standalone Executable (Windows)

To package QuickHub into a single `.exe` file with a custom icon:

```bash
pip install pyinstaller pillow
pyinstaller --onefile --windowed --icon=icon.png --name QuickHub hub.py
```

The compiled executable will be created in the `dist` directory. When running as a standalone executable, `launcher_data.json` is stored next to `QuickHub.exe`.

## Configuration

All application data is stored locally in `launcher_data.json`. If you fork or modify this repository, add `launcher_data.json` to your `.gitignore` file to avoid committing personal file paths and links.

## License

MIT License
