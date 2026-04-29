from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QPushButton, QTableWidget, QTableWidgetItem,
    QFrame, QAbstractItemView, QHeaderView, QMessageBox
)
from PySide6.QtCore import Qt
from controllers.film_controller import FilmController
from ui.film_dialog import FilmDialog


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Manajemen Film")
        self.resize(1000, 620)

        self.controller = FilmController()

        menu_bar = self.menuBar()

        about_menu = menu_bar.addMenu("Tentang")

        about_action = about_menu.addAction("Tentang Aplikasi")
        about_action.triggered.connect(self.show_about)

        container = QWidget()
        self.setCentralWidget(container)

        main_layout = QVBoxLayout(container)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)

        header_layout = QHBoxLayout()

        self.title = QLabel("Manajemen Film")
        self.title.setObjectName("title")

        self.user = QLabel("Hi, Maulida")
        self.user.setObjectName("user")

        header_layout.addWidget(self.title)
        header_layout.addStretch()
        header_layout.addWidget(self.user)

        btn_layout = QHBoxLayout()
        btn_layout.setSpacing(15)

        self.btn_add = QPushButton("Tambah Film")
        self.btn_edit = QPushButton("Edit Film")
        self.btn_delete = QPushButton("Hapus Film")

        self.btn_add.setObjectName("add")
        self.btn_edit.setObjectName("edit")
        self.btn_delete.setObjectName("delete")

        for btn in [self.btn_add, self.btn_edit, self.btn_delete]:
            btn.setMinimumHeight(25)

        btn_layout.addWidget(self.btn_add)
        btn_layout.addWidget(self.btn_edit)
        btn_layout.addWidget(self.btn_delete)

        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(
            ["No", "Judul", "Genre", "Tahun", "Durasi", "Deskripsi"]
        )

        self.table.verticalHeader().setVisible(False)
        self.table.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.table.setSelectionMode(QAbstractItemView.SingleSelection)
        self.table.setFocusPolicy(Qt.NoFocus)
        self.table.setEditTriggers(QAbstractItemView.NoEditTriggers)

        table_header = self.table.horizontalHeader()
        table_header.setSectionResizeMode(QHeaderView.Stretch)
        table_header.setMinimumHeight(20)
        table_header.setMinimumWidth(15)

        self.table.verticalHeader().setDefaultSectionSize(15)
        self.table.setShowGrid(False)

        card = QFrame()
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(10, 10, 10, 10)

        card.setStyleSheet("""
        QFrame {
            background: rgba(255,255,255,0.55);
            border-radius: 15px;
        }
        """)

        card_layout.addWidget(self.table)

        main_layout.addLayout(header_layout)
        main_layout.addLayout(btn_layout)
        main_layout.addWidget(card)

        self.btn_add.clicked.connect(self.add_film)
        self.btn_edit.clicked.connect(self.edit_film)
        self.btn_delete.clicked.connect(self.delete_film)

        self.load_data()

    def load_data(self):
        data = self.controller.get_all_films()
        self.current_data = data
        self.table.setRowCount(len(data))

        for row, film in enumerate(data):
            nomor_item = QTableWidgetItem(str(row + 1))
            nomor_item.setTextAlignment(Qt.AlignCenter)

            self.table.setItem(row, 0, nomor_item)

            for col, val in enumerate(film[1:], start=1):
                item = QTableWidgetItem(str(val))
                item.setTextAlignment(Qt.AlignCenter)

                self.table.setItem(row, col, item)

    def add_film(self):
        dialog = FilmDialog()

        if dialog.exec():
            self.controller.add_film(dialog.get_data())
            self.load_data()
            self.table.clearSelection()

    def edit_film(self):
        row = self.table.currentRow()

        if row == -1:
            QMessageBox.warning(
                self,
                "Peringatan",
                "Pilih data film terlebih dahulu!"
            )
            return

        id_film = self.current_data[row][0]

        data = {
            "judul": self.table.item(row, 1).text(),
            "genre": self.table.item(row, 2).text(),
            "tahun": self.table.item(row, 3).text(),
            "durasi": self.table.item(row, 4).text(),
            "deskripsi": self.table.item(row, 5).text(),
        }
        dialog = FilmDialog(data)

        if dialog.exec():
            konfirmasi = QMessageBox.question(
                self,
                "Konfirmasi",
                "Simpan perubahan data film?",
                QMessageBox.Yes | QMessageBox.No
            )

            if konfirmasi == QMessageBox.Yes:
                self.controller.update_film(
                    id_film,
                    dialog.get_data()
                )
                self.table.clearSelection()
                self.load_data()

    def delete_film(self):
        row = self.table.currentRow()

        if row == -1:
            QMessageBox.warning(
                self,
                "Peringatan",
                "Pilih data film terlebih dahulu!"
            )
            return

        konfirmasi = QMessageBox.question(
            self,
            "Konfirmasi",
            "Yakin ingin menghapus data film?",
            QMessageBox.Yes | QMessageBox.No
        )

        if konfirmasi == QMessageBox.Yes:

            id_film = self.current_data[row][0]

            self.controller.delete_film(id_film)
            self.table.clearSelection()

            self.load_data()

    def show_about(self):
        QMessageBox.information(
            self,
            "Tentang Aplikasi",
            "Manajemen Film\n\n"
            "Aplikasi untuk mengelola data film.\n\n"
            "Nama: Maulida Citra Illiyin\n"
            "NIM: F1D02310145"
        )