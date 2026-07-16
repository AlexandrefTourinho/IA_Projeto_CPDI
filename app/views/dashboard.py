"""
===============================================================================
ARQUIVO: dashboard.py
AUTOR: Alexandre Tourinho

Dashboard Principal do IA Projeto CPDI
===============================================================================
"""

# =============================================================================
# IMPORTAÇÕES
# =============================================================================

import os
import re
import customtkinter as ctk

from app.base_window import BaseWindow
from app.config import *
from app.utils.file_manager import selecionar_curriculo
from app.services.document_reader import ler_documento
from app.services.gemini_service import GeminiService
from tkinter import filedialog
from tkinter import messagebox

from app.services.pdf_service import PDFService


# =============================================================================
# CLASSE DASHBOARD
# =============================================================================

class Dashboard(BaseWindow):

    def __init__(self):

        super().__init__()

        # Currículo selecionado
        self.curriculo = None

        # Serviço Gemini
        self.gemini = GeminiService()

        # Serviço PDF
        self.pdf = PDFService()

        # Cria a interface
        self.criar_interface()

    # =========================================================================
    # INTERFACE
    # =========================================================================

    def criar_interface(self):

        # ---------------------------------------------------------------------
        # GRID PRINCIPAL
        # ---------------------------------------------------------------------

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)

        # ---------------------------------------------------------------------
        # MENU LATERAL
        # ---------------------------------------------------------------------

        menu = ctk.CTkFrame(
            self,
            width=220,
            corner_radius=0
        )

        menu.grid(
            row=0,
            column=0,
            sticky="ns"
        )

        menu.grid_propagate(False)

        titulo = ctk.CTkLabel(
            menu,
            text="IA Projeto\nCPDI",
            font=("Segoe UI", 26, "bold")
        )

        titulo.pack(pady=30)

        botoes = [
            "🏠 Dashboard",
            "📄 Analisar Currículo",
            "📊 Histórico",
            "📑 Relatórios",
            "⚙ Configurações",
            "🚪 Sair"
        ]

        for texto in botoes:

            botao = ctk.CTkButton(
                menu,
                text=texto,
                width=180,
                height=45
            )

            botao.pack(pady=8)

        # ---------------------------------------------------------------------
        # ÁREA PRINCIPAL
        # ---------------------------------------------------------------------

        principal = ctk.CTkFrame(self)

        principal.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=15,
            pady=15
        )

        principal.grid_columnconfigure(0, weight=1)
        principal.grid_columnconfigure(1, weight=1)

        # Guarda referência
        self.principal = principal

        # ---------------------------------------------------------------------
        # TÍTULO
        # ---------------------------------------------------------------------

        titulo = ctk.CTkLabel(
            principal,
            text="Dashboard",
            font=("Segoe UI", 30, "bold")
        )

        titulo.grid(
            row=0,
            column=0,
            sticky="w",
            padx=20,
            pady=20
        )

        # ---------------------------------------------------------------------
        # CARDS
        # ---------------------------------------------------------------------

        self.criar_card(
            principal,
            1,
            0,
            "📄 Currículos",
            "0"
        )

        self.criar_card(
            principal,
            1,
            1,
            "⭐ Score ATS",
            "--"
        )

        self.criar_card(
            principal,
            2,
            0,
            "📑 Relatórios",
            "0"
        )

        self.criar_card(
            principal,
            2,
            1,
            "🤖 IA Gemini",
            "Online"
        )

        # ---------------------------------------------------------------------
        # ÁREA DE UPLOAD
        # ---------------------------------------------------------------------

        upload = ctk.CTkFrame(principal)

        upload.grid(
            row=3,
            column=0,
            columnspan=2,
            sticky="nsew",
            padx=20,
            pady=20
        )

        titulo_upload = ctk.CTkLabel(
            upload,
            text="Selecione um currículo para análise",
            font=("Segoe UI", 20, "bold")
        )

        titulo_upload.pack(
            pady=(20, 10)
        )

        descricao = ctk.CTkLabel(
            upload,
            text="Arquivos suportados: PDF e DOCX"
        )

        descricao.pack()

        self.botao_upload = ctk.CTkButton(
            upload,
            text="Selecionar Currículo",
            width=250,
            height=45,
            command=self.abrir_curriculo
        )

        self.botao_upload.pack(pady=20)

        self.nome_arquivo = ctk.CTkLabel(
            upload,
            text="Nenhum currículo selecionado.",
            font=("Segoe UI", 14)
        )

        self.nome_arquivo.pack(
            pady=(0, 15)
        )

        self.caixa_texto = ctk.CTkTextbox(
            upload,
            width=900,
            height=280
        )

        self.caixa_texto.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=(0, 20)
        )

        # ---------------------------------------------------------------------
        # STATUS
        # ---------------------------------------------------------------------

        self.status = ctk.CTkLabel(
            principal,
            text="🟢 Sistema pronto.",
            anchor="w",
            font=("Segoe UI", 13)
        )

        self.status.grid(
            row=4,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=20,
            pady=(0, 10)
        )

        # ---------------------------------------------------------------------
        # BARRA DE PROGRESSO
        # ---------------------------------------------------------------------

        self.progresso = ctk.CTkProgressBar(
            principal
        )

        self.progresso.grid(
            row=5,
            column=0,
            columnspan=2,
            sticky="ew",
            padx=20,
            pady=(0, 20)
        )

        self.progresso.set(0)
            # =========================================================================
    # CRIAR CARD
    # =========================================================================

    def criar_card(self, tela, linha, coluna, titulo, valor):

        card = ctk.CTkFrame(
            tela,
            height=130,
            corner_radius=12
        )

        card.grid(
            row=linha,
            column=coluna,
            padx=20,
            pady=10,
            sticky="nsew"
        )

        titulo_card = ctk.CTkLabel(
            card,
            text=titulo,
            font=("Segoe UI", 18)
        )

        titulo_card.pack(
            pady=(20, 5)
        )

        valor_card = ctk.CTkLabel(
            card,
            text=valor,
            font=("Segoe UI", 30, "bold")
        )

        valor_card.pack()

        # ---------------------------------------------------------
        # Guarda referências dos cards
        # ---------------------------------------------------------

        if titulo == "⭐ Score ATS":
            self.card_score = valor_card

        elif titulo == "📄 Currículos":
            self.card_curriculos = valor_card

        elif titulo == "📑 Relatórios":
            self.card_relatorios = valor_card

        elif titulo == "🤖 IA Gemini":
            self.card_gemini = valor_card

    # =========================================================================
    # ATUALIZA STATUS
    # =========================================================================

    def atualizar_status(self, mensagem):

        self.status.configure(
            text=mensagem
        )

        self.update_idletasks()

    # =========================================================================
    # ATUALIZA PROGRESSO
    # =========================================================================

    def atualizar_progresso(self, valor):

        """
        Valor entre 0 e 1
        """

        self.progresso.set(valor)

        self.update_idletasks()

    # =========================================================================
    # ATUALIZA SCORE ATS
    # =========================================================================

    def atualizar_score(self, texto):

        score = "--"

        padroes = [

            r"(\d{1,3})\s*/\s*100",

            r"(\d{1,3})\s*%",

            r"Score ATS[:\s]*(\d{1,3})",

            r"SCORE ATS.*?(\d{1,3})"

        ]

        for padrao in padroes:

            resultado = re.search(
                padrao,
                texto,
                re.IGNORECASE | re.DOTALL
            )

            if resultado:

                score = resultado.group(1)
                break

        if hasattr(self, "card_score"):

            self.card_score.configure(
                text=f"{score}%"
            )

    # =========================================================================
    # ATUALIZA QUANTIDADE DE CURRÍCULOS
    # =========================================================================

    def atualizar_curriculos(self):

        if not hasattr(self, "card_curriculos"):
            return

        try:

            valor = int(
                self.card_curriculos.cget("text")
            )

        except Exception:

            valor = 0

        valor += 1

        self.card_curriculos.configure(
            text=str(valor)
        )

    # =========================================================================
    # ATUALIZA STATUS DO GEMINI
    # =========================================================================

    def atualizar_gemini(self, online=True):

        if not hasattr(self, "card_gemini"):
            return

        if online:

            self.card_gemini.configure(
                text="Online"
            )

        else:

            self.card_gemini.configure(
                text="Erro"
            )
                # =========================================================================
    # CRIAR CARD
    # =========================================================================

    def criar_card(self, tela, linha, coluna, titulo, valor):

        card = ctk.CTkFrame(
            tela,
            height=130
        )

        card.grid(
            row=linha,
            column=coluna,
            padx=20,
            pady=10,
            sticky="nsew"
        )

        titulo_card = ctk.CTkLabel(
            card,
            text=titulo,
            font=("Segoe UI", 18)
        )

        titulo_card.pack(
            pady=(20, 5)
        )

        valor_card = ctk.CTkLabel(
            card,
            text=valor,
            font=("Segoe UI", 30, "bold")
        )

        valor_card.pack()

        # Guarda referências para atualizar depois

        if titulo == "⭐ Score ATS":
            self.card_score = valor_card

        elif titulo == "📄 Currículos":
            self.card_curriculos = valor_card

        elif titulo == "🤖 IA Gemini":
            self.card_gemini = valor_card

        elif titulo == "📑 Relatórios":
            self.card_relatorios = valor_card

    # =========================================================================
    # ATUALIZA SCORE ATS
    # =========================================================================

    def atualizar_score(self, texto):

        import re

        score = "--"

        padroes = [

            r"(\d{1,3})\s*/\s*100",

            r"(\d{1,3})\s*%",

            r"Score ATS[:\s]*(\d{1,3})"

        ]

        for padrao in padroes:

            resultado = re.search(
                padrao,
                texto,
                re.IGNORECASE
            )

            if resultado:

                score = resultado.group(1)
                break

        if hasattr(self, "card_score"):

            self.card_score.configure(
                text=f"{score}%"
            )
                # =========================================================================
    # ABRIR CURRÍCULO
    # =========================================================================

    def abrir_curriculo(self):

        arquivo = selecionar_curriculo()

        if not arquivo:
            return

        self.curriculo = arquivo

        self.nome_arquivo.configure(
            text=f"📄 {os.path.basename(arquivo)}"
        )

        self.caixa_texto.delete("1.0", "end")

        self.caixa_texto.insert(
            "1.0",
            "⏳ Lendo currículo...\n"
        )

        self.update_idletasks()

        try:

            # =====================================================
            # Lê o currículo
            # =====================================================

            texto = ler_documento(arquivo)

            # =====================================================
            # Atualiza interface
            # =====================================================

            self.caixa_texto.delete("1.0", "end")

            self.caixa_texto.insert(
                "1.0",
                "🤖 Analisando currículo com IA...\n\nAguarde alguns segundos..."
            )

            self.update_idletasks()

            # =====================================================
            # Envia para o Gemini
            # =====================================================

            resultado = self.gemini.analisar_curriculo(texto)

            # =====================================================
            # Atualiza Score ATS
            # =====================================================

            self.atualizar_score(resultado)

            # =====================================================
            # Atualiza contador de currículos
            # =====================================================

            if hasattr(self, "card_curriculos"):

                self.card_curriculos.configure(
                    text="1"
                )

            # =====================================================
            # Atualiza status do Gemini
            # =====================================================

            if hasattr(self, "card_gemini"):

                self.card_gemini.configure(
                    text="Online"
                )

            # =====================================================
            # Exibe análise
            # =====================================================

            self.caixa_texto.delete("1.0", "end")

            self.caixa_texto.insert(
                "1.0",
                resultado
            )

        except Exception as erro:

            if hasattr(self, "card_gemini"):

                self.card_gemini.configure(
                    text="Erro"
                )

            self.caixa_texto.delete("1.0", "end")

            self.caixa_texto.insert(
                "1.0",
                f"❌ Erro durante a análise:\n\n{erro}"
            )