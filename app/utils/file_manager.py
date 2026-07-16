"""
==========================================================
FILE MANAGER
==========================================================
Responsável por abrir arquivos do computador.

No futuro também fará:

✔ Ler PDF
✔ Ler Word
✔ Salvar relatórios
✔ Exportar documentos
==========================================================
"""

from tkinter import filedialog


def selecionar_curriculo():

    arquivo = filedialog.askopenfilename(

        title="Selecione um currículo",

        filetypes=[

            ("Arquivos PDF", "*.pdf"),

            ("Documentos Word", "*.docx")

        ]

    )

    return arquivo