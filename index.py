
import re
import sqlite3
from pathlib import Path

# configurações
BANCO_DADOS = Path(__file__).resolve().with_name("alunos.db")
DDDS_VALIDOS = {
    11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 24, 27, 28,
    31, 32, 33, 34, 35, 37, 38, 41, 42, 43, 44, 45, 46, 47, 48, 49,
    51, 53, 54, 55, 61, 62, 63, 64, 65, 66, 67, 68, 69, 71, 73, 74,
    75, 77, 79, 81, 82, 83, 84, 85, 86, 87, 88, 89, 91, 93, 94, 95,
    96, 97, 98, 99,
}
conexao = sqlite3.connect(BANCO_DADOS)
cursor = conexao.cursor()


# inputs (temporários)
# nome = input("Digite o nome do arquivo: ")
# idade = int(input("Digite a idade: "))
# peso = float(input("Digite o peso: "))
# altura = float(input("Digite a altura: ")) / 100


# defs
def calcular_imc(peso, altura):
    if peso <= 0:
        raise ValueError("O peso deve ser maior que zero.")
    if altura <= 0:
        raise ValueError("A altura deve ser maior que zero.")

    imc = peso / (altura ** 2)

    if imc < 18.5:
        return "Abaixo do peso"
    elif imc < 25:
        return "Peso normal"
    elif imc < 30:
        return "Sobrepeso"
    else:
        return "Obesidade"


def validar_telefone(telefone):
    if telefone is None or not telefone.strip():
        return None

    telefone = telefone.strip()
    if not re.fullmatch(r"\+?[\d\s().-]+", telefone):
        raise ValueError("O telefone deve conter somente números e formatação válida.")

    digitos = re.sub(r"\D", "", telefone)
    if digitos.startswith("55") and len(digitos) in (12, 13):
        digitos = digitos[2:]

    if len(digitos) not in (10, 11):
        raise ValueError("Informe um telefone brasileiro com DDD.")

    ddd = int(digitos[:2])
    numero = digitos[2:]
    if ddd not in DDDS_VALIDOS:
        raise ValueError("Informe um DDD brasileiro válido.")
    if len(numero) == 8 and numero[0] not in "2345":
        raise ValueError("O número de telefone fixo deve começar com 2, 3, 4 ou 5.")
    if len(numero) == 9 and numero[0] != "9":
        raise ValueError("O número de celular deve começar com 9.")

    return telefone


# sqlite3
def criar_tabela():
    cursor.execute('''CREATE TABLE IF NOT EXISTS alunos (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        nome TEXT,
                        telefone TEXT,
                        idade INTEGER,
                        peso REAL,
                        altura REAL,
                        imc TEXT
                    )''')
    colunas = {coluna[1] for coluna in cursor.execute("PRAGMA table_info(alunos)")}
    if "telefone" not in colunas:
        cursor.execute("ALTER TABLE alunos ADD COLUMN telefone TEXT")
    conexao.commit()


def cadastrar_aluno(nome, idade, peso, altura, telefone=None):
    nome = nome.strip()
    telefone = validar_telefone(telefone)
    if not nome:
        raise ValueError("Informe o nome do aluno.")
    if idade <= 0:
        raise ValueError("Informe uma idade valida.")
    if peso <= 0:
        raise ValueError("Informe um peso valido.")
    if altura <= 0:
        raise ValueError("Informe uma altura valida.")

    imc = calcular_imc(peso, altura)

    cursor.execute('''INSERT INTO alunos
        (nome, telefone, idade, peso, altura, imc)
        VALUES (?, ?, ?, ?, ?, ?)''',
        (nome, telefone, idade, peso, altura, imc))

    conexao.commit()


def listar_alunos():
    cursor.execute(
        "SELECT id, nome, telefone, idade, peso, altura, imc FROM alunos"
    )
    return cursor.fetchall()


def sugerir_nomes_alunos(inicio_nome):
    inicio_nome = inicio_nome.strip()
    if not inicio_nome:
        return []

    inicio_nome = inicio_nome.replace("!", "!!").replace("%", "!%").replace("_", "!_")
    cursor.execute(
        """SELECT DISTINCT nome FROM alunos
           WHERE nome LIKE ? ESCAPE '!'
           ORDER BY nome COLLATE NOCASE
           LIMIT 8""",
        (f"{inicio_nome}%",)
    )
    return [linha[0] for linha in cursor.fetchall()]


def consultar_aluno(nome, exato=False):
    if exato:
        cursor.execute(
            """SELECT id, nome, telefone, idade, peso, altura, imc
               FROM alunos WHERE nome = ?""",
            (nome,)
        )
    else:
        cursor.execute(
            """SELECT id, nome, telefone, idade, peso, altura, imc
               FROM alunos WHERE nome LIKE ?""",
            (f"%{nome}%",)
        )
    return cursor.fetchall()


# chama as funções
criar_tabela()


# testes
# print("O IMC é: ", calcular_imc(peso, altura))
