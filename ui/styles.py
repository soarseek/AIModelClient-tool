"""Style definitions for AI Model Client UI."""

CONVERSATION_STYLE = """
QTextEdit {
    background-color: #f8f9fa;
    border: 1px solid #dee2e6;
    border-radius: 4px;
    padding: 10px;
}
"""

SEND_BUTTON_STYLE = """
QPushButton {
    background-color: #007bff;
    color: white;
    border: none;
    border-radius: 4px;
    padding: 8px 20px;
    font-weight: bold;
}
QPushButton:hover {
    background-color: #0069d9;
}
QPushButton:disabled {
    background-color: #6c757d;
}
"""

INPUT_FIELD_STYLE = """
QLineEdit {
    border: 1px solid #dee2e6;
    border-radius: 4px;
    padding: 8px 12px;
}
QLineEdit:focus {
    border: 1px solid #007bff;
}
"""

SETTINGS_FRAME_STYLE = """
QFrame {
    border: 1px solid #dee2e6;
    border-radius: 4px;
    padding: 10px;
}
"""