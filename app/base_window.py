"""
Janela Base
Todas as telas do sistema herdarão desta classe.
"""

import customtkinter as ctk

from app.config import *


class BaseWindow(ctk.CTk):

    def __init__(self):

        super().__init__()

        # Tema
        ctk.set_appearance_mode(TEMA)

        ctk.set_default_color_theme("blue")

        self.title(NOME_DO_PROJETO)

        self.geometry(f"{LARGURA}x{ALTURA}")

        self.minsize(1200,700)

        self.centralizar()

    def centralizar(self):

        self.update_idletasks()

        largura = LARGURA
        altura = ALTURA

        largura_tela = self.winfo_screenwidth()
        altura_tela = self.winfo_screenheight()

        x = (largura_tela // 2) - (largura // 2)
        y = (altura_tela // 2) - (altura // 2)

        self.geometry(f"{largura}x{altura}+{x}+{y}")