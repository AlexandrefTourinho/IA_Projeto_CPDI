"""
===============================================================================
ARQUIVO: database_manager.py
AUTOR: Alexandre Tourinho

DESCRIÇÃO
----------------------------------------------------------------------------
Responsável por toda comunicação com o banco SQLite.

Funções:

    • Criar banco
    • Criar tabela
    • Inserir análise
    • Listar análises
    • Excluir análise
    • Buscar estatísticas

===============================================================================
"""

# =============================================================================
# IMPORTAÇÕES
# =============================================================================

import sqlite3
from pathlib import Path


# =============================================================================
# CAMINHO DO BANCO
# =============================================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATABASE_DIR = BASE_DIR / "database"

DATABASE_DIR.mkdir(exist_ok=True)

DATABASE = DATABASE_DIR / "historico.db"


# =============================================================================
# CLASSE DATABASE
# =============================================================================

class DatabaseManager:

    def __init__(self):

        self.conexao = sqlite3.connect(DATABASE)

        self.cursor = self.conexao.cursor()

        self.criar_tabelas()


    # =========================================================================
    # CRIAR TABELAS
    # =========================================================================

    def criar_tabelas(self):

        self.cursor.execute("""

            CREATE TABLE IF NOT EXISTS historico(

                id INTEGER PRIMARY KEY AUTOINCREMENT,

                data TEXT,

                nome_arquivo TEXT,

                tipo TEXT,

                score INTEGER,

                tempo REAL

            )

        """)

        self.conexao.commit()


    # =========================================================================
    # INSERIR ANÁLISE
    # =========================================================================

    def inserir_analise(

        self,

        data,

        nome,

        tipo,

        score,

        tempo

    ):

        self.cursor.execute("""

            INSERT INTO historico(

                data,

                nome_arquivo,

                tipo,

                score,

                tempo

            )

            VALUES(?,?,?,?,?)

        """,(

            data,

            nome,

            tipo,

            score,

            tempo

        ))

        self.conexao.commit()


    # =========================================================================
    # LISTAR ANÁLISES
    # =========================================================================

    def listar_analises(self):

        self.cursor.execute("""

            SELECT *

            FROM historico

            ORDER BY id DESC

        """)

        return self.cursor.fetchall()


    # =========================================================================
    # TOTAL DE CURRÍCULOS
    # =========================================================================

    def total_curriculos(self):

        self.cursor.execute("""

            SELECT COUNT(*)

            FROM historico

        """)

        return self.cursor.fetchone()[0]


    # =========================================================================
    # EXCLUIR ANÁLISE
    # =========================================================================

    def excluir(self,id):

        self.cursor.execute("""

            DELETE

            FROM historico

            WHERE id = ?

        """,(id,))

        self.conexao.commit()


    # =========================================================================
    # FECHAR CONEXÃO
    # =========================================================================

    def fechar(self):

        self.conexao.close()