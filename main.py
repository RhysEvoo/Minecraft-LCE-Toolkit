import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QIcon
from mctool.core import set_windows_app_id, app_icon_path
from mctool.launcher import LauncherWindow

def main():
    set_windows_app_id()
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon(app_icon_path()))
    app.setApplicationDisplayName("Minecraft Modding Tool")
    window = LauncherWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
