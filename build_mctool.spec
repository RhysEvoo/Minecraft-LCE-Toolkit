# -*- mode: python ; coding: utf-8 -*-

import os
from pathlib import Path
from PyInstaller.utils.hooks import collect_all

# IMPORTANT:
# PyInstaller executes spec files without __file__ being defined.
# So use the current working directory. Run this spec from the project root.
project_root = Path.cwd()

datas = []
hiddenimports = []
binaries = []

# Collect PySide6 properly
tmp_datas, tmp_binaries, tmp_hiddenimports = collect_all("PySide6")
datas += tmp_datas
binaries += tmp_binaries
hiddenimports += tmp_hiddenimports

# Bundle common resource folders if they exist
for folder_name in ["ui", "assets", "icons", "themes", "resources"]:
    folder_path = project_root / folder_name
    if folder_path.exists():
        datas.append((str(folder_path), folder_name))

# Bundle base zip if present
for file_name in ["BASE.zip", "base.zip"]:
    file_path = project_root / file_name
    if file_path.exists():
        datas.append((str(file_path), "."))

# Bundle top-level python helper files if present
for py_name in [
    "arc_tool.py",
    "atlas.py",
    "core.py",
    "explorer.py",
    "launcher.py",
    "loc_editor.py",
    "prep_source.py",
    "texturepack_nested_editor.py",
    "uiutil.py",
    "widgets.py",
]:
    py_path = project_root / py_name
    if py_path.exists():
        datas.append((str(py_path), "."))

block_cipher = None

a = Analysis(
    ["main.py"],
    pathex=[str(project_root)],
    binaries=binaries,
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        "PySide6.scripts.deploy_lib",
    ],
    noarchive=False,
    optimize=0,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="mctool",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name="mctool",
)
