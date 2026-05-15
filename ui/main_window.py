"""Main window for AI Model Client."""

from PyQt6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QMessageBox
from PyQt6.QtCore import Qt
from config.settings import get_settings
from core.api_client import AIClientWorker
from .widgets import SettingsPanel, ConversationArea, InputArea


class MainWindow(QMainWindow):
    """Main application window."""

    def __init__(self):
        super().__init__()
        self.settings = get_settings()
        self.worker = None
        self._init_ui()

    def _init_ui(self):
        self.setWindowTitle(self.settings.app_config.window_title)
        self.setGeometry(
            100, 100,
            self.settings.app_config.window_width,
            self.settings.app_config.window_height
        )

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(10, 10, 10, 10)
        main_layout.setSpacing(10)

        self.settings_panel = SettingsPanel(self.settings)
        main_layout.addWidget(self.settings_panel)

        self.conversation_area = ConversationArea()
        main_layout.addWidget(self.conversation_area, stretch=1)

        self.input_area = InputArea()
        self.input_area.send_triggered.connect(self._on_send_message)
        main_layout.addWidget(self.input_area)

    def _on_send_message(self, message: str):
        valid, error_msg = self.settings_panel.validate()
        if not valid:
            QMessageBox.warning(self, "警告", error_msg)
            return

        config = self.settings_panel.get_config()
        self.conversation_area.add_user_message(message)
        self.conversation_area.show_loading()
        self.conversation_area.scroll_to_bottom()
        self.input_area.set_enabled(False)

        self.worker = AIClientWorker(
            protocol=config['protocol'],
            url=config['url'],
            api_key=config['api_key'],
            model_id=config['model_id'],
            message=message
        )
        self.worker.response_received.connect(self._on_response_received)
        self.worker.error_occurred.connect(self._on_error_occurred)
        self.worker.start()

    def _on_response_received(self, content: str):
        self.conversation_area.clear_last_loading()
        self.conversation_area.add_ai_message(content)
        self.conversation_area.scroll_to_bottom()
        self.input_area.set_enabled(True)

    def _on_error_occurred(self, error_message: str):
        self.conversation_area.clear_last_loading()
        self.conversation_area.add_error_message(error_message)
        self.conversation_area.scroll_to_bottom()
        self.input_area.set_enabled(True)