# This Python file uses the following encoding: utf-8
import sys

from PySide6.QtWidgets import QApplication, QWidget

# Important:
# You need to run the following command to generate the ui_form.py file
#     pyside6-uic form.ui -o ui_form.py, or
#     pyside2-uic form.ui -o ui_form.py
from ui_form import Ui_Widget
from dataclasses import dataclass

import math
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from PySide6.QtWidgets import QMainWindow, QVBoxLayout
from PySide6.QtWidgets import QFileDialog

class Widget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_Widget()
        self.ui.setupUi(self)

        #
        self.ui.checkBox_coarse.setEnabled(False)
        self.ui.checkBox_medium.setEnabled(False)
        self.ui.checkBox_mediumfine.setEnabled(False)
        self.ui.checkBox_fine.setEnabled(False)
        self.ui.checkBox_veryfine.setEnabled(False)
        #
        self.ui.checkBox_mostrar_precipt.setEnabled(False)
        self.ui.checkBox_serrano.setEnabled(False)
        self.ui.checkBox_chu.setEnabled(False)
        self.ui.checkBox_C_A_P.setEnabled(False)
        #
        self.arquivo = None
        #self.ui.horizontalSlider_umidade.setEnabled(False)
        #
        #
        self.cria_graficos()
        #self.ui.horizontalSlider_tempo.setEnabled(False)
    #

    @dataclass(frozen=True)

    class TexturaSolo:
        """Parâmetros hidráulicos de uma classe de textura."""

        nome: str
        theta_r: float       # Teor volumétrico residual de água [-]
        theta_s: float       # Teor volumétrico de água na saturação [-]
        alpha: float         # Parâmetro de van Genuchten [m^-1]
        n: float             # Parâmetro de van Genuchten [-]
        m: float             # Parâmetro de van Genuchten [-]
        Ks: float            # Condutividade hidráulica saturada [m/dia]
        psi_frente_sat: float            # Pressão capilar na frente saturada / Diferença de potencial capilar médio antes e depois da frente saturada [m]
    #

    texturas = {
        "Coarse": TexturaSolo("Coarse", 0.025, 0.366, 4.30, 1.521, 0.342, 0.600, 0.0495),
        "Medium": TexturaSolo("Medium", 0.010, 0.392, 2.49, 1.169, 0.145, 0.121, 0.1101),
        "Medium Fine": TexturaSolo("Medium Fine", 0.010, 0.412, 0.82, 1.218, 0.179, 0.023, 0.1668),
        "Fine": TexturaSolo("Fine", 0.010, 0.481, 1.98, 1.086, 0.079, 0.248, 0.2088),
        "Very Fine": TexturaSolo("Very Fine", 0.010, 0.538, 1.68, 1.073, 0.068, 0.150, 0.3163),
        }
    #

    def cria_graficos(self):
        self.texturas_ativas = set(self.texturas.keys())
        self.texturas_ativas.discard("Coarse")
        self.texturas_ativas.discard("Medium")
        self.texturas_ativas.discard("Fine")
        self.texturas_ativas.discard("Very Fine")
        h = float(self.ui.lineEdit.text())        # Altura da camada de solo ()

        # Gráfico Frente de saturação x tempo
        theta_e_ref = 0.50                      # Teor de água efetivo de referência [-]

        self.figure = Figure()
        self.canvas = FigureCanvas(self.figure)
        layout = QVBoxLayout(self.ui.tab)
        layout.addWidget(self.canvas)
        self.ax = self.figure.add_subplot(111)
        self.formatar_grafico(self.ax, self.figure, self.canvas, xlabel="Tempo de chuva - $t$ (h)", ylabel="Precipitação, $p$ (mm/h)", titulo=("Histograma"), )

        # Gráfico Frente de saturação x umidade
        theta_e_ref2 = 0.50                          # Teor de água efetivo de referência [-]

        self.figure2 = Figure()
        self.canvas2 = FigureCanvas(self.figure2)
        layout2 = QVBoxLayout(self.ui.tab_2)
        layout2.addWidget(self.canvas2)
        self.ax2 = self.figure2.add_subplot(111)
        self.formatar_grafico(self.ax2, self.figure2, self.canvas2, xlabel="Tempo de chuva - $t$ (h)", ylabel="Crescimento da frente de saturação, $h_w$ (m)", titulo=("Crescimento da frente de saturação em função do tempo\n" rf"$\theta_e={100*theta_e_ref2:.0f}\%$"), )

        # Gráfico Frente de saturação x precipitação
        theta_e_ref3 = 0.50                          # Teor de água efetivo de referência [-]

        self.figure3 = Figure()
        self.canvas3 = FigureCanvas(self.figure3)
        layout3 = QVBoxLayout(self.ui.tab_3)
        layout3.addWidget(self.canvas3)
        self.ax3 = self.figure3.add_subplot(111)
        self.formatar_grafico(self.ax3, self.figure3, self.canvas3, xlabel="Tempo de chuva - $t$ (h)", ylabel="Profundidade da frente de saturação, $h_w$ (m)", titulo=("Profundidade da frente de saturação em função do tempo\n" rf"$\theta_e={100*theta_e_ref3:.0f}\%$") )
        self.ax3.axhline(h, color="black", linestyle="--", linewidth=1.2, label=f"Limite da capa: $h={h:g}$ m")
        self.ax3.set_ylim(0, 1.05 * h)
    #

    def theta_i_de_theta_e(self, solo, theta_e):
        """
        Converte o teor de água efetivo em teor volumétrico inicial.

        Parâmetros
        ----------
        solo : TexturaSolo
            Textura utilizada no cálculo.

        theta_e : float ou array
            Teor de água efetivo [-], limitado a 0 < theta_e < 1.

        Retorno
        -------
        float ou array
            Teor volumétrico inicial theta_i [-].
        """

        theta_e = np.asarray(theta_e, dtype=float)

        if np.any((theta_e <= 0) | (theta_e >= 1)):
            raise ValueError("theta_e deve satisfazer 0 < theta_e < 1.")

        return solo.theta_r + theta_e * (solo.theta_s - solo.theta_r)
    #

    def selecionar_arquivo(self):
        self.arquivo, _ = QFileDialog.getOpenFileName(self,"Selecionar arquivo Excel","C:/Users/paulobaccar/Documents","Arquivos Excel (*.xlsx *.xls)")
        #
        if self.arquivo:
            print("Arquivo selecionado:", self.arquivo)
            #
            self.ui.checkBox_coarse.setEnabled(True)
            self.ui.checkBox_medium.setEnabled(True)
            self.ui.checkBox_mediumfine.setEnabled(True)
            self.ui.checkBox_fine.setEnabled(True)
            self.ui.checkBox_veryfine.setEnabled(True)
            #self.ui.horizontalSlider_umidade.setEnabled(True)
            self.ui.checkBox_mostrar_precipt.setEnabled(True)
            self.ui.checkBox_serrano.setEnabled(True)
            self.ui.checkBox_chu.setEnabled(True)
            self.ui.checkBox_C_A_P.setEnabled(True)
            #
            self.dataframe = pd.read_excel(self.arquivo)
            self.criar_histograma()
    #

    def criar_histograma(self):
        self.ax.clear()

        #print(self.dataframe.iloc[0:, 1:2])
        #print(list(range(len(self.dataframe.iloc[0:, 2:4]))))

        t = list(range(len(self.dataframe.iloc[0:, 2:4])))
        precipitacao = self.dataframe["PRECIPITACAO TOTAL, HORARIO(mm)"]#.iloc[0:, 2:4]
        self.ax.bar(t, precipitacao)#, linewidth=2)
        self.formatar_grafico(self.ax, self.figure, self.canvas, xlabel="Tempo de chuva, $t$ (h)", ylabel="Precipitação, $p$ (mm/h)", titulo=("Histograma"), )
        self.canvas.draw_idle()
        self.delta_hw_calcular_Serrano()
        self.ax3.clear()
        self.mudou_altura()
        #self.hw_total_calcular()
    #

    def calcular_hw(self, solo, t, p, theta_i, h=5.0):
        """
        Calcula a profundidade da frente de saturação pelo modelo de Green–Ampt.

        A função utiliza a curva de retenção de van Genuchten e a aproximação
        explícita de Serrano para o período posterior ao empoçamento.

        Parâmetros
        ----------
        solo : TexturaSolo
            Textura e parâmetros hidráulicos do solo.

        t : float ou array
            Tempo decorrido de chuva [h].

        p : float ou array
            Intensidade da precipitação [mm/h].

        theta_i : float ou array
            Teor volumétrico inicial de água [-].

        h : float, padrão 5.0
            Espessura máxima da capa de solo [m].

        Retorno
        -------
        float ou numpy.ndarray
            Profundidade da frente de saturação, limitada a h [m].

        Observações
        -----------
        - t é convertido internamente de horas para dias.
        - p é convertido internamente de mm/h para m/dia.
        - O empoçamento somente é considerado quando p > Ks.
        - A função aceita números individuais ou vetores compatíveis.
        """

        # Compatibiliza escalares e vetores de entrada
        t, p, theta_i = np.broadcast_arrays(
            np.asarray(t, dtype=float),
            np.asarray(p, dtype=float),
            np.asarray(theta_i, dtype=float),
        )

        forma, escalar = t.shape, t.ndim == 0
        t, p, theta_i = (x.ravel() for x in (t, p, theta_i))

        # Verificações básicas
        if np.any(t < 0):
            raise ValueError("O tempo t não pode ser negativo.")

        if np.any(p < 0):
            raise ValueError("A precipitação p não pode ser negativa.")

        if h <= 0:
            raise ValueError("A espessura h deve ser positiva.")

        if np.any((theta_i <= solo.theta_r) | (theta_i >= solo.theta_s)):
            raise ValueError(
                f"Para {solo.nome}, theta_i deve estar entre "
                f"{solo.theta_r} e {solo.theta_s}."
            )

        # Conversões: horas para dias e mm/h para m/dia
        t = t / 24.0
        p = p * 24.0 / 1000.0

        # Estado hidráulico inicial
        theta_e = (theta_i - solo.theta_r) / (solo.theta_s - solo.theta_r)
        delta_theta = solo.theta_s - theta_i

        # Carga da frente e parâmetro capilar de Green–Ampt
        Hf = (1.0 / solo.alpha) * (theta_e ** (-1.0 / solo.m) - 1.0) ** (1.0 / solo.n)
        a = Hf * delta_theta

        # Antes do empoçamento: toda a chuva infiltra
        F = p * t

        # Tempo de empoçamento, calculado somente quando p > Ks
        empoça = p > solo.Ks
        tp = np.full_like(F, np.inf)
        tp[empoça] = solo.Ks * a[empoça] / (p[empoça] * (p[empoça] - solo.Ks))

        # Correção de Serrano após o empoçamento
        depois = empoça & (t >= tp)

        if np.any(depois):
            Fp = p[depois] * tp[depois]
            F0 = solo.Ks * (t[depois] - tp[depois]) + Fp

            F[depois] = (
                F0
                + a[depois]
                * np.log((F0 + a[depois]) / (Fp + a[depois]))
                * (F0 + a[depois])
                / F0
            )

        # Converte infiltração acumulada em profundidade e aplica hw <= h
        hw = np.minimum(F / delta_theta, h).reshape(forma)

        return hw.item() if escalar else hw
    #

    def formatar_grafico(self, ax, figure, canvas, xlabel, ylabel, titulo):
        #h = float(self.ui.lineEdit.text())        # Altura da camada de solo ()

        """Aplica a mesma formatação aos três gráficos."""

        #plt.xlabel(xlabel, fontsize=13)
        #plt.ylabel("Profundidade da frente de saturação, $h_w$ (m)", fontsize=13)
        #plt.title(titulo, fontsize=13)
        #plt.axhline(h, color="black", linestyle="--", linewidth=1.2, label=f"Limite da capa: $h={h:g}$ m")
        #plt.ylim(0, 1.05 * h)
        #plt.grid(alpha=0.30)
        #plt.legend(fontsize=10, ncol=2)
        #plt.tight_layout()
        #plt.show()

        # Mudou para

        ax.set_xlabel(xlabel, fontsize="medium")
        #ax.set_ylabel("Profundidade da frente de saturação, $h_w$ (m)", fontsize=13)
        ax.set_ylabel(ylabel, fontsize="medium")
        ax.set_title(titulo, fontsize="medium")
        #ax.axhline(h, color="black", linestyle="--", linewidth=1.2, label=f"Limite da capa: $h={h:g}$ m")
        #ax.set_ylim(0, 1.05 * h)
        ax.grid(alpha=0.30)
        ax.legend(fontsize="small", ncol=3)
        figure.tight_layout()
        canvas.draw()
    #

    def muda_coarse(self):
        if self.ui.checkBox_coarse.isChecked() == True:
                #self.texturas["Coarse"] = self.TexturaSolo("Coarse", 0.025, 0.366, 4.30, 1.521, 0.342, 0.600)
                self.texturas_ativas.add("Coarse")
                print("Mostrar solo Coarse")
        else:
                #self.texturas.pop("Coarse", None)
                self.texturas_ativas.discard("Coarse")
                print("Não mostrar solo Coarse")

        #self.frente_saturacao_x_tempo()
        #self.frente_saturacao_x_umidade()
        #self.frente_saturacao_x_precipitacao()
        self.delta_hw_calcular_Serrano()
        #self.hw_total_calcular()
        self.mudou_altura()
    #

    def muda_medium(self):
        if self.ui.checkBox_medium.isChecked() == True:
                #self.texturas["Medium"] = self.TexturaSolo("Medium", 0.010, 0.392, 2.49, 1.169, 0.145, 0.121)
                self.texturas_ativas.add("Medium")
                print("Mostrar solo Medium")
        else:
                #self.texturas.pop("Medium", None)
                self.texturas_ativas.discard("Medium")
                print("Não mostrar solo Medium")

        #self.frente_saturacao_x_tempo()
        #self.frente_saturacao_x_umidade()
        #self.frente_saturacao_x_precipitacao()
        self.delta_hw_calcular_Serrano()
        #self.hw_total_calcular()
        self.mudou_altura()
    #

    def muda_mediumfine(self):
        if self.ui.checkBox_mediumfine.isChecked() == True:
                #self.texturas["Medium Fine"] = self.TexturaSolo("Medium Fine", 0.010, 0.412, 0.82, 1.218, 0.179, 0.023)
                self.texturas_ativas.add("Medium Fine")
                print("Mostrar solo Medium Fine")
        else:
                #self.texturas.pop("Medium Fine", None)
                self.texturas_ativas.discard("Medium Fine")
                print("Não mostrar solo Medium Fine")

        #self.frente_saturacao_x_tempo()
        #self.frente_saturacao_x_umidade()
        #self.frente_saturacao_x_precipitacao()
        self.delta_hw_calcular_Serrano()
        #self.hw_total_calcular()
        self.mudou_altura()
    #

    def muda_fine(self):
        if self.ui.checkBox_fine.isChecked() == True:
                #self.texturas["Fine"] = self.TexturaSolo("Fine", 0.010, 0.481, 1.98, 1.086, 0.079, 0.248)
                self.texturas_ativas.add("Fine")
                print("Mostrar solo Fine")
        else:
                #self.texturas.pop("Fine", None)
                self.texturas_ativas.discard("Fine")
                print("Não mostrar solo Fine")

        #self.frente_saturacao_x_tempo()
        #self.frente_saturacao_x_umidade()
        #self.frente_saturacao_x_precipitacao()
        self.delta_hw_calcular_Serrano()
        #self.hw_total_calcular()
        self.mudou_altura()
    #

    def muda_veryfine(self):
        if self.ui.checkBox_veryfine.isChecked() == True:
                #self.texturas["Very Fine"] = self.TexturaSolo("Very Fine", 0.010, 0.538, 1.68, 1.073, 0.068, 0.150)
                self.texturas_ativas.add("Very Fine")
                print("Mostrar solo Very Fine")
        else:
                #self.texturas.pop("Fine", None)
                self.texturas_ativas.discard("Very Fine")
                print("Não mostrar solo Very Fine")

        #self.frente_saturacao_x_tempo()
        #self.frente_saturacao_x_umidade()
        #self.frente_saturacao_x_precipitacao()
        self.delta_hw_calcular_Serrano()
        #self.hw_total_calcular()
        self.mudou_altura()
    #

    def delta_hw_calcular_Serrano(self):
        h = float(self.ui.lineEdit.text())                                              # Altura da camada de solo ()
        theta_e_ref2 = self.ui.horizontalSlider_umidade.value()/100                     # Teor de água efetivo de referência [-]
        t = list(range(len(self.dataframe.iloc[0:, 2:4])))                              # Tempo [h]
        p_histograma = self.dataframe.iloc[0:, 2:4].to_numpy()                          # Precipitação de referência [mm/h]
        #self.delta_hw = list()

        self.ax2.clear()

        for nome, solo in self.texturas.items():
            if nome in self.texturas_ativas:
                self.delta_hw = list()
                theta_i = self.theta_i_de_theta_e(solo, theta_e_ref2)
                for precipitacao_por_hora in p_histograma:
                    self.new_delta_hw = self.calcular_hw(solo, t=1, p=precipitacao_por_hora, theta_i=theta_i, h=h)
                    self.delta_hw.append(self.new_delta_hw)
                    self.cores_texturas = {
                        "Coarse": "tab:blue",
                        "Medium": "tab:orange",
                        "Medium Fine": "tab:green",
                        "Fine": "tab:red",
                        "Very Fine": "tab:purple",}
                self.ax2.plot(t, self.delta_hw, linewidth=2, label="Serrano - "+solo.nome, color=self.cores_texturas[solo.nome])

        self.formatar_grafico(self.ax2, self.figure2, self.canvas2, xlabel="Tempo de chuva, $t$ (h)", ylabel="Crescimento da frente de saturação, $h_w$ (m)", titulo=("Crescimento da frente de saturação em função do tempo\n" rf"$\theta_e={100*theta_e_ref2:.0f}\%$"), )
        self.canvas2.draw_idle()
    #

    def hw_total_calcular_Serrano(self):
        print("Serrano")
        h = float(self.ui.lineEdit.text())                                              # Altura da camada de solo ()
        theta_e_ref3 = self.ui.horizontalSlider_umidade.value()/100                     # Teor de água efetivo de referência [-]
        t = list(range(len(self.dataframe.iloc[0:, 2:4])))                              # Tempo [h]
        p_histograma = self.dataframe.iloc[0:, 2:4].to_numpy()                          # Precipitação de referência [mm/h]

        #self.ax3.clear()

        for nome, solo in self.texturas.items():
            if nome in self.texturas_ativas:
                self.hw_total = list()
                theta_i = self.theta_i_de_theta_e(solo, theta_e_ref3)
                for precipitacao_por_hora in p_histograma:
                    self.new_delta_hw = self.calcular_hw(solo, t=1, p=precipitacao_por_hora, theta_i=theta_i, h=h)
                    #
                    if self.hw_total:
                        self.hw_total.append((self.hw_total[-1] + self.new_delta_hw).item())
                        #self.hw_total.append(float(self.hw_total[-1] + self.new_delta_hw))
                    else:
                        self.hw_total.append((self.new_delta_hw).item())
                        #self.hw_total.append(float(self.new_delta_hw))
                    #
                    self.cores_texturas = {
                        "Coarse": "tab:blue",
                        "Medium": "tab:orange",
                        "Medium Fine": "tab:green",
                        "Fine": "tab:red",
                        "Very Fine": "tab:purple",}
                #print("---------------------------")
                self.hw_total = [min(x, h) for x in self.hw_total]
                self.ax3.plot(t, self.hw_total, linewidth=2, label="Serrano - "+solo.nome, color=self.cores_texturas[solo.nome], linestyle="-.")
        #
        #self.ax3.axhline(h, color="black", linestyle="--", linewidth=1.2, label=f"Limite da capa: $h={h:g}$ m")
        #self.ax3.set_ylim(0, 1.05 * h)
        #self.formatar_grafico(self.ax3, self.figure3, self.canvas3, xlabel="Tempo de chuva, $t$ (h)", ylabel="Profundidade da frente de saturação, $h_w$ (m)", titulo=("Profundidade da frente de saturação em função do tempo\n" rf"$\theta_e={100*theta_e_ref3:.0f}\%$"), )
        #self.canvas3.draw_idle()
    #

    def eq_Fp_Chu(self, tau):
        """Resolve x - ln(1 + x) = tau, com x = Fp/SM (eq. 28), por Newton."""
        if tau <= 0:
            return 0.0
        x = max(math.sqrt(2.0 * tau), tau)
        for _ in range(100):
            g = x - math.log1p(x) - tau
            x_novo = x - g * (1.0 + x) / x
            if x_novo <= 0:
                x_novo = x / 2.0
            if abs(x_novo - x) < 1e-12:
                return x_novo
            x = x_novo
        return x
    #

    def calcular_frente_chu(self, p0_antecedente=False):
        print("Chu")
        """
        Retorna um dicionário de arrays numpy, todos com o tamanho de t_histograma:
          t  tempo (h)
          P  precipitação acumulada (m)
          I  intensidade (m/h)
          F  infiltração acumulada (m)
          R  excesso acumulado (m)
          f  taxa de infiltração (m/h)
          r  taxa de excesso (m/h)
          L  profundidade da frente (m)  empocado  booleano
        O índice 0 corresponde ao instante inicial (I, f e r valem 0 nele).
        """
        h = float(self.ui.lineEdit.text())                                                                # Altura da camada de solo ()
        t_histograma = np.linspace(0, 47, 48)                                                             # Tempo [h]
        p_histograma = np.full(len(t_histograma), self.dataframe["PRECIPITACAO TOTAL, HORARIO(mm)"]/1000) # Precipitação de referência - Histograma[mm/h] transformado em m/h
        #S = float(self.ui.lineEdit_SM.text())
        #print("S: ", S)

        for nome, solo in self.texturas.items():
            if nome in self.texturas_ativas:
                K = float(solo.Ks/2)
                S = float(solo.psi_frente_sat)

                print("S: ", S)
                print("K: ", K)
                print("Nome: ", nome)

                t_histograma_array = np.asarray(t_histograma, dtype=float)
                p_histograma_array = np.asarray(p_histograma, dtype=float)

                theta_e_ref = self.ui.horizontalSlider_umidade.value()/100                                       # Teor de água efetivo de referência [-]
                theta_i = self.theta_i_de_theta_e(solo, theta_e_ref)
                theta_i = float(theta_i)
                n_pts = t_histograma_array.size

                SM = S * (solo.theta_s - theta_i)
                print("SM: ", SM)

                if t_histograma_array.shape != p_histograma_array.shape or t_histograma_array.ndim != 1 or t_histograma_array.size < 2:
                    raise ValueError("t_histograma e p_histograma devem ser vetores do mesmo tamanho (>= 2).")
                if np.any(np.diff(t_histograma_array) <= 0):
                    raise ValueError("t_histograma deve ser estritamente crescente.")
                if np.any(p_histograma_array < 0):
                    raise ValueError("p_histograma não pode ter valores negativos.")
                if K <= 0 or SM <= 0 or theta_e_ref <= 0:
                    raise ValueError("k, SM e theta_e_ref devem ser positivos.")

                # Precipitação acumulada
                P = np.zeros(n_pts)
                P[0] = p_histograma_array[0] if p0_antecedente else 0.0
                P[1:] = P[0] + np.cumsum(p_histograma_array[1:])

                I = np.zeros(n_pts)
                F = np.zeros(n_pts)
                R = np.zeros(n_pts)
                f = np.zeros(n_pts)
                r = np.zeros(n_pts)
                empocado_v = np.zeros(n_pts, dtype=bool)
                F[0] = P[0]

                R_ant = 0.0
                empocado = False
                tp = ts = 0.0

                for n in range(1, n_pts):
                    #print("N: ", n)
                    #print("Empoçado: ", empocado)
                    t0, t1 = t_histograma_array[n - 1], t_histograma_array[n]
                    P0, P1 = P[n - 1], P[n]
                    In = (P1 - P0) / (t1 - t0)                                         # eq. 20

                    if not empocado:
                        if In > K and P1 - R_ant - K * SM / (In - K) > 0:              # Cu, eq. 38/44
                            tp = max((K * SM / (In - K) - P0 + R_ant) / In + t0, t0)   # eq. 22
                            F0 = P0 + (tp - t0) * In - R_ant                           # eq. 21 e 12
                            x0 = F0 / SM
                            ts = (x0 - math.log1p(x0)) * SM / K if F0 > 0 else 0.0     # eq. 19
                            empocado = True
                        else:
                            Fn, Rn, fn = P1 - R_ant, R_ant, In                         # eq. 23-25

                    if empocado:
                        #print("Empoçou")
                        Fp = SM * self.eq_Fp_Chu(K * (t1 - tp + ts) / SM)         # eq. 28
                        if P1 - Fp - R_ant > 0:                                        # Cp, eq. 45
                            Fn = Fp
                            Rn = max(R_ant, P1 - Fp)                                   # eq. 30-31 (D = 0)
                            fn = K * (1.0 + SM / Fp)                                   # eq. 29
                        else:                                                          # eq. 49
                            empocado = False
                            Fn, Rn, fn = P1 - R_ant, R_ant, In                         # eq. 24
                    #

                    I[n], F[n], R[n], f[n] = In, Fn, Rn, fn
                    r[n] = max(In - fn, 0.0) if empocado else 0.0                      # eq. 65
                    empocado_v[n] = empocado
                    R_ant = Rn
                #
                prof_frente_sat = [min(x, h) for x in F/(solo.theta_s - theta_i)]
                #prof_frente_sat_teste = [min(x, h) for x in F/theta_i]
                self.ax3.plot(t_histograma, prof_frente_sat, linewidth=2, label="Chu - "+solo.nome, color=self.cores_texturas[solo.nome], linestyle="--")
                #self.ax3.plot(t_histograma, prof_frente_sat_teste, linewidth=2, label="Teste Chu 2", color="pink")
                self.ax3.legend()
            #
        #
    #

    def capacidade_CAP(self, F, K, S):
        """Capacidade de infiltração fp = K (1 + S/F)  (m/h)."""
        if F <= 0:
            return math.inf
        return K * (1.0 + S / F)


    def green_ampt_empocado_CAP(self, F0, dt, K, S):
        """
        Infiltração acumulada após 'dt' horas de empoçamento, partindo de F0:
            K·dt = (F − F0) − S·ln[(S + F)/(S + F0)]
        Resolvida por Newton-Raphson com salvaguarda de bisseção.
        """
        if dt <= 0:
            return F0
        if S <= 0:
            return F0 + K * dt

        def g(F):
            return (F - F0) - S * math.log((S + F) / (S + F0)) - K * dt

        lo = F0 + K * dt                               # g(lo) <= 0
        hi = F0 + K * dt + math.sqrt(2.0 * S * K * dt) + S   # g(hi) >= 0
        while g(hi) < 0:
            hi *= 2.0
        F = 0.5 * (lo + hi)
        for _ in range(100):
            valor = g(F)
            if abs(valor) < 1e-12:
                break
            if valor > 0:
                hi = F
            else:
                lo = F
            derivada = F / (S + F)
            F_novo = F - valor / derivada if derivada > 0 else 0.5 * (lo + hi)
            if not (lo < F_novo < hi):
                F_novo = 0.5 * (lo + hi)
            F = F_novo
        return F


    def passo_CAP(self):
        print("C. A. P.")
        """
        Um intervalo de chuva constante (intensidade r = P/dt).
        Retorna (F_final, infiltrado, escoado, condição, fp_inicial, tempo_empoçamento).
        """
        h = float(self.ui.lineEdit.text())                                                                # Altura da camada de solo ()
        t_histograma = np.linspace(0, 47, 48)                                                             # Tempo [h]
        p_histograma = np.full(len(t_histograma), self.dataframe["PRECIPITACAO TOTAL, HORARIO(mm)"]/1000) # Precipitação de referência - Histograma[mm/h] transformado em m/h
        #S = float(self.ui.lineEdit_SM.text())
        theta_e_ref = self.ui.horizontalSlider_umidade.value()/100                                        # Teor de água efetivo de referência [-]
        dts = np.ones(48) #np.linspace(1, 48)

        #print(t_histograma)
        #print(p_histograma)
        #print(dts)
        #print("S: ", S)

        for nome, solo in self.texturas.items():
            if nome in self.texturas_ativas:
                K = float(solo.Ks/2/24)
                S = float(solo.psi_frente_sat)
                print("S: ", S)
                #print(K)

                prof_frente_sat_3 = []
                #
                KPA_PARA_M = 1.0 / 9.80665   # 1 kPa ≈ 0,10197 m de coluna d'água
                EXPOENTE_X = 6               # GAM6: Ψb = Ψi^(1/6)
                #
                theta_i = self.theta_i_de_theta_e(solo, theta_e_ref)
                delta_theta = solo.theta_s - theta_i
                #
                Se = (theta_i - solo.theta_r) / (solo.theta_s - solo.theta_r)
                psi_i_m = (1.0 / solo.alpha) * (Se ** (-1.0 / solo.m) - 1.0) ** (1.0 / solo.n)
                psi_i = psi_i_m * 9.80665                                                           # Converte de m para KPa
                psi_b_kpa = psi_i ** (1.0 / EXPOENTE_X)
                psi_b_m = psi_b_kpa * KPA_PARA_M
                S = psi_b_m * delta_theta

                F0, escoado_total, linhas = 0.0, 0.0, []
                for T, P, dt in zip(t_histograma, p_histograma, dts):
                    r = P / dt
                    fp0 = self.capacidade_CAP(F0, K, S)

                    if r > fp0:
                        # Sim: empoçado durante todo o intervalo
                        F = self.green_ampt_empocado_CAP(F0, dt, K, S)
                        F = min(F, F0 + P)
                        cond, tau = "Com empoçamento", 0.0

                    elif r <= K or F0 + P <= S * K / (r - K):
                        # Não: toda a chuva infiltra (o "or" só calcula Fp quando r > K)
                        F = F0 + P
                        cond, tau = "Sem empoçamento", None

                    else:
                        # O empoçamento começa dentro do intervalo
                        Fp = S * K / (r - K)
                        tau = max(0.0, (Fp - F0) / r)
                        F = self.green_ampt_empocado_CAP(max(F0, Fp), dt - tau, K, S)
                        F = min(F, F0 + P)
                        cond = "Empoçamento iniciou"

                    inf = F - F0
                    esc = P - inf
                    escoado_total += esc
                    z_f = min(F / delta_theta, h)
                    linhas.append([T, P, dt, r, fp0 if math.isfinite(fp0) else None, cond, tau, inf, esc, F, escoado_total, z_f])

                    F0 = F   # carrega a infiltração acumulada para o próximo intervalo
                    prof_frente_sat_3.append(z_f)
                #
                #for linha in linhas:
                    #print(" | ".join("-" if v is None else f"{v:.6g}" if isinstance(v, (int, float)) else str(v) for v in linha))
                    #
                #
                self.ax3.plot(t_histograma, prof_frente_sat_3, linewidth=2, label="C.A.P. - "+solo.nome, color=self.cores_texturas[solo.nome], linestyle=":")
                self.ax3.legend()
                #
            #
        #
        self.formatar_grafico(self.ax3, self.figure3, self.canvas3, xlabel="Tempo de chuva, $t$ (h)", ylabel="Profundidade da frente de saturação, $h_w$ (m)", titulo=("Profundidade da frente de saturação em função do tempo\n" rf"$\theta_e={100*theta_e_ref:.0f}\%$"), )
    #

    def mudou_a_tab(self):
        if self.ui.tabWidget.tabText(self.ui.tabWidget.currentIndex()) == "Histograma":
                print("Mudou para a tab 'Histograma'!")
        elif self.ui.tabWidget.tabText(self.ui.tabWidget.currentIndex()) == "Tempo x ΔHw":
                print("Mudou para a tab 'Tempo x Delta Hw'!")
        else:
                print("Mudou para a tab 'Tempo x Hw'!")
    #

    def mudou_altura(self):
        if self.arquivo:
            #print("Mudou a altura do solo.")
            print("--------------------------------------------")
            #
            self.delta_hw_calcular_Serrano()
            self.ax3.clear()
            h = float(self.ui.lineEdit.text())                                                                # Altura da camada de solo ()
            theta_e_ref3 = self.ui.horizontalSlider_umidade.value()/100                     # Teor de água efetivo de referência [-]
            self.ordem_legenda = ["Serrano - Coarse", "Serrano - Medium", "Serrano - Medium Fine", "Serrano - Fine", "Serrano - Very Fine",
                                    "Chu - Coarse", "Chu - Medium", "Chu - Medium Fine", "Chu - Fine", "Chu - Very Fine",
                                    "C.A.P. - Coarse", "C.A.P. - Medium", "C.A.P. - Medium Fine", "C.A.P. - Fine", "C.A.P. - Very Fine", f"Limite da capa: $h={h:g}$ m"]
            #
            if self.ui.checkBox_serrano.isChecked() == True:
                self.hw_total_calcular_Serrano()
            if self.ui.checkBox_chu.isChecked() == True:
                self.calcular_frente_chu()
            if self.ui.checkBox_C_A_P.isChecked() == True:
                self.passo_CAP()
            #
            if self.ui.checkBox_mostrar_precipt.isChecked() == True:
                t_histograma = np.linspace(0, 47, 48)                                                             # Tempo [h]
                p_histograma = np.full(len(t_histograma), self.dataframe["PRECIPITACAO TOTAL, HORARIO(mm)"]/1000) # Precipitação de referência - Histograma[mm/h] transformado em m/h

                # Eixo das barras: recria sem acumular eixos antigos
                if getattr(self, "ax4", None) is not None and self.ax4 in self.figure3.axes:
                    self.ax4.remove()
                self.ax4 = self.ax3.twinx()
                p_mm = np.asarray(p_histograma, dtype=float) * 1000  # m/h -> mm/h
                barras = self.ax4.bar(t_histograma, p_mm, width=0.8, color="tab:blue", alpha=0.35, label="Precipitação")
                p_max = max(p_mm.max(), 1e-9)

                # Altura máxima alcançada pelas linhas no ax3
                linha_max = max(np.nanmax(np.asarray(l.get_ydata(), dtype=float))
                    for l in self.ax3.get_lines())
                y3_max = self.ax3.get_ylim()[1]
                fracao = linha_max / y3_max if linha_max > 0 else 1.0

                # Barra mais alta na mesma altura visual da linha mais alta
                self.ax4.set_ylim(0, p_max / fracao)
                self.ax4.set_ylabel("Precipitação (mm/h)")

                # Linhas desenhadas por cima das barras
                self.ax3.set_zorder(self.ax4.get_zorder() + 1)
                self.ax3.patch.set_visible(False)

                # Legenda na ordem definida, com as barras no final
                handles, labels = self.ax3.get_legend_handles_labels()
                lookup = dict(zip(labels, handles))
                ordem = [l for l in self.ordem_legenda if l in lookup]
                self.ax3.legend([lookup[l] for l in ordem] + [barras], ordem + ["Precipitação"], fontsize="small", loc="best", ncol=2)
            #
            self.ax3.axhline(h, color="black", linestyle="--", linewidth=1.2, label=f"Limite da capa: $h={h:g}$ m")
            self.ax3.set_ylim(0, 1.05 * h)
            self.formatar_grafico(self.ax3, self.figure3, self.canvas3, xlabel="Tempo de chuva, $t$ (h)", ylabel="Profundidade da frente de saturação, $h_w$ (m)", titulo=("Profundidade da frente de saturação em função do tempo\n" rf"$\theta_e={100*theta_e_ref3:.0f}\%$"), )
            self.canvas3.draw_idle()
            self.figure3.tight_layout()
        else:
            print("Olá!")
            h = float(self.ui.lineEdit.text())        # Altura da camada de solo ()
            #
            theta_e_ref3 = self.ui.horizontalSlider_umidade.value()/100                      # Teor de água efetivo de referência [-]
            self.ax3.clear()
            self.formatar_grafico(self.ax3, self.figure3, self.canvas3, xlabel="Tempo de chuva, $t$ (h)", ylabel="Profundidade da frente de saturação, $h_w$ (m)", titulo=("Profundidade da frente de saturação em função do tempo\n" rf"$\theta_e={100*theta_e_ref3:.0f}\%$"), )
            self.ax3.axhline(h, color="black", linestyle="--", linewidth=1.2, label=f"Limite da capa: $h={h:g}$ m")
            self.ax3.set_ylim(0, 1.05 * h)
    #

    def atualiza_umidade(self):
        #self.ui.label_mostra_umidade.setText( str(self.ui.horizontalSlider_umidade.value())  + " %")
        #
        if self.arquivo:
            #print("Mudou a umidade do solo.")
            #
            self.ui.label_mostra_umidade.setText( str(self.ui.horizontalSlider_umidade.value())  + " %")
            self.delta_hw_calcular_Serrano()
            self.ax3.clear()
            h = float(self.ui.lineEdit.text())                                                                # Altura da camada de solo ()
            theta_e_ref3 = self.ui.horizontalSlider_umidade.value()/100                     # Teor de água efetivo de referência [-]
            self.ordem_legenda = ["Serrano - Coarse", "Serrano - Medium", "Serrano - Medium Fine", "Serrano - Fine", "Serrano - Very Fine",
                                    "Chu - Coarse", "Chu - Medium", "Chu - Medium Fine", "Chu - Fine", "Chu - Very Fine",
                                    "C.A.P. - Coarse", "C.A.P. - Medium", "C.A.P. - Medium Fine", "C.A.P. - Fine", "C.A.P. - Very Fine", f"Limite da capa: $h={h:g}$ m"]
            #
            if self.ui.checkBox_serrano.isChecked() == True:
                self.hw_total_calcular_Serrano()
            if self.ui.checkBox_chu.isChecked() == True:
                self.calcular_frente_chu()
            if self.ui.checkBox_C_A_P.isChecked() == True:
                self.passo_CAP()
            #
            if self.ui.checkBox_mostrar_precipt.isChecked() == True:
                t_histograma = np.linspace(0, 47, 48)                                                             # Tempo [h]
                p_histograma = np.full(len(t_histograma), self.dataframe["PRECIPITACAO TOTAL, HORARIO(mm)"]/1000) # Precipitação de referência - Histograma[mm/h] transformado em m/h

                # Eixo das barras: recria sem acumular eixos antigos
                if getattr(self, "ax4", None) is not None and self.ax4 in self.figure3.axes:
                    self.ax4.remove()
                self.ax4 = self.ax3.twinx()
                p_mm = np.asarray(p_histograma, dtype=float) * 1000  # m/h -> mm/h
                barras = self.ax4.bar(t_histograma, p_mm, width=0.8, color="tab:blue", alpha=0.35, label="Precipitação")
                p_max = max(p_mm.max(), 1e-9)

                # Altura máxima alcançada pelas linhas no ax3
                linha_max = max(np.nanmax(np.asarray(l.get_ydata(), dtype=float))
                    for l in self.ax3.get_lines())
                y3_max = self.ax3.get_ylim()[1]
                fracao = linha_max / y3_max if linha_max > 0 else 1.0

                # Barra mais alta na mesma altura visual da linha mais alta
                self.ax4.set_ylim(0, p_max / fracao)
                self.ax4.set_ylabel("Precipitação (mm/h)")

                # Linhas desenhadas por cima das barras
                self.ax3.set_zorder(self.ax4.get_zorder() + 1)
                self.ax3.patch.set_visible(False)

                # Legenda na ordem definida, com as barras no final
                handles, labels = self.ax3.get_legend_handles_labels()
                lookup = dict(zip(labels, handles))
                ordem = [l for l in self.ordem_legenda if l in lookup]
                self.ax3.legend([lookup[l] for l in ordem] + [barras], ordem + ["Precipitação"], fontsize="small", loc="best", ncol=2)
            #
            self.ax3.axhline(h, color="black", linestyle="--", linewidth=1.2, label=f"Limite da capa: $h={h:g}$ m")
            self.ax3.set_ylim(0, 1.05 * h)
            self.formatar_grafico(self.ax3, self.figure3, self.canvas3, xlabel="Tempo de chuva, $t$ (h)", ylabel="Profundidade da frente de saturação, $h_w$ (m)", titulo=("Profundidade da frente de saturação em função do tempo\n" rf"$\theta_e={100*theta_e_ref3:.0f}\%$"), )
            self.canvas3.draw_idle()
            self.figure3.tight_layout()
        else:
            self.ui.label_mostra_umidade.setText( str(self.ui.horizontalSlider_umidade.value())  + " %")
    #

    def limpar_graficos(self):
        print("Limpo!")
        h = float(self.ui.lineEdit.text())        # Altura da camada de solo ()

        # Histograma
        theta_e_ref = self.ui.horizontalSlider_umidade.value()/100                      # Teor de água efetivo de referência [-]
        self.ax.clear()
        self.formatar_grafico(self.ax, self.figure, self.canvas, xlabel="Tempo de chuva, $t$ (h)", ylabel="Precipitação, $p$ (mm/h)", titulo=("Histograma\n" rf"$\theta_e={100*theta_e_ref:.0f}\%$"), )

        # Gráfico Delta Hw x tempo
        theta_e_ref2 = self.ui.horizontalSlider_umidade.value()/100                      # Teor de água efetivo de referência [-]
        self.ax2.clear()
        self.formatar_grafico(self.ax2, self.figure2, self.canvas2, xlabel="Tempo de chuva, $t$ (h)", ylabel="Crescimento da frente de saturação, $h_w$ (m)", titulo=("Crescimento da frente de saturação em função do tempo\n" rf"$\theta_e={100*theta_e_ref2:.0f}\%$"), )

        # Gráfico Hw x tempo
        theta_e_ref3 = self.ui.horizontalSlider_umidade.value()/100                      # Teor de água efetivo de referência [-]
        self.ax3.clear()
        self.formatar_grafico(self.ax3, self.figure3, self.canvas3, xlabel="Tempo de chuva, $t$ (h)", ylabel="Profundidade da frente de saturação, $h_w$ (m)", titulo=("Profundidade da frente de saturação em função do tempo\n" rf"$\theta_e={100*theta_e_ref3:.0f}\%$"), )
        self.ax3.axhline(h, color="black", linestyle="--", linewidth=1.2, label=f"Limite da capa: $h={h:g}$ m")
        self.ax3.set_ylim(0, 1.05 * h)
    #

if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = Widget()
    widget.show()
    sys.exit(app.exec())
