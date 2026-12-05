import sqlite3
from datetime import datetime

DB_NAME = "imc_pacientes.db"


def conectar():
    return sqlite3.connect(DB_NAME)


def inicializar_banco():
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS avaliacoes_imc (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome_paciente TEXT NOT NULL,
                peso REAL NOT NULL,
                altura REAL NOT NULL,
                imc REAL NOT NULL,
                classificacao TEXT NOT NULL,
                data_registro TEXT NOT NULL
            )
        """)
        conn.commit()


def salvar_avaliacao(nome_paciente, peso, altura, imc, classificacao):
    data_atual = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO avaliacoes_imc (nome_paciente, peso, altura, imc, classificacao, data_registro)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (nome_paciente, peso, altura, imc, classificacao, data_atual))
        conn.commit()
        return cursor.lastrowid


def listar_avaliacoes():
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, nome_paciente, peso, altura, imc, classificacao, data_registro
            FROM avaliacoes_imc
            ORDER BY id DESC
        """)
        return cursor.fetchall()


def buscar_por_paciente(nome):
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT id, nome_paciente, peso, altura, imc, classificacao, data_registro
            FROM avaliacoes_imc
            WHERE nome_paciente LIKE ?
            ORDER BY id DESC
        """, (f"%{nome}%",))
        return cursor.fetchall()


def excluir_avaliacao(registro_id):
    with conectar() as conn:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM avaliacoes_imc WHERE id = ?", (registro_id,))
        conn.commit()
        return cursor.rowcount > 0
