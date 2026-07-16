"""
===============================================================================
ARQUIVO: pdf_service.py

Responsável por exportar a análise para PDF.
===============================================================================
"""

from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate
from reportlab.platypus import Paragraph
from reportlab.lib.enums import TA_CENTER

import os


class PDFService:

    def exportar(self, texto, arquivo_saida):

        estilos = getSampleStyleSheet()

        titulo = estilos["Heading1"]
        titulo.alignment = TA_CENTER

        corpo = estilos["BodyText"]

        documento = SimpleDocTemplate(arquivo_saida)

        elementos = []

        elementos.append(
            Paragraph(
                "IA Projeto CPDI - Relatório ATS",
                titulo
            )
        )

        elementos.append(Paragraph("<br/><br/>", corpo))

        for linha in texto.split("\n"):

            if linha.strip() == "":
                elementos.append(Paragraph("<br/>", corpo))
            else:
                elementos.append(
                    Paragraph(
                        linha.replace(" ", "&nbsp;"),
                        corpo
                    )
                )

        documento.build(elementos)