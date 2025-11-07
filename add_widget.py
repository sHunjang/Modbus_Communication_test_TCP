import sys

import device_add_widget_ui
import hmi_add_widget_ui
from pyModbusTCP.client import ModbusClient
from PySide6.QtCore import QObject, Qt, QThread, Signal, Slot
from PySide6.QtWidgets import (QApplication, QDialog, QMainWindow, QPushButton,
                               QTableWidgetItem)


class Add_Tag_Dialog(QDialog, device_add_widget_ui.Ui_Form):
    def __init__(self, main_win):
        super().__init__()
        self.setupUi(self)
        
        self.main_win = main_win
        
        hmi_list = []
        
        for row in range(main_win.device_list_treewidget.topLevelItemCount()):
            hmi_list.append(main_win.device_list_treewidget.topLevelItem(row).text(0))
            
        self.hmi_combo.addItems(hmi_list)
        
        self.hmi_combo.currentIndexChanged.connect(self.update_name_slot)
        self.tag_type_combo.currentIndexChanged.connect(self.update_name_slot)
        
        self.tag_ok_cancel_btn.accepted.connect(self.accept)
        self.tag_ok_cancel_btn.rejected.connect(self.reject)
        
        self.update_name_slot()

    def update_name_slot(self):
        cnt = self.main_win.device_list_treewidget.topLevelItem(self.hmi_combo.currentIndex()).childCount() + 1
        tag_type = self.tag_type_combo.currentText()
        self.tag_name_line.setText(f'{cnt}번 {tag_type}')
    

class Add_HMI_Dialog(QDialog, hmi_add_widget_ui.Ui_Form):
    def __init__(self, main_win):
        super().__init__()
        self.setupUi(self)
        
        self.main_win = main_win
        
        cnt = self.main_win.device_list_treewidget.topLevelItemCount() + 1
        self.device_name_line.setText(f'{cnt}번 HMI')
        
        self.device_ok_cancel_btn.accepted.connect(self.accept)
        self.device_ok_cancel_btn.rejected.connect(self.reject)

        