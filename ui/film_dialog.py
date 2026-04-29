from PySide6.QtWidgets import (
    QDialog, QVBoxLayout, QLineEdit,
    QPushButton, QLabel, QMessageBox
)
from PySide6.QtCore import Qt

class FilmDialog(QDialog):
    def __init__(self, data=None):
        super().__init__()

        self.setFixedSize(420, 420)
        self.setObjectName("filmDialog")

        layout = QVBoxLayout(self)
        layout.setContentsMargins(30, 25, 30, 25)
        layout.setSpacing(18)

        is_edit = data is not None

        if is_edit:
            self.setWindowTitle("Edit Film")
            self.title = QLabel("Edit Data Film")
        else:
            self.setWindowTitle("Tambah Film")
            self.title = QLabel("Tambah Data Film")

        self.title.setAlignment(Qt.AlignCenter)
        self.title.setObjectName("dialogTitle")

        self.judul = QLineEdit()
        self.judul.setPlaceholderText("Judul Film")

        self.genre = QLineEdit()
        self.genre.setPlaceholderText("Genre")

        self.tahun = QLineEdit()
        self.tahun.setPlaceholderText("Tahun")

        self.durasi = QLineEdit()
        self.durasi.setPlaceholderText("Durasi")

        self.deskripsi = QLineEdit()
        self.deskripsi.setPlaceholderText("Deskripsi")

        inputs = [
            self.judul,
            self.genre,
            self.tahun,
            self.durasi,
            self.deskripsi
        ]

        for input_field in inputs:
            input_field.setMinimumHeight(45)

        if is_edit:
            self.btn_save = QPushButton("Update")
        else:
            self.btn_save = QPushButton("Simpan")

        self.btn_save.setObjectName("saveBtn")
        self.btn_save.setMinimumHeight(50)

        if data:
            self.judul.setText(data["judul"])
            self.genre.setText(data["genre"])
            self.tahun.setText(data["tahun"])
            self.durasi.setText(data["durasi"])
            self.deskripsi.setText(data["deskripsi"])

        self.btn_save.clicked.connect(self.validate_input)

        layout.addWidget(self.title)

        for input_field in inputs:
            layout.addWidget(input_field)

        layout.addSpacing(10)
        layout.addWidget(self.btn_save)

    def get_data(self):
        return (
            self.judul.text(),
            self.genre.text(),
            self.tahun.text(),
            self.durasi.text(),
            self.deskripsi.text()
        )

    def validate_input(self):
        if (
            not self.judul.text().strip() or
            not self.genre.text().strip() or
            not self.tahun.text().strip() or
            not self.durasi.text().strip() or
            not self.deskripsi.text().strip()
        ):
            QMessageBox.warning(
                self,
                "Peringatan",
                "Semua field harus diisi!"
            )
            return
        self.accept()