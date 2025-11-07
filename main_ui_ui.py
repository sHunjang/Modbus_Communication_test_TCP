# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_ui.ui'
##
## Created by: Qt User Interface Compiler version 6.5.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QGridLayout, QGroupBox, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QMainWindow,
    QMenuBar, QPlainTextEdit, QPushButton, QSizePolicy,
    QSpinBox, QStatusBar, QTreeWidget, QTreeWidgetItem,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(802, 799)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.gridLayout_3 = QGridLayout(self.centralwidget)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.groupBox_8 = QGroupBox(self.centralwidget)
        self.groupBox_8.setObjectName(u"groupBox_8")
        self.gridLayout_12 = QGridLayout(self.groupBox_8)
        self.gridLayout_12.setObjectName(u"gridLayout_12")
        self.groupBox_4 = QGroupBox(self.groupBox_8)
        self.groupBox_4.setObjectName(u"groupBox_4")
        self.gridLayout_9 = QGridLayout(self.groupBox_4)
        self.gridLayout_9.setObjectName(u"gridLayout_9")
        self.label_18 = QLabel(self.groupBox_4)
        self.label_18.setObjectName(u"label_18")

        self.gridLayout_9.addWidget(self.label_18, 0, 0, 1, 1)

        self.detail_t_v_line = QLineEdit(self.groupBox_4)
        self.detail_t_v_line.setObjectName(u"detail_t_v_line")

        self.gridLayout_9.addWidget(self.detail_t_v_line, 0, 1, 1, 1)

        self.label_19 = QLabel(self.groupBox_4)
        self.label_19.setObjectName(u"label_19")

        self.gridLayout_9.addWidget(self.label_19, 1, 0, 1, 1)

        self.detail_t_i_line = QLineEdit(self.groupBox_4)
        self.detail_t_i_line.setObjectName(u"detail_t_i_line")

        self.gridLayout_9.addWidget(self.detail_t_i_line, 1, 1, 1, 1)

        self.label_20 = QLabel(self.groupBox_4)
        self.label_20.setObjectName(u"label_20")

        self.gridLayout_9.addWidget(self.label_20, 2, 0, 1, 1)

        self.detail_t_active_power_line = QLineEdit(self.groupBox_4)
        self.detail_t_active_power_line.setObjectName(u"detail_t_active_power_line")

        self.gridLayout_9.addWidget(self.detail_t_active_power_line, 2, 1, 1, 1)

        self.label_21 = QLabel(self.groupBox_4)
        self.label_21.setObjectName(u"label_21")

        self.gridLayout_9.addWidget(self.label_21, 3, 0, 1, 1)

        self.detail_t_active_energy_line = QLineEdit(self.groupBox_4)
        self.detail_t_active_energy_line.setObjectName(u"detail_t_active_energy_line")

        self.gridLayout_9.addWidget(self.detail_t_active_energy_line, 3, 1, 1, 1)


        self.gridLayout_12.addWidget(self.groupBox_4, 1, 4, 1, 1)

        self.groupBox_3 = QGroupBox(self.groupBox_8)
        self.groupBox_3.setObjectName(u"groupBox_3")
        self.gridLayout_6 = QGridLayout(self.groupBox_3)
        self.gridLayout_6.setObjectName(u"gridLayout_6")
        self.detail_s_active_energy_line = QLineEdit(self.groupBox_3)
        self.detail_s_active_energy_line.setObjectName(u"detail_s_active_energy_line")

        self.gridLayout_6.addWidget(self.detail_s_active_energy_line, 3, 1, 1, 1)

        self.detail_s_i_line = QLineEdit(self.groupBox_3)
        self.detail_s_i_line.setObjectName(u"detail_s_i_line")

        self.gridLayout_6.addWidget(self.detail_s_i_line, 1, 1, 1, 1)

        self.detail_s_active_power_line = QLineEdit(self.groupBox_3)
        self.detail_s_active_power_line.setObjectName(u"detail_s_active_power_line")

        self.gridLayout_6.addWidget(self.detail_s_active_power_line, 2, 1, 1, 1)

        self.label_15 = QLabel(self.groupBox_3)
        self.label_15.setObjectName(u"label_15")

        self.gridLayout_6.addWidget(self.label_15, 1, 0, 1, 1)

        self.label_14 = QLabel(self.groupBox_3)
        self.label_14.setObjectName(u"label_14")

        self.gridLayout_6.addWidget(self.label_14, 0, 0, 1, 1)

        self.label_16 = QLabel(self.groupBox_3)
        self.label_16.setObjectName(u"label_16")

        self.gridLayout_6.addWidget(self.label_16, 2, 0, 1, 1)

        self.detail_s_v_line = QLineEdit(self.groupBox_3)
        self.detail_s_v_line.setObjectName(u"detail_s_v_line")

        self.gridLayout_6.addWidget(self.detail_s_v_line, 0, 1, 1, 1)

        self.label_17 = QLabel(self.groupBox_3)
        self.label_17.setObjectName(u"label_17")

        self.gridLayout_6.addWidget(self.label_17, 3, 0, 1, 1)


        self.gridLayout_12.addWidget(self.groupBox_3, 1, 2, 1, 1)

        self.groupBox_6 = QGroupBox(self.groupBox_8)
        self.groupBox_6.setObjectName(u"groupBox_6")
        self.gridLayout_7 = QGridLayout(self.groupBox_6)
        self.gridLayout_7.setObjectName(u"gridLayout_7")
        self.label_23 = QLabel(self.groupBox_6)
        self.label_23.setObjectName(u"label_23")

        self.gridLayout_7.addWidget(self.label_23, 0, 0, 1, 1)

        self.detail_n_i_line = QLineEdit(self.groupBox_6)
        self.detail_n_i_line.setObjectName(u"detail_n_i_line")

        self.gridLayout_7.addWidget(self.detail_n_i_line, 0, 1, 1, 1)


        self.gridLayout_12.addWidget(self.groupBox_6, 2, 1, 1, 4)

        self.groupBox_2 = QGroupBox(self.groupBox_8)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.gridLayout_5 = QGridLayout(self.groupBox_2)
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.label_4 = QLabel(self.groupBox_2)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout_5.addWidget(self.label_4, 0, 0, 1, 1)

        self.detail_r_v_line = QLineEdit(self.groupBox_2)
        self.detail_r_v_line.setObjectName(u"detail_r_v_line")

        self.gridLayout_5.addWidget(self.detail_r_v_line, 0, 1, 1, 1)

        self.label_7 = QLabel(self.groupBox_2)
        self.label_7.setObjectName(u"label_7")

        self.gridLayout_5.addWidget(self.label_7, 1, 0, 1, 1)

        self.detail_r_i_line = QLineEdit(self.groupBox_2)
        self.detail_r_i_line.setObjectName(u"detail_r_i_line")

        self.gridLayout_5.addWidget(self.detail_r_i_line, 1, 1, 1, 1)

        self.label_8 = QLabel(self.groupBox_2)
        self.label_8.setObjectName(u"label_8")

        self.gridLayout_5.addWidget(self.label_8, 2, 0, 1, 1)

        self.detail_r_active_power_line = QLineEdit(self.groupBox_2)
        self.detail_r_active_power_line.setObjectName(u"detail_r_active_power_line")

        self.gridLayout_5.addWidget(self.detail_r_active_power_line, 2, 1, 1, 1)

        self.label_9 = QLabel(self.groupBox_2)
        self.label_9.setObjectName(u"label_9")

        self.gridLayout_5.addWidget(self.label_9, 3, 0, 1, 1)

        self.detail_r_active_energy_line = QLineEdit(self.groupBox_2)
        self.detail_r_active_energy_line.setObjectName(u"detail_r_active_energy_line")

        self.gridLayout_5.addWidget(self.detail_r_active_energy_line, 3, 1, 1, 1)


        self.gridLayout_12.addWidget(self.groupBox_2, 1, 1, 1, 1)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.groupBox_9 = QGroupBox(self.groupBox_8)
        self.groupBox_9.setObjectName(u"groupBox_9")
        self.gridLayout_4 = QGridLayout(self.groupBox_9)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.detail_hmi_port_line = QLineEdit(self.groupBox_9)
        self.detail_hmi_port_line.setObjectName(u"detail_hmi_port_line")

        self.gridLayout_4.addWidget(self.detail_hmi_port_line, 2, 1, 1, 1)

        self.label_24 = QLabel(self.groupBox_9)
        self.label_24.setObjectName(u"label_24")

        self.gridLayout_4.addWidget(self.label_24, 1, 0, 1, 1)

        self.detail_hmi_name_line = QLineEdit(self.groupBox_9)
        self.detail_hmi_name_line.setObjectName(u"detail_hmi_name_line")

        self.gridLayout_4.addWidget(self.detail_hmi_name_line, 0, 1, 1, 1)

        self.label_22 = QLabel(self.groupBox_9)
        self.label_22.setObjectName(u"label_22")

        self.gridLayout_4.addWidget(self.label_22, 0, 0, 1, 1)

        self.detail_hmi_ip_line = QLineEdit(self.groupBox_9)
        self.detail_hmi_ip_line.setObjectName(u"detail_hmi_ip_line")

        self.gridLayout_4.addWidget(self.detail_hmi_ip_line, 1, 1, 1, 1)

        self.detail_hmi_timeout_line = QLineEdit(self.groupBox_9)
        self.detail_hmi_timeout_line.setObjectName(u"detail_hmi_timeout_line")

        self.gridLayout_4.addWidget(self.detail_hmi_timeout_line, 3, 1, 1, 1)

        self.label_25 = QLabel(self.groupBox_9)
        self.label_25.setObjectName(u"label_25")

        self.gridLayout_4.addWidget(self.label_25, 2, 0, 1, 1)

        self.label_26 = QLabel(self.groupBox_9)
        self.label_26.setObjectName(u"label_26")

        self.gridLayout_4.addWidget(self.label_26, 3, 0, 1, 1)


        self.horizontalLayout_2.addWidget(self.groupBox_9)

        self.groupBox_5 = QGroupBox(self.groupBox_8)
        self.groupBox_5.setObjectName(u"groupBox_5")
        self.gridLayout_8 = QGridLayout(self.groupBox_5)
        self.gridLayout_8.setObjectName(u"gridLayout_8")
        self.label_2 = QLabel(self.groupBox_5)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout_8.addWidget(self.label_2, 1, 1, 1, 1)

        self.label_5 = QLabel(self.groupBox_5)
        self.label_5.setObjectName(u"label_5")

        self.gridLayout_8.addWidget(self.label_5, 3, 1, 1, 1)

        self.detail_unit_id_line = QLineEdit(self.groupBox_5)
        self.detail_unit_id_line.setObjectName(u"detail_unit_id_line")

        self.gridLayout_8.addWidget(self.detail_unit_id_line, 2, 2, 1, 1)

        self.detail_tag_name_line = QLineEdit(self.groupBox_5)
        self.detail_tag_name_line.setObjectName(u"detail_tag_name_line")

        self.gridLayout_8.addWidget(self.detail_tag_name_line, 1, 2, 1, 1)

        self.detail_type_line = QLineEdit(self.groupBox_5)
        self.detail_type_line.setObjectName(u"detail_type_line")

        self.gridLayout_8.addWidget(self.detail_type_line, 3, 2, 1, 1)

        self.label_3 = QLabel(self.groupBox_5)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout_8.addWidget(self.label_3, 2, 1, 1, 1)

        self.detail_tag_parent_hmi_name_line = QLineEdit(self.groupBox_5)
        self.detail_tag_parent_hmi_name_line.setObjectName(u"detail_tag_parent_hmi_name_line")

        self.gridLayout_8.addWidget(self.detail_tag_parent_hmi_name_line, 0, 2, 1, 1)

        self.label_6 = QLabel(self.groupBox_5)
        self.label_6.setObjectName(u"label_6")

        self.gridLayout_8.addWidget(self.label_6, 0, 1, 1, 1)


        self.horizontalLayout_2.addWidget(self.groupBox_5)


        self.gridLayout_12.addLayout(self.horizontalLayout_2, 0, 1, 1, 4)


        self.gridLayout_3.addWidget(self.groupBox_8, 2, 2, 1, 1)

        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName(u"groupBox")
        self.gridLayout_2 = QGridLayout(self.groupBox)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.label = QLabel(self.groupBox)
        self.label.setObjectName(u"label")

        self.gridLayout_2.addWidget(self.label, 0, 0, 1, 1)

        self.comm_interval_combo = QSpinBox(self.groupBox)
        self.comm_interval_combo.setObjectName(u"comm_interval_combo")
        self.comm_interval_combo.setValue(1)

        self.gridLayout_2.addWidget(self.comm_interval_combo, 0, 1, 1, 1)

        self.comm_btn = QPushButton(self.groupBox)
        self.comm_btn.setObjectName(u"comm_btn")
        self.comm_btn.setCheckable(True)

        self.gridLayout_2.addWidget(self.comm_btn, 1, 0, 1, 2)


        self.gridLayout_3.addWidget(self.groupBox, 0, 0, 1, 3)

        self.log_group = QGroupBox(self.centralwidget)
        self.log_group.setObjectName(u"log_group")
        self.gridLayout = QGridLayout(self.log_group)
        self.gridLayout.setObjectName(u"gridLayout")
        self.log_text_edit = QPlainTextEdit(self.log_group)
        self.log_text_edit.setObjectName(u"log_text_edit")
        self.log_text_edit.setEnabled(True)
        font = QFont()
        font.setPointSize(12)
        self.log_text_edit.setFont(font)
        self.log_text_edit.setReadOnly(True)
        self.log_text_edit.setCenterOnScroll(False)

        self.gridLayout.addWidget(self.log_text_edit, 0, 1, 1, 1)


        self.gridLayout_3.addWidget(self.log_group, 3, 1, 1, 2)

        self.groupBox_7 = QGroupBox(self.centralwidget)
        self.groupBox_7.setObjectName(u"groupBox_7")
        self.gridLayout_10 = QGridLayout(self.groupBox_7)
        self.gridLayout_10.setObjectName(u"gridLayout_10")
        self.device_list_treewidget = QTreeWidget(self.groupBox_7)
        self.device_list_treewidget.setObjectName(u"device_list_treewidget")

        self.gridLayout_10.addWidget(self.device_list_treewidget, 0, 0, 1, 1)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.save_btn = QPushButton(self.groupBox_7)
        self.save_btn.setObjectName(u"save_btn")

        self.horizontalLayout_4.addWidget(self.save_btn)

        self.load_btn = QPushButton(self.groupBox_7)
        self.load_btn.setObjectName(u"load_btn")

        self.horizontalLayout_4.addWidget(self.load_btn)


        self.gridLayout_10.addLayout(self.horizontalLayout_4, 1, 0, 1, 1)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.add_hmi_btn = QPushButton(self.groupBox_7)
        self.add_hmi_btn.setObjectName(u"add_hmi_btn")

        self.horizontalLayout.addWidget(self.add_hmi_btn)

        self.add_tag_btn = QPushButton(self.groupBox_7)
        self.add_tag_btn.setObjectName(u"add_tag_btn")

        self.horizontalLayout.addWidget(self.add_tag_btn)

        self.delete_device_btn = QPushButton(self.groupBox_7)
        self.delete_device_btn.setObjectName(u"delete_device_btn")

        self.horizontalLayout.addWidget(self.delete_device_btn)


        self.gridLayout_10.addLayout(self.horizontalLayout, 2, 0, 1, 1)


        self.gridLayout_3.addWidget(self.groupBox_7, 2, 1, 1, 1)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 802, 22))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"HMI Modbus TCP \ud14c\uc2a4\ud2b8 \ud504\ub85c\uadf8\ub7a8", None))
        self.groupBox_8.setTitle(QCoreApplication.translate("MainWindow", u"\uc138\ubd80 \uc815\ubcf4", None))
        self.groupBox_4.setTitle(QCoreApplication.translate("MainWindow", u"T\uc0c1", None))
        self.label_18.setText(QCoreApplication.translate("MainWindow", u"\uc804\uc555", None))
        self.label_19.setText(QCoreApplication.translate("MainWindow", u"\uc804\ub958", None))
        self.label_20.setText(QCoreApplication.translate("MainWindow", u"\uc720\ud6a8\uc804\ub825", None))
        self.label_21.setText(QCoreApplication.translate("MainWindow", u"\uc720\ud6a8\uc804\ub825\ub7c9", None))
        self.groupBox_3.setTitle(QCoreApplication.translate("MainWindow", u"S\uc0c1", None))
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"\uc804\ub958", None))
        self.label_14.setText(QCoreApplication.translate("MainWindow", u"\uc804\uc555", None))
        self.label_16.setText(QCoreApplication.translate("MainWindow", u"\uc720\ud6a8\uc804\ub825", None))
        self.label_17.setText(QCoreApplication.translate("MainWindow", u"\uc720\ud6a8\uc804\ub825\ub7c9", None))
        self.groupBox_6.setTitle(QCoreApplication.translate("MainWindow", u"N\uc0c1", None))
        self.label_23.setText(QCoreApplication.translate("MainWindow", u"\uc804\ub958", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("MainWindow", u"R\uc0c1", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"\uc804\uc555", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"\uc804\ub958", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"\uc720\ud6a8\uc804\ub825", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"\uc720\ud6a8\uc804\ub825\ub7c9", None))
        self.groupBox_9.setTitle(QCoreApplication.translate("MainWindow", u"HMI \uc815\ubcf4", None))
        self.label_24.setText(QCoreApplication.translate("MainWindow", u"IP", None))
        self.label_22.setText(QCoreApplication.translate("MainWindow", u"HMI \uc774\ub984", None))
        self.label_25.setText(QCoreApplication.translate("MainWindow", u"Port", None))
        self.label_26.setText(QCoreApplication.translate("MainWindow", u"Timeout", None))
        self.groupBox_5.setTitle(QCoreApplication.translate("MainWindow", u"\ud0dc\uadf8 \uc815\ubcf4", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"\ud0dc\uadf8 \uc774\ub984", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Type", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Unit ID", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"\uc0c1\uc704 HMI", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"\ud1b5\uc2e0 \uc2dc\uc791", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"\uc8fc\uae30 (s)", None))
        self.comm_btn.setText(QCoreApplication.translate("MainWindow", u"Read Start", None))
        self.log_group.setTitle(QCoreApplication.translate("MainWindow", u"Log", None))
        self.groupBox_7.setTitle(QCoreApplication.translate("MainWindow", u"\uae30\uae30 \ubaa9\ub85d", None))
        ___qtreewidgetitem = self.device_list_treewidget.headerItem()
        ___qtreewidgetitem.setText(0, QCoreApplication.translate("MainWindow", u"Device", None));
        self.save_btn.setText(QCoreApplication.translate("MainWindow", u"\uc800\uc7a5", None))
        self.load_btn.setText(QCoreApplication.translate("MainWindow", u"\ubd88\ub7ec\uc624\uae30", None))
        self.add_hmi_btn.setText(QCoreApplication.translate("MainWindow", u"HMI \ucd94\uac00", None))
        self.add_tag_btn.setText(QCoreApplication.translate("MainWindow", u"\ud0dc\uadf8 \ucd94\uac00", None))
        self.delete_device_btn.setText(QCoreApplication.translate("MainWindow", u"\uc0ad\uc81c", None))
    # retranslateUi

