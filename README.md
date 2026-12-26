# K40 Whisperer (MarNat Fork - v0.90)

Custom fork of **K40 Whisperer 0.71** by [Scorch Works](https://www.scorchworks.com/K40whisperer/k40whisperer.html), combining improvements from multiple community forks on top of the latest 0.71 upstream release.

## Features Included

- **Base 0.71 Upstream** (`Scorch Works`): latest core features, LASER-M3 power/test-fire support, simulation mode, and bug fixes.
- **Modularized UI, Layers & Reference Points** (from `spaxxomatic/k40_whisperer_pro`):
  - Clean `ui/` package separation (panels, menu bar, dialogs).
  - DXF/SVG layer visibility controls.
  - Reference points tool.
- **Raster Image Segmentation** (from `griches/K40_Whisperer_Image_Segmentation`):
  - *Segment Raster Regions* option in Advanced Settings to skip empty space between separate raster elements.
  - Re-implemented in pure Python + Pillow (no `numpy` or `scipy` required).
- **TURBO Toolbar & Touch-Friendly UI** (from `AfBu/k40whisperer_turbo`):
  - Enlarged, color-coded buttons and `+/-` controls for jog step, speeds, and passes.
  - 3-scale jog buttons (`1x`, `10x`, `20x`) and **Frame** button (traces all 4 corners of the design).
  - **TURBO** right-side toolbar: *Fast Plot*, *Fullscreen*, quick *Advanced Settings*, *XY Store / XY Restore*, and 5 configuration preset slots + `D` (default).

## Running from Source (Python 3)

1. Install Python 3 and the required packages:
   ```powershell
   py -m pip install -r requirements.txt
   ```
2. Run the application:
   ```powershell
   py k40_whisperer.py
   ```

## Building a Windows `.exe`

To compile a standalone Windows executable (`dist\k40_whisperer.exe`):

1. Install the runtime dependencies and **PyInstaller**:
   ```powershell
   py -m pip install -r requirements.txt pyinstaller
   ```
2. Run [build_exe.bat](build_exe.bat) (from double-click or terminal):
   ```powershell
   .\build_exe.bat
   ```
3. The executable will be generated at `dist\k40_whisperer.exe`.

> **Note for K40 USB on Windows:** When running on a machine with a K40 laser cutter, ensure the `libusb-win32` driver is installed for the controller board (e.g., via Zadig) as required by upstream K40 Whisperer.

## License

This project is licensed under the **GNU General Public License v3.0** — see [gpl-3.0.txt](gpl-3.0.txt) for details.
