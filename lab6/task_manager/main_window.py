from PyQt6.QtWidgets import (
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Менеджер задач")
        self.resize(500, 400)
        self.init_ui()
        self.connect_signals()

    def init_ui(self):
        self.title_label = QLabel("Новая задача")
        self.task_input = QLineEdit()
        self.task_input.setPlaceholderText("Название задачи")
        self.add_button = QPushButton("Добавить")
        self.task_list = QListWidget()
        self.delete_button = QPushButton("Удалить")
        self.clear_button = QPushButton("Очистить всё")
        self.counter_label = QLabel("Количество задач: 0")

        input_layout = QHBoxLayout()
        input_layout.addWidget(self.task_input)
        input_layout.addWidget(self.add_button)

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.delete_button)
        buttons_layout.addWidget(self.clear_button)

        main_layout = QVBoxLayout()
        main_layout.addWidget(self.title_label)
        main_layout.addLayout(input_layout)
        main_layout.addWidget(self.task_list)
        main_layout.addLayout(buttons_layout)
        main_layout.addWidget(self.counter_label)

        central_widget = QWidget()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)

    def connect_signals(self):
        self.add_button.clicked.connect(self.add_task)
        self.task_input.returnPressed.connect(self.add_task)
        self.delete_button.clicked.connect(self.delete_task)
        self.clear_button.clicked.connect(self.clear_tasks)

    def add_task(self):
        text = self.task_input.text().strip()
        if not text:
            QMessageBox.warning(self, "Ошибка", "Введите название задачи")
            return
        self.task_list.addItem(text)
        self.task_input.clear()
        self.update_counter()

    def delete_task(self):
        row = self.task_list.currentRow()
        if row == -1:
            QMessageBox.warning(self, "Ошибка", "Выберите задачу для удаления")
            return
        task_text = self.task_list.item(row).text()
        answer = QMessageBox.question(
            self,
            "Подтверждение",
            f"Удалить задачу «{task_text}»?",
        )
        if answer == QMessageBox.StandardButton.Yes:
            self.task_list.takeItem(row)
            self.update_counter()

    def clear_tasks(self):
        if self.task_list.count() == 0:
            QMessageBox.information(self, "Информация", "Список задач уже пуст")
            return
        answer = QMessageBox.question(
            self,
            "Подтверждение",
            "Удалить все задачи?",
        )
        if answer == QMessageBox.StandardButton.Yes:
            self.task_list.clear()
            self.update_counter()

    def update_counter(self):
        count = self.task_list.count()
        self.counter_label.setText(f"Количество задач: {count}")