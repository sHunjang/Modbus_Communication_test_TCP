# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'device_add_widget.ui'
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
from PySide6.QtWidgets import (QAbstractButton, QApplication, QComboBox, QDialogButtonBox,
    QGridLayout, QGroupBox, QLabel, QLineEdit,
    QSizePolicy, QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(260, 235)
        self.verticalLayout = QVBoxLayout(Form)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.com_group = QGroupBox(Form)
        self.com_group.setObjectName(u"com_group")
        self.gridLayout = QGridLayout(self.com_group)
        self.gridLayout.setObjectName(u"gridLayout")
        self.label = QLabel(self.com_group)
        self.label.setObjectName(u"label")

        self.gridLayout.addWidget(self.label, 2, 0, 1, 1)

        self.tag_type_combo = QComboBox(self.com_group)
        self.tag_type_combo.addItem("")
        self.tag_type_combo.addItem("")
        self.tag_type_combo.addItem("")
        self.tag_type_combo.setObjectName(u"tag_type_combo")

        self.gridLayout.addWidget(self.tag_type_combo, 1, 1, 1, 1)

        self.tag_name_line = QLineEdit(self.com_group)
        self.tag_name_line.setObjectName(u"tag_name_line")

        self.gridLayout.addWidget(self.tag_name_line, 2, 1, 1, 1)

        self.tag_unit_id_line = QLineEdit(self.com_group)
        self.tag_unit_id_line.setObjectName(u"tag_unit_id_line")

        self.gridLayout.addWidget(self.tag_unit_id_line, 3, 1, 1, 1)

        self.label_4 = QLabel(self.com_group)
        self.label_4.setObjectName(u"label_4")

        self.gridLayout.addWidget(self.label_4, 1, 0, 1, 1)

        self.tag_ok_cancel_btn = QDialogButtonBox(self.com_group)
        self.tag_ok_cancel_btn.setObjectName(u"tag_ok_cancel_btn")
        self.tag_ok_cancel_btn.setStandardButtons(QDialogButtonBox.Cancel|QDialogButtonBox.Ok)
        self.tag_ok_cancel_btn.setCenterButtons(True)

        self.gridLayout.addWidget(self.tag_ok_cancel_btn, 4, 0, 1, 2)

        self.label_21 = QLabel(self.com_group)
        self.label_21.setObjectName(u"label_21")

        self.gridLayout.addWidget(self.label_21, 3, 0, 1, 1)

        self.label_2 = QLabel(self.com_group)
        self.label_2.setObjectName(u"label_2")

        self.gridLayout.addWidget(self.label_2, 0, 0, 1, 1)

        self.hmi_combo = QComboBox(self.com_group)
        self.hmi_combo.setObjectName(u"hmi_combo")

        self.gridLayout.addWidget(self.hmi_combo, 0, 1, 1, 1)


        self.verticalLayout.addWidget(self.com_group)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"TAG \ucd94\uac00", None))
        self.com_group.setTitle(QCoreApplication.translate("Form", u"Device Info", None))
        self.label.setText(QCoreApplication.translate("Form", u"Tag Name", None))
        self.tag_type_combo.setItemText(0, QCoreApplication.translate("Form", u"1P2W", None))
        self.tag_type_combo.setItemText(1, QCoreApplication.translate("Form", u"3P3W", None))
        self.tag_type_combo.setItemText(2, QCoreApplication.translate("Form", u"3P4W", None))

        self.tag_name_line.setText(QCoreApplication.translate("Form", u"1\ubc88 1P2W", None))
        self.tag_unit_id_line.setText(QCoreApplication.translate("Form", u"1", None))
        self.label_4.setText(QCoreApplication.translate("Form", u"\uc885\ub958", None))
        self.label_21.setText(QCoreApplication.translate("Form", u"Unit ID (dec)", None))
        self.label_2.setText(QCoreApplication.translate("Form", u"\uc0c1\uc704 HMI", None))
    # retranslateUi

