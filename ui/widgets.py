"""UI widgets for AI Model Client."""

import markdown
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton,
    QComboBox, QTextEdit, QLabel, QFrame
)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import pyqtSignal
from config.settings import Settings
from .styles import (
    CONVERSATION_STYLE, SEND_BUTTON_STYLE, INPUT_FIELD_STYLE,
    SETTINGS_FRAME_STYLE
)


class SettingsPanel(QWidget):
    """Settings panel widget for API configuration."""

    settings_changed = pyqtSignal(dict)

    def __init__(self, settings: Settings, parent=None):
        super().__init__(parent)
        self.settings = settings
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(8)

        title = QLabel("API 设置")
        title.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        layout.addWidget(title)

        form_layout = QHBoxLayout()
        form_layout.setSpacing(10)

        left_column = QVBoxLayout()
        right_column = QVBoxLayout()

        self.url_label = QLabel("模型 URL:")
        self.url_input = QLineEdit()
        self.url_input.setPlaceholderText("https://api.openai.com/v1/chat/completions")
        self.url_input.setText("https://api-inference.modelscope.cn/v1")
        self.url_input.textChanged.connect(self._on_settings_changed)
        left_column.addWidget(self.url_label)
        left_column.addWidget(self.url_input)

        self.api_key_label = QLabel("API Key:")
        self.api_key_input = QLineEdit()
        self.api_key_input.setPlaceholderText("sk-xxxxxxxxxxxxxxxxxxxxxxxx")
        self.api_key_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.api_key_input.textChanged.connect(self._on_settings_changed)
        left_column.addWidget(self.api_key_label)
        left_column.addWidget(self.api_key_input)

        self.model_id_label = QLabel("模型 ID:")
        self.model_id_input = QLineEdit()
        self.model_id_input.setPlaceholderText("gpt-3.5-turbo")
        self.model_id_input.setText("Qwen/Qwen3-VL-8B-Instruct")
        self.model_id_input.textChanged.connect(self._on_settings_changed)
        right_column.addWidget(self.model_id_label)
        right_column.addWidget(self.model_id_input)

        self.protocol_label = QLabel("协议:")
        self.protocol_combo = QComboBox()
        self.protocol_combo.addItems(self.settings.PROTOCOLS)
        self.protocol_combo.setCurrentText(self.settings.DEFAULT_PROTOCOL)
        self.protocol_combo.currentTextChanged.connect(self._on_settings_changed)
        right_column.addWidget(self.protocol_label)
        right_column.addWidget(self.protocol_combo)

        form_layout.addLayout(left_column)
        form_layout.addLayout(right_column)
        layout.addLayout(form_layout)

    def _on_settings_changed(self):
        self.settings.update_api_config(
            url=self.url_input.text().strip(),
            api_key=self.api_key_input.text().strip(),
            model_id=self.model_id_input.text().strip(),
            protocol=self.protocol_combo.currentText()
        )
        self.settings_changed.emit(self.settings.get_api_config())

    def get_config(self) -> dict:
        return {
            'url': self.url_input.text().strip(),
            'api_key': self.api_key_input.text().strip(),
            'model_id': self.model_id_input.text().strip(),
            'protocol': self.protocol_combo.currentText()
        }

    def validate(self) -> tuple:
        config = self.get_config()
        if not config['url']:
            return False, "模型 URL 不能为空"
        if not config['api_key']:
            return False, "API Key 不能为空"
        if not config['model_id']:
            return False, "模型 ID 不能为空"
        return True, ""


class ConversationArea(QWidget):
    """Conversation display widget."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self._init_ui()

    def _init_ui(self):
        layout = QVBoxLayout(self)

        title = QLabel("对话历史")
        title.setFont(QFont("Arial", 12, QFont.Weight.Bold))
        layout.addWidget(title)

        self.text_area = QTextEdit()
        self.text_area.setReadOnly(True)
        self.text_area.setStyleSheet(CONVERSATION_STYLE)
        layout.addWidget(self.text_area)

    def add_user_message(self, message: str):
        self.text_area.append(f"<b>用户:</b> {message}")
        self.text_area.append("")

    def add_ai_message(self, content: str):
        html_content = markdown.markdown(content, extensions=['fenced_code', 'tables'])
        self.text_area.append(f"<b>AI:</b>")
        self.text_area.append(html_content)
        self.text_area.append("")

    def add_error_message(self, error: str):
        self.text_area.append(f"<b>错误:</b> {error}")
        self.text_area.append("")

    def show_loading(self):
        self.text_area.append("<b>AI:</b> 正在思考...")

    def clear_last_loading(self):
        cursor = self.text_area.textCursor()
        cursor.movePosition(cursor.MoveOperation.End)
        cursor.select(cursor.SelectionType.BlockUnderCursor)
        cursor.removeSelectedText()
        cursor.deleteChar()

    def scroll_to_bottom(self):
        self.text_area.verticalScrollBar().setValue(
            self.text_area.verticalScrollBar().maximum()
        )

    def clear(self):
        self.text_area.clear()


class InputArea(QWidget):
    """Input area widget for user messages."""

    send_triggered = pyqtSignal(str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self._init_ui()

    def _init_ui(self):
        layout = QHBoxLayout(self)
        layout.setSpacing(10)

        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("输入您的问题...")
        self.input_field.setStyleSheet(INPUT_FIELD_STYLE)
        self.input_field.returnPressed.connect(self._on_send)
        layout.addWidget(self.input_field, stretch=1)

        self.send_button = QPushButton("发送")
        self.send_button.setStyleSheet(SEND_BUTTON_STYLE)
        self.send_button.clicked.connect(self._on_send)
        layout.addWidget(self.send_button)

    def _on_send(self):
        message = self.input_field.text().strip()
        if message:
            self.send_triggered.emit(message)
            self.input_field.clear()

    def set_enabled(self, enabled: bool):
        self.input_field.setEnabled(enabled)
        self.send_button.setEnabled(enabled)

    def get_message(self) -> str:
        return self.input_field.text().strip()