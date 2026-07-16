"""
===============================================================================
ARQUIVO: document_reader.py
AUTOR: Alexandre Tourinho

DESCRIÇÃO
----------------------------------------------------------------------------
Responsável pela leitura dos documentos enviados pelo usuário.

Formatos suportados:
    • PDF
    • DOCX

No futuro poderão ser adicionados:
    • TXT
    • ODT
    • RTF

===============================================================================
"""

# =============================================================================
# IMPORTAÇÕES
# =============================================================================

import os

from PyPDF2 import PdfReader
from docx import Document


# =============================================================================
# LEITOR DE PDF
# =============================================================================

def ler_pdf(caminho):
    """
    Lê um arquivo PDF e retorna todo o texto.
    """

    texto = ""

    pdf = PdfReader(caminho)

    for pagina in pdf.pages:

        conteudo = pagina.extract_text()

        if conteudo:
            texto += conteudo + "\n"

    return texto


# =============================================================================
# LEITOR DE WORD
# =============================================================================

def ler_docx(caminho):
    """
    Lê um arquivo DOCX e retorna todo o texto.
    """

    documento = Document(caminho)

    texto = ""

    for paragrafo in documento.paragraphs:

        if paragrafo.text.strip():

            texto += paragrafo.text + "\n"

    return texto


# =============================================================================
# LEITOR PRINCIPAL
# =============================================================================

def ler_documento(caminho):
    """
    Identifica automaticamente o tipo do arquivo
    e chama o leitor correspondente.
    """

    if not os.path.exists(caminho):
        raise FileNotFoundError(
            "Arquivo não encontrado."
        )

    extensao = os.path.splitext(caminho)[1].lower()

    if extensao == ".pdf":
        return ler_pdf(caminho)

    elif extensao == ".docx":
        return ler_docx(caminho)

    else:
        raise Exception(
            "Formato não suportado. Utilize PDF ou DOCX."
        )