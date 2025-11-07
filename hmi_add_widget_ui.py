# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'hmi_add_widget.ui'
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
from PySide6.QtWidgets import (QAbstractButton, QApplication, QDialogButtonBox, QDoubleSpinBox,
    QGridLayout, QGroupBox, QLabel, QLineEdit,
    QSizePolicy, QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(194, 190)
        self.verticalLayout = QVBoxLayout(Form)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.com_group = QGroupBox(Form)
        self.com_group.setObjectName(u"com_group")
        self.gridLayout = QGridLayout(self.com_group)
        self.gridLayout.setObjectName(u"gridLayout")
        self.label_2 = QLabel(self.com_group)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 2, 0, 1, 1)

        self.label_4 = QLabel(self.com_group)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout.addWidget(self.label_4, 0, 0, 1, 1)

        self.timeout_spinbox = QDoubleSpinBox(self.com_group)
        self.timeout_spinbox.setObjectName(u"timeout_spinbox")
        self.timeout_spinbox.setDecimals(1)
        self.timeout_spinbox.setMaximum(3600.000000000000000)
        self.timeout_spinbox.setValue(1.000000000000000)

        self.gridLayout.addWidget(self.timeout_spinbox, 3, 1, 1, 1)

        self.device_ok_cancel_btn = QDialogButtonBox(self.com_group)
        self.device_ok_cancel_btn.setObjectName(u"device_ok_cancel_btn")
        self.device_ok_cancel_btn.setStandardButtons(QDialogButtonBox.Cancel|QDialogButtonBox.Ok)
        self.device_ok_cancel_btn.setCenterButtons(True)

        self.gridLayout.addWidget(self.device_ok_cancel_btn, 4, 0, 1, 2)

        self.ip_line = QLineEdit(self.com_group)
        self.ip_line.setObjectName(u"ip_line")

        self.gridLayout.addWidget(self.ip_line, 1, 1, 1, 1)

        self.device_name_line = QLineEdit(self.com_group)
        self.device_name_line.setObjectName(u"device_name_line")

        self.gridLayout.addWidget(self.device_name_line, 0, 1, 1, 1)

        self.label = QLabel(self.com_group)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 1, 0, 1, 1)

        self.port_line = QLineEdit(self.com_group)
        self.port_line.setObjectName(u"port_line")

        self.gridLayout.addWidget(self.port_line, 2, 1, 1, 1)

        self.label_3 = QLabel(self.com_group)
        self.label_3.setObjectName(u"label_3")

        self.gridLayout.addWidget(self.label_3, 3, 0, 1, 1)


        self.verticalLayout.addWidget(self.com_group)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"HMI \ucd94\uac00", None))
        self.com_group.setTitle(QCoreApplication.translate("Form", u"Device Info", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"Port", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"HMI Name", None))
        self.ip_line.setText(QCoreApplication.translate("Form", u"192.168.0.1", None))
        self.device_name_line.setText(QCoreApplication.translate("Form", u"1\ubc88 HMI", None))
        self.label.setText(QCoreApplication.translate("Form", u"IP", None))
        self.port_line.setText(QCoreApplication.translate("Form", u"502", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"Timeout (s)", None))
    # retranslateUi

