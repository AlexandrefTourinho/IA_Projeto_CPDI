"""
===============================================================================
ARQUIVO: splash.py
AUTOR: Alexandre Tourinho

Splash Screen do IA Projeto CPDI
===============================================================================
"""

import customtkinter as ctk

from app.version import *
from app.config import *
from app.views.dashboard import Dashboard


class SplashScreen(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title(APP_NAME)

        self.geometry("700x450")

        self.resizable(False, False)

        self.center()

        # =====================================================
        # TÍTULO
        # =====================================================

        titulo = ctk.CTkLabel(
            self,
            text=APP_NAME,
            font=("Segoe UI", 32, "bold")
        )

        titulo.pack(pady=(70, 10))

        # =====================================================
        # SUBTÍTULO
        # =====================================================

        subtitulo = ctk.CTkLabel(
            self,
            text="Transformando currículos em oportunidades com Inteligência Artificial",
            font=("Segoe UI", 16)
        )

        subtitulo.pack()

        # =====================================================
        # STATUS
        # =====================================================

        self.status = ctk.CTkLabel(
            self,
            text="Inicializando..."
        )

        self.status.pack(pady=30)

        # =====================================================
        # BARRA DE PROGRESSO
        # =====================================================

        self.progress = ctk.CTkProgressBar(
            self,
            width=500
        )

        self.progress.pack()

        self.progress.set(0)

        self.valor = 0

        self.after(80, self.carregar)

    # =========================================================
    # CENTRALIZA A JANELA
    # =========================================================

    def center(self):

        self.update_idletasks()

        largura = 700
        altura = 450

        x = (self.winfo_screenwidth() // 2) - (largura // 2)
        y = (self.winfo_screenheight() // 2) - (altura // 2)

        self.geometry(f"{largura}x{altura}+{x}+{y}")

    # =========================================================
    # CARREGAMENTO
    # =========================================================

    def carregar(self):

        self.valor += 1

        self.progress.set(self.valor / 100)

        self.status.configure(
            text=f"Carregando sistema... {self.valor}%"
        )

        if self.valor < 100:

            self.after(25, self.carregar)

        else:

            self.status.configure(
                text="Sistema carregado!"
            )

            self.after(800, self.abrir_dashboard)

    # =========================================================
    # ABRE O DASHBOARD
    # =========================================================

    def abrir_dashboard(self):

        try:

            self.destroy()

            dashboard = Dashboard()

            dashboard.mainloop()

        except Exception as erro:

            import traceback

            traceback.print_exc()

            input("\nPressione ENTER para fechar...")