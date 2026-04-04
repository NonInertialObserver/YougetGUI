# NOTICES

This repository depends on third-party software as listed below.

Notes:
- The **Python Packages (pip)** section reflects dependencies used when running from source.
- The **Packaging / Bundled Releases** section reflects additional components that may be included when producing stand-alone binaries (e.g., via PyInstaller).

The license identifiers and project links are provided for convenience. Some entries are collected from installed package metadata (pip), while others reference upstream documentation. For the full license text and any additional notices, please refer to each project's source distribution and/or repository.

## Python Packages (pip)

### you-get

- Project: https://you-get.org/
- Author: Mort Yao
- Version (observed): 0.4.1743
- License (reported by package): MIT

### dukpy (dependency of you-get)

- Project: https://github.com/amol-/dukpy
- Author: Alessandro Molina
- Version (observed): 0.5.1
- License (reported by package): MIT

### PySocks

- Project: https://github.com/Anorov/PySocks
- Author: Anorov
- Version (observed): 1.7.1
- License (reported by package): BSD

## Packaging / Bundled Releases (PyInstaller)

If you build a stand-alone executable using **PyInstaller**, the resulting distribution typically bundles the Python interpreter and required libraries.

### Python (bundled runtime)

- Project: https://www.python.org/
- License: Python Software Foundation License Version 2
- Reference: https://docs.python.org/3/license.html

### PyInstaller (build tool)

- Project: https://pyinstaller.org/
- Source: https://github.com/pyinstaller/pyinstaller
- License (per upstream documentation):
	- GPL 2.0 with an exception (allows bundling commercial applications)
	- Apache License 2.0 applies to a limited set of files
- Reference: https://pyinstaller.org/en/stable/license.html

### FFmpeg (bundled)

This project intends to bundle FFmpeg with binary releases built via PyInstaller.

- Project: https://ffmpeg.org/
- License: depends on the specific FFmpeg binaries you bundle (commonly LGPL/GPL; verify the exact build/distributor)
- Recommendation: include the FFmpeg license text and any required notices corresponding to the bundled build in your release artifacts.

## External Components

### Tk / Tcl (via Python's tkinter)

The GUI uses Python's `tkinter`, which relies on Tk/Tcl. The exact licensing and attribution requirements may depend on how Python/Tk/Tcl are distributed (system Python vs bundled runtime in a packaged release).

- Tk: https://www.tcl.tk/
- Note: consult the Python distribution and Tk/Tcl distribution used in your environment for the full notices.
