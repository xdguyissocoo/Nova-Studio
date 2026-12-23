# Nova Studio

Creative productivity suite for modern workflows.

## Overview

Nova Studio is a modular desktop application for creative work, including image editing,
vector graphics, video processing, audio editing, and design tools. Built as a
cross-platform creative suite with a focus on simplicity and ease of use.

## Features

### Image Editing
- Import and manipulate raster images
- Apply filters (grayscale, sepia, blur, sharpen, edge detect, emboss)
- Adjust brightness, contrast, and saturation
- Auto-enhance images
- Export in multiple formats

### Vector Graphics
- Draw shapes (rectangles, circles, lines, arrows, text)
- Adjust stroke width and colors
- Create scalable graphics
- Export as SVG format

### Video Tools
- Import video clips (MP4, AVI, MKV, MOV)
- Timeline-based editing interface
- Add transitions between clips
- Trim and combine videos
- Render and export videos

### Audio Editor
- Import audio tracks (WAV, MP3, FLAC, OGG)
- Visualize audio as waveforms
- Apply effects (fade in/out, normalize, reduce noise)
- Adjust volume levels
- Export in multiple audio formats

### Design Tools
- Multiple template presets (Poster, Social Media, Presentation, Flyer, Business Card)
- Create with custom dimensions
- Add text, shapes, and images to designs
- Export as PNG or PDF
- Drag-and-drop element placement

## Platform Support

- ✅ Linux (deb, rpm, or tar.gz distributions)
- ✅ Windows (via Python or compiled executable)
- ✅ macOS (via Python or compiled executable)

## Installation

### Linux (deb-based systems)

```bash
# Clone the repository
git clone https://github.com/xdguyissocoo/nova-studio.git

# Navigate to project directory
cd nova-studio

# Run the application
python3 main.py
```

### Alternative: Install as desktop app

```bash
# Make script executable
chmod +x main.py

# Create desktop shortcut
echo "[Desktop Entry]
Name=Nova Studio
Comment=Creative productivity suite
Exec=python3 /path/to/nova-studio/main.py
Terminal=false
Type=Application
Categories=Graphics;
" > ~/.local/share/applications/nova-studio.desktop
```

### Windows

```cmd
git clone https://github.com/xdguyissocoo/nova-studio
cd nova-studio
python main.py
```

### macOS

```bash
git clone https://github.com/xdguyissocoo/nova-studio
cd nova-studio
python3 main.py
```

## Development

```bash
# Install dependencies
pip install Pillow

# Run the application
python3 main.py
```

## Project Structure

```
nova-studio/
├── main.py              # Main application entry point
├── modules/             # Individual tool modules
│   ├── photo_editor.py  # Image editing
│   ├── vector_graphics.py  # Vector drawing
│   ├── video_editor.py   # Video editing
│   ├── audio_editor.py   # Audio editing
│   └── design_tools.py   # Design and layout tools
├── README.md            # This file
└── requirements.txt     # Dependencies
```

## Philosophy

- **Modular design**: Each tool is a separate extensible module
- **Cross-platform**: Write once, run anywhere with Python
- **Simple and intuitive**: Clean UI without overwhelming features
- **Open source**: Free to use, modify, and distribute
- **File format friendly**: Supports common formats for maximum compatibility

## License

MIT License - see the repository for full text.

## Source Code

https://github.com/xdguyissocoo/nova-studio