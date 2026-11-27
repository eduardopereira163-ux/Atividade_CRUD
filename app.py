from flask import Flask, request, jsonify
from flask_cors import CORS
from conexao import conectar

app = Flask(__name__)
CORS(app) # Libera o acesso do frontend HTML/JS

# [R] READ - Listar todos os itens cadastrados
@app.route('/itens', methods=['GET'])
def listar_itens():
    conn = None
    cursor = None

    try:
        conn = conectar()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM itens ORDER BY id DESC")
        lista = cursor.fetchall()

        return jsonify(lista), 200

    except Exception as erro:
        return jsonify({"erro": str(erro)}), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# [C] CREATE - Cadastrar um novo item perdido
@app.route("/itens", methods=["POST"])
def criar_item():
    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Envie os dados do item em formato JSON."}), 400

    if not dados.get("titulo") or not dados.get("local_encontrado") or not dados.get("data_encontro"):
        return jsonify({"erro": "Título, local e data são obrigatórios!"}), 400

    conn = None
    cursor = None

    try:
        conn = conectar()
        cursor = conn.cursor()

        sql = """
            INSERT INTO itens (titulo, descricao, local_encontrado, data_encontro)
            VALUES (%s, %s, %s, %s)
        """
        valores = (
            dados["titulo"],
            dados.get("descricao", ""),
            dados["local_encontrado"],
            dados["data_encontro"]
        )

        cursor.execute(sql, valores)
        conn.commit()

        novo_id = cursor.lastrowid

        return jsonify({"mensagem": "Item cadastrado!", "id": novo_id}), 201

    except Exception as erro:
        if conn:
            conn.rollback()
        return jsonify({"erro": str(erro)}), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# [U] UPDATE - Registrar a devolução de um item pelo id
@app.route("/itens/<int:id>/devolver", methods=["PUT"])
def devolver_item(id):
    dados = request.get_json(silent=True)

    if not isinstance(dados, dict):
        return jsonify({"erro": "Envie os dados em formato JSON."}), 400

    retirado_por = dados.get("retirado_por")

    if not retirado_por:
        return jsonify({"erro": "Informe o nome de quem retirou o item."}), 400

    conn = None
    cursor = None

    try:
        conn = conectar()
        cursor = conn.cursor()

        sql = """
            UPDATE itens
            SET status = 'Devolvido', retirado_por = %s
            WHERE id = %s
        """
        cursor.execute(sql, (retirado_por, id))
        conn.commit()

        linhas_afetadas = cursor.rowcount

        if linhas_afetadas == 0:
            return jsonify({"erro": "Item não encontrado ou sem alterações."}), 404

        return jsonify({"mensagem": "Devolução registrada com sucesso!"}), 200

    except Exception as erro:
        if conn:
            conn.rollback()
        return jsonify({"erro": str(erro)}), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# [D] DELETE - Excluir um registro pelo ID
@app.route("/itens/<int:id>", methods=["DELETE"])
def deletar_item(id):
    conn = None
    cursor = None

    try:
        conn = conectar()
        cursor = conn.cursor()

        sql = "DELETE FROM itens WHERE id = %s"
        cursor.execute(sql, (id,))
        conn.commit()

        linhas_afetadas = cursor.rowcount

        if linhas_afetadas == 0:
            return jsonify({"erro": "Item não encontrado."}), 404

        return jsonify({"mensagem": "Item removido do sistema."}), 200

    except Exception as erro:
        if conn:
            conn.rollback()
        return jsonify({"erro": str(erro)}), 500

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


if __name__ == "__main__":
    app.run(debug=True, port=5000)
