from flask import Flask, jsonify, request
import sqlite3

app = Flask(__name__)

def conectar():
    conexao = sqlite3.connect("biblioteca.db")
    conexao.row_factory = sqlite3.Row
    return conexao

def criar_tabelas():
    conexao = conectar()
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS autores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL
        )
    """)
    conexao.execute("""
        CREATE TABLE IF NOT EXISTS livros (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            autor_id INTEGER,
            FOREIGN KEY (autor_id) REFERENCES autores(id)
        )
    """)
    conexao.commit()
    conexao.close()

@app.route("/autores", methods=["GET"])
def listar_autores():
    conexao = conectar()
    cursor = conexao.execute("SELECT * FROM autores")
    autores = [dict(linha) for linha in cursor.fetchall()]
    conexao.close()
    return jsonify(autores)

@app.route("/autores", methods=["POST"])
def criar_autor():
    novo = request.get_json()
    if "nome" not in novo or not novo["nome"]:
        return jsonify({"erro": "Nome obrigatorio"}), 400
    
    conexao = conectar()
    cursor = conexao.execute("INSERT INTO autores (nome) VALUES (?)", (novo["nome"],))
    conexao.commit()
    novo_id = cursor.lastrowid
    conexao.close()
    return jsonify({"id": novo_id, **novo}), 201

@app.route("/autores/<int:id>", methods=["PUT"])
def atualizar_autor(id):
    dados = request.get_json()
    conexao = conectar()
    cursor = conexao.execute("UPDATE autores SET nome = ? WHERE id = ?", (dados["nome"], id))
    conexao.commit()
    afetadas = cursor.rowcount
    conexao.close()
    if afetadas == 0:
        return jsonify({"erro": "Nao encontrado"}), 404
    return jsonify({"id": id, **dados})

@app.route("/autores/<int:id>", methods=["DELETE"])
def apagar_autor(id):
    conexao = conectar()
    cursor = conexao.execute("DELETE FROM autores WHERE id = ?", (id,))
    conexao.commit()
    afetadas = cursor.rowcount
    conexao.close()
    if afetadas == 0:
        return jsonify({"erro": "Nao encontrado"}), 404
    return jsonify({"mensagem": "Removido com sucesso"})

@app.route("/livros", methods=["POST"])
def criar_livro():
    novo = request.get_json()
    conexao = conectar()
    cursor = conexao.execute("INSERT INTO livros (titulo, autor_id) VALUES (?, ?)", 
                             (novo["titulo"], novo["autor_id"]))
    conexao.commit()
    novo_id = cursor.lastrowid
    conexao.close()
    return jsonify({"id": novo_id, **novo}), 201

@app.route("/livros-completo", methods=["GET"])
def listar_livros_completo():
    conexao = conectar()
    cursor = conexao.execute("""
        SELECT livros.id, livros.titulo, autores.nome AS autor
        FROM livros
        JOIN autores ON livros.autor_id = autores.id
    """)
    resultado = [dict(linha) for linha in cursor.fetchall()]
    conexao.close()
    return jsonify(resultado)

@app.route("/autores/<int:autor_id>/livros", methods=["GET"])
def livros_por_autor(autor_id):
    conexao = conectar()
    cursor = conexao.execute("SELECT * FROM livros WHERE autor_id = ?", (autor_id,))
    resultado = [dict(linha) for linha in cursor.fetchall()]
    conexao.close()
    return jsonify(resultado)

@app.route("/livros/busca", methods=["GET"])
def buscar_livros():
    titulo = request.args.get("titulo")
    conexao = conectar()
    cursor = conexao.execute("SELECT * FROM livros WHERE titulo LIKE ?", (f"%{titulo}%",))
    resultado = [dict(linha) for linha in cursor.fetchall()]
    conexao.close()
    return jsonify(resultado)

if __name__ == "__main__":
    criar_tabelas()
    app.run(debug=True)