import sys
import ctypes

# Windows taskbar ID
if sys.platform == "win32":
    ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(
        "com.yourname.fileorganizer"
    )


# QT Imports
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QPushButton,
    QLabel,
    QLineEdit,
    QCheckBox,
    QTextEdit,
    QFileDialog,
    QMessageBox,
    QVBoxLayout,
    QHBoxLayout,
)

from fileOrganizer import organize


class FileOrganizerGUI(QMainWindow):
    def __init__(self):
        super().__init__()


        self.setWindowTitle("File Organizer")
        self.setFixedSize(600, 350)

        central = QWidget(self)
        self.setCentralWidget(central)

        layout = QVBoxLayout(central)

        label = QLabel("Target Folder:")
        self.folder_input = QLineEdit()
        browse_btn = QPushButton("Browse")
        browse_btn.clicked.connect(self.browse_folder)

        row = QHBoxLayout()
        row.addWidget(self.folder_input)
        row.addWidget(browse_btn)

        self.dry_run_checkbox = QCheckBox("Dry Run (Preview only)")
        run_btn = QPushButton("Run Organizer")
        run_btn.clicked.connect(self.run_organizer)

        self.output = QTextEdit()
        self.output.setReadOnly(True)

        layout.addWidget(label)
        layout.addLayout(row)
        layout.addWidget(self.dry_run_checkbox)
        layout.addWidget(run_btn)
        layout.addWidget(self.output)

    def browse_folder(self):
        folder = QFileDialog.getExistingDirectory(self, "Select Folder")
        if folder:
            self.folder_input.setText(folder)

    def run_organizer(self):
        path = self.folder_input.text().strip()
        if not path:
            QMessageBox.warning(self, "Error", "Select a folder")
            return

        self.output.clear()
        sys.stdout = self
        organize(path, dryRun=self.dry_run_checkbox.isChecked())
        sys.stdout = sys.__stdout__

    def write(self, text):
        if text.strip():
            self.output.append(text.rstrip())

    def flush(self):
        pass


def main():
    app = QApplication(sys.argv)


    window = FileOrganizerGUI()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
