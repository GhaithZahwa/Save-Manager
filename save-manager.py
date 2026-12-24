import sys, os, shutil
from PyQt6.QtWidgets import QApplication, QMainWindow, QTreeView, QVBoxLayout, QHBoxLayout, QWidget, QPushButton, QFileDialog, QMessageBox, QLabel
from PyQt6.QtGui import QFileSystemModel, QPalette, QColor
from PyQt6.QtCore import Qt, QSettings, QTimer

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.settings = QSettings("PythonProject", "SaveManager")

        self.selected_file = self.settings.value("last_file", None)
        self.selected_folder = self.settings.value("last_folder", None)

        self.model = QFileSystemModel()

        self.tree = QTreeView()
        self.tree.setModel(self.model)

        self.update_tree_view()
        self.load_geometry()
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Save Manager")

        # **********TreeView**********

        self.tree.hideColumn(1)
        self.tree.hideColumn(2)
        self.tree.hideColumn(3)

        self.tree.setHeaderHidden(True)
        self.tree.setRootIsDecorated(False)

        # **********Buttons**********

        self.select_folder_button = QPushButton("Select Folder", self)
        self.select_folder_button.clicked.connect(self.select_folder)

        self.select_file_button = QPushButton("Select File", self)
        self.select_file_button.clicked.connect(self.select_file)

        self.save_button = QPushButton("Save File", self)
        self.save_button.clicked.connect(self.save_file)
        self.save_button.setShortcut("F5")

        self.load_button = QPushButton("Load File", self)
        self.load_button.clicked.connect(self.load_file)
        self.load_button.setShortcut("F9")

        # **********Labels**********

        self.folder_label = QLabel(self.selected_folder, self)
        self.file_label = QLabel(self.selected_file, self)
        self.display_label = QLabel(self)

        self.folder_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.file_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.display_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.display_label.setStyleSheet("color: #4CAF50; font-weight: bold;")

        # **********Layout**********

        button_layout = QHBoxLayout()

        button_layout.addWidget(self.load_button)
        button_layout.addWidget(self.save_button)

        master_layout = QVBoxLayout()

        master_layout.addWidget(self.select_folder_button)
        master_layout.addWidget(self.folder_label)
        master_layout.addWidget(self.select_file_button)
        master_layout.addWidget(self.file_label)
        master_layout.addWidget(self.tree)
        master_layout.addLayout(button_layout)
        master_layout.addWidget(self.display_label)
     
        # **********Container**********

        container = QWidget()
        container.setLayout(master_layout)
        self.setCentralWidget(container)

    def select_file(self):
        start_dir = os.path.dirname(self.selected_file) if self.selected_file else ""
    
        file_path, _ = QFileDialog.getOpenFileName(self, "Select a File", start_dir, "All Files (*)")

        if file_path:
            self.selected_file = file_path

            self.settings.setValue("last_file", file_path)

            self.file_label.setText(file_path)

    def select_folder(self):
        start_dir = self.selected_folder if self.selected_folder else ""
    
        folder_path = QFileDialog.getExistingDirectory(self, "Choose Folder", start_dir)

        if folder_path:
            self.selected_folder = folder_path

            self.settings.setValue("last_folder", folder_path)

            self.model.setRootPath(folder_path)
            self.tree.setRootIndex(self.model.index(folder_path))

            self.folder_label.setText(folder_path)

    def save_file(self):
        if self.selected_file:
            filename = os.path.basename(self.selected_file)

            name, extension = os.path.splitext(filename)

            destination_path = os.path.join(self.selected_folder, filename)

            counter = 1
            while os.path.exists(destination_path):
                new_filename = f"{name} {counter}{extension}"
                destination_path = os.path.join(self.selected_folder, new_filename)
                counter += 1

            shutil.copy(self.selected_file, destination_path)

            self.display_label.setText("Saved Successfully")
            QTimer.singleShot(1000, lambda: self.display_label.clear())

        else:
            QMessageBox.warning(self, "Error", "There is no file selected")

    def load_file(self):
        if self.selected_file:
            index = self.tree.currentIndex()

            if not index.isValid():
                return

            selected = self.model.filePath(index)

            destination_path = os.path.join(os.path.dirname(self.selected_file), os.path.basename(self.selected_file))

            shutil.copy(selected, destination_path)

            self.display_label.setText("Load Successfully")
            QTimer.singleShot(1000, lambda: self.display_label.clear())

        else:
            QMessageBox.warning(self, "Error", "There is no file selected")

    def update_tree_view(self):
        if self.selected_folder:

            self.model.setRootPath(self.selected_folder)
            self.tree.setRootIndex(self.model.index(self.selected_folder))

    def closeEvent(self, event):
        if event.isAccepted():
            self.settings.setValue("window_geometry", self.saveGeometry())
            self.settings.setValue("window_state", self.saveState())
            super().closeEvent(event)

    def load_geometry(self):
        geometry = self.settings.value("window_geometry")
        if geometry:
            self.restoreGeometry(geometry)

        state = self.settings.value("window_state")
        if state:
            self.restoreState(state)

def apply_dark_theme(app):

    app.setStyle("Fusion") 

    dark_palette = QPalette()

    dark_palette.setColor(QPalette.ColorRole.Window, QColor(45, 45, 45))
    dark_palette.setColor(QPalette.ColorRole.WindowText, Qt.GlobalColor.white)
    dark_palette.setColor(QPalette.ColorRole.Base, QColor(30, 30, 30))
    dark_palette.setColor(QPalette.ColorRole.AlternateBase, QColor(45, 45, 45))
    dark_palette.setColor(QPalette.ColorRole.ToolTipBase, Qt.GlobalColor.white)
    dark_palette.setColor(QPalette.ColorRole.ToolTipText, Qt.GlobalColor.white)
    dark_palette.setColor(QPalette.ColorRole.Text, Qt.GlobalColor.white)

    dark_palette.setColor(QPalette.ColorRole.Button, QColor(53, 53, 53))
    dark_palette.setColor(QPalette.ColorRole.ButtonText, Qt.GlobalColor.white)
    dark_palette.setColor(QPalette.ColorRole.BrightText, Qt.GlobalColor.red)
    dark_palette.setColor(QPalette.ColorRole.Link, QColor(42, 130, 218))

    dark_palette.setColor(QPalette.ColorRole.Highlight, QColor(42, 130, 218))
    dark_palette.setColor(QPalette.ColorRole.HighlightedText, Qt.GlobalColor.black)

    dark_palette.setColor(QPalette.ColorGroup.Disabled, QPalette.ColorRole.WindowText, QColor(127, 127, 127))
    dark_palette.setColor(QPalette.ColorGroup.Disabled, QPalette.ColorRole.Text, QColor(127, 127, 127))
    dark_palette.setColor(QPalette.ColorGroup.Disabled, QPalette.ColorRole.ButtonText, QColor(127, 127, 127))

    app.setPalette(dark_palette)

def main():
    app = QApplication([])
    apply_dark_theme(app)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()