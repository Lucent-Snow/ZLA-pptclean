
import sys
import unittest.mock
from PySide6.QtWidgets import QApplication
from ppt_to_pdf_app import MainWindow

def test_select_output_pdf_uses_get_save_file_name(qtbot):
    """
    Tests that the select_output_pdf method uses QFileDialog.getSaveFileName.
    """
    app = QApplication.instance()
    if app is None:
        app = QApplication(sys.argv)

    window = MainWindow()
    qtbot.addWidget(window)

    with unittest.mock.patch('PySide6.QtWidgets.QFileDialog.getSaveFileName') as mock_getSaveFileName, \
         unittest.mock.patch('PySide6.QtWidgets.QFileDialog.getOpenFileName') as mock_getOpenFileName:

        mock_getSaveFileName.return_value = ('/fake/path/test.pdf', 'PDF Files (*.pdf)')

        window.select_output_pdf()

        mock_getSaveFileName.assert_called_once()
        mock_getOpenFileName.assert_not_called()
