# Minecraft LCE Toolkt

This project uses the working PySide6 script as the base and moves the main layouts into `.ui` files:

- `ui/launcher.ui`
- `ui/explorer.ui`
- `ui/atlas_editor.ui`

Core logic is kept in Python modules:
- `mctool/launcher.py`
- `mctool/explorer.py`
- `mctool/atlas.py`
- `mctool/widgets.py`
- `mctool/core.py`

Open `MinecraftModdingTool.pyproject` in Qt Creator.

BASE.zip handling:
- The Java To Legacy Converter now auto-detects BASE.zip in the project root or assets folder.
- If it cannot find BASE.zip automatically, it will ask you to choose it.
- The chosen BASE.zip path is remembered for the session.
