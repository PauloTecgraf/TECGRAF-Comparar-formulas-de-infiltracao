# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QFrame, QGridLayout,
    QHBoxLayout, QLabel, QLayout, QLineEdit,
    QPushButton, QSizePolicy, QSlider, QTabWidget,
    QVBoxLayout, QWidget)

class Ui_Widget(object):
    def setupUi(self, Widget):
        if not Widget.objectName():
            Widget.setObjectName(u"Widget")
        Widget.resize(1127, 634)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(Widget.sizePolicy().hasHeightForWidth())
        Widget.setSizePolicy(sizePolicy)
        Widget.setMinimumSize(QSize(700, 610))
        Widget.setMaximumSize(QSize(1500, 900))
        self.gridLayout_2 = QGridLayout(Widget)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setSizeConstraint(QLayout.SizeConstraint.SetMinAndMaxSize)
        self.gridLayout.setContentsMargins(5, 5, 5, 5)
        self.tabWidget = QTabWidget(Widget)
        self.tabWidget.setObjectName(u"tabWidget")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.MinimumExpanding, QSizePolicy.Policy.Expanding)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.tabWidget.sizePolicy().hasHeightForWidth())
        self.tabWidget.setSizePolicy(sizePolicy1)
        self.tabWidget.setStyleSheet(u"background-color: rgb(175, 175, 175);")
        self.tabWidget.setTabShape(QTabWidget.TabShape.Triangular)
        self.tabWidget.setMovable(True)
        self.tab = QWidget()
        self.tab.setObjectName(u"tab")
        self.tabWidget.addTab(self.tab, "")
        self.tab_2 = QWidget()
        self.tab_2.setObjectName(u"tab_2")
        self.tabWidget.addTab(self.tab_2, "")
        self.tab_3 = QWidget()
        self.tab_3.setObjectName(u"tab_3")
        self.tabWidget.addTab(self.tab_3, "")

        self.gridLayout.addWidget(self.tabWidget, 1, 0, 1, 1)

        self.gridLayout_3 = QGridLayout()
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.gridLayout_3.setContentsMargins(0, 0, 0, 0)
        self.pushButton_2 = QPushButton(Widget)
        self.pushButton_2.setObjectName(u"pushButton_2")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Preferred)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.pushButton_2.sizePolicy().hasHeightForWidth())
        self.pushButton_2.setSizePolicy(sizePolicy2)
        self.pushButton_2.setStyleSheet(u"border-color: rgb(0, 0, 0);\n"
"color: rgb(0, 0, 0);\n"
"background-color: rgb(175, 175, 175);")

        self.gridLayout_3.addWidget(self.pushButton_2, 0, 2, 1, 1)

        self.pushButton = QPushButton(Widget)
        self.pushButton.setObjectName(u"pushButton")
        sizePolicy2.setHeightForWidth(self.pushButton.sizePolicy().hasHeightForWidth())
        self.pushButton.setSizePolicy(sizePolicy2)
        self.pushButton.setStyleSheet(u"border-color: rgb(0, 0, 0);\n"
"color: rgb(0, 0, 0);\n"
"background-color: rgb(175, 175, 175);")

        self.gridLayout_3.addWidget(self.pushButton, 0, 1, 1, 1)

        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setSpacing(3)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(3, 3, 3, 3)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 5, 0, 5)
        self.label = QLabel(Widget)
        self.label.setObjectName(u"label")
        self.label.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignVCenter)

        self.horizontalLayout.addWidget(self.label)

        self.lineEdit = QLineEdit(Widget)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setAutoFillBackground(True)
        self.lineEdit.setClearButtonEnabled(True)

        self.horizontalLayout.addWidget(self.lineEdit)

        self.checkBox_mostrar_precipt = QCheckBox(Widget)
        self.checkBox_mostrar_precipt.setObjectName(u"checkBox_mostrar_precipt")
        self.checkBox_mostrar_precipt.setChecked(True)

        self.horizontalLayout.addWidget(self.checkBox_mostrar_precipt)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 5, 0, 5)
        self.label_3 = QLabel(Widget)
        self.label_3.setObjectName(u"label_3")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Preferred)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.label_3.sizePolicy().hasHeightForWidth())
        self.label_3.setSizePolicy(sizePolicy3)
        self.label_3.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)

        self.horizontalLayout_4.addWidget(self.label_3)

        self.checkBox_serrano = QCheckBox(Widget)
        self.checkBox_serrano.setObjectName(u"checkBox_serrano")
        sizePolicy4 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy4.setHorizontalStretch(0)
        sizePolicy4.setVerticalStretch(0)
        sizePolicy4.setHeightForWidth(self.checkBox_serrano.sizePolicy().hasHeightForWidth())
        self.checkBox_serrano.setSizePolicy(sizePolicy4)
        self.checkBox_serrano.setChecked(True)

        self.horizontalLayout_4.addWidget(self.checkBox_serrano)

        self.checkBox_chu = QCheckBox(Widget)
        self.checkBox_chu.setObjectName(u"checkBox_chu")
        sizePolicy4.setHeightForWidth(self.checkBox_chu.sizePolicy().hasHeightForWidth())
        self.checkBox_chu.setSizePolicy(sizePolicy4)
        self.checkBox_chu.setChecked(True)

        self.horizontalLayout_4.addWidget(self.checkBox_chu)

        self.checkBox_C_A_P = QCheckBox(Widget)
        self.checkBox_C_A_P.setObjectName(u"checkBox_C_A_P")
        sizePolicy4.setHeightForWidth(self.checkBox_C_A_P.sizePolicy().hasHeightForWidth())
        self.checkBox_C_A_P.setSizePolicy(sizePolicy4)
        self.checkBox_C_A_P.setChecked(True)

        self.horizontalLayout_4.addWidget(self.checkBox_C_A_P)


        self.verticalLayout.addLayout(self.horizontalLayout_4)


        self.gridLayout_3.addLayout(self.verticalLayout, 0, 0, 1, 1)


        self.gridLayout.addLayout(self.gridLayout_3, 3, 0, 1, 1)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setSizeConstraint(QLayout.SizeConstraint.SetMaximumSize)
        self.horizontalLayout_2.setContentsMargins(5, 5, 5, 5)
        self.label_2 = QLabel(Widget)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout_2.addWidget(self.label_2)

        self.checkBox_coarse = QCheckBox(Widget)
        self.checkBox_coarse.setObjectName(u"checkBox_coarse")
        self.checkBox_coarse.setChecked(False)
        self.checkBox_coarse.setTristate(False)

        self.horizontalLayout_2.addWidget(self.checkBox_coarse)

        self.checkBox_medium = QCheckBox(Widget)
        self.checkBox_medium.setObjectName(u"checkBox_medium")
        self.checkBox_medium.setChecked(False)

        self.horizontalLayout_2.addWidget(self.checkBox_medium)

        self.checkBox_mediumfine = QCheckBox(Widget)
        self.checkBox_mediumfine.setObjectName(u"checkBox_mediumfine")
        self.checkBox_mediumfine.setChecked(True)

        self.horizontalLayout_2.addWidget(self.checkBox_mediumfine)

        self.checkBox_fine = QCheckBox(Widget)
        self.checkBox_fine.setObjectName(u"checkBox_fine")
        self.checkBox_fine.setChecked(False)

        self.horizontalLayout_2.addWidget(self.checkBox_fine)

        self.checkBox_veryfine = QCheckBox(Widget)
        self.checkBox_veryfine.setObjectName(u"checkBox_veryfine")
        self.checkBox_veryfine.setChecked(False)

        self.horizontalLayout_2.addWidget(self.checkBox_veryfine)


        self.gridLayout.addLayout(self.horizontalLayout_2, 5, 0, 1, 1)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(5, 5, 5, 5)
        self.label_umidade = QLabel(Widget)
        self.label_umidade.setObjectName(u"label_umidade")
        self.label_umidade.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignVCenter)
        self.label_umidade.setMargin(5)

        self.horizontalLayout_3.addWidget(self.label_umidade)

        self.label_mostra_umidade = QLabel(Widget)
        self.label_mostra_umidade.setObjectName(u"label_mostra_umidade")
        self.label_mostra_umidade.setFrameShape(QFrame.Shape.WinPanel)
        self.label_mostra_umidade.setMargin(3)

        self.horizontalLayout_3.addWidget(self.label_mostra_umidade)

        self.horizontalSlider_umidade = QSlider(Widget)
        self.horizontalSlider_umidade.setObjectName(u"horizontalSlider_umidade")
        self.horizontalSlider_umidade.setMinimum(1)
        self.horizontalSlider_umidade.setPageStep(1)
        self.horizontalSlider_umidade.setValue(50)
        self.horizontalSlider_umidade.setOrientation(Qt.Orientation.Horizontal)
        self.horizontalSlider_umidade.setTickPosition(QSlider.TickPosition.TicksBelow)
        self.horizontalSlider_umidade.setTickInterval(10)

        self.horizontalLayout_3.addWidget(self.horizontalSlider_umidade)

        self.pushButton_arquivo = QPushButton(Widget)
        self.pushButton_arquivo.setObjectName(u"pushButton_arquivo")
        sizePolicy2.setHeightForWidth(self.pushButton_arquivo.sizePolicy().hasHeightForWidth())
        self.pushButton_arquivo.setSizePolicy(sizePolicy2)
        self.pushButton_arquivo.setStyleSheet(u"border-color: rgb(0, 0, 0);\n"
"color: rgb(0, 0, 0);\n"
"background-color: rgb(175, 175, 175);")

        self.horizontalLayout_3.addWidget(self.pushButton_arquivo)


        self.gridLayout.addLayout(self.horizontalLayout_3, 4, 0, 1, 1)


        self.gridLayout_2.addLayout(self.gridLayout, 0, 0, 1, 1)


        self.retranslateUi(Widget)
        self.tabWidget.currentChanged.connect(Widget.mudou_a_tab)
        self.pushButton_2.clicked.connect(Widget.limpar_graficos)
        self.horizontalSlider_umidade.valueChanged.connect(Widget.atualiza_umidade)
        self.checkBox_coarse.checkStateChanged.connect(Widget.muda_coarse)
        self.checkBox_medium.checkStateChanged.connect(Widget.muda_medium)
        self.checkBox_mediumfine.checkStateChanged.connect(Widget.muda_mediumfine)
        self.checkBox_fine.checkStateChanged.connect(Widget.muda_fine)
        self.checkBox_veryfine.checkStateChanged.connect(Widget.muda_veryfine)
        self.pushButton_arquivo.clicked.connect(Widget.selecionar_arquivo)
        self.pushButton.clicked.connect(Widget.mudou_altura)
        self.checkBox_mostrar_precipt.clicked.connect(Widget.mudou_altura)
        self.checkBox_chu.clicked.connect(Widget.mudou_altura)
        self.checkBox_serrano.clicked.connect(Widget.mudou_altura)
        self.checkBox_C_A_P.clicked.connect(Widget.mudou_altura)

        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(Widget)
    # setupUi

    def retranslateUi(self, Widget):
        Widget.setWindowTitle(QCoreApplication.translate("Widget", u"Widget", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab), QCoreApplication.translate("Widget", u"Histograma", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_2), QCoreApplication.translate("Widget", u"Tempo x \u0394Hw", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tab_3), QCoreApplication.translate("Widget", u"Tempo x Hw", None))
        self.pushButton_2.setText(QCoreApplication.translate("Widget", u"Limpar", None))
        self.pushButton.setText(QCoreApplication.translate("Widget", u"Mudar altura", None))
        self.label.setText(QCoreApplication.translate("Widget", u"Camada de solo (m):", None))
        self.lineEdit.setText(QCoreApplication.translate("Widget", u"5", None))
        self.lineEdit.setPlaceholderText(QCoreApplication.translate("Widget", u"5", None))
        self.checkBox_mostrar_precipt.setText(QCoreApplication.translate("Widget", u"Mostrar precipita\u00e7\u00e3o", None))
        self.label_3.setText(QCoreApplication.translate("Widget", u"C\u00e1lculos:", None))
        self.checkBox_serrano.setText(QCoreApplication.translate("Widget", u"Serrano (Adaptado)", None))
        self.checkBox_chu.setText(QCoreApplication.translate("Widget", u"Chu", None))
        self.checkBox_C_A_P.setText(QCoreApplication.translate("Widget", u"C.A.P.", None))
        self.label_2.setText(QCoreApplication.translate("Widget", u"Soil types:", None))
        self.checkBox_coarse.setText(QCoreApplication.translate("Widget", u"Coarse", None))
        self.checkBox_medium.setText(QCoreApplication.translate("Widget", u"Medium", None))
        self.checkBox_mediumfine.setText(QCoreApplication.translate("Widget", u"Medium fine", None))
        self.checkBox_fine.setText(QCoreApplication.translate("Widget", u"Fine", None))
        self.checkBox_veryfine.setText(QCoreApplication.translate("Widget", u"Very fine", None))
        self.label_umidade.setText(QCoreApplication.translate("Widget", u"<html><head/><body><p><span style=\" font-size:12pt;\">\u03b8</span>e (%)</p></body></html>", None))
        self.label_mostra_umidade.setText(QCoreApplication.translate("Widget", u"50%", None))
        self.pushButton_arquivo.setText(QCoreApplication.translate("Widget", u"Selecionar arquivo", None))
    # retranslateUi

