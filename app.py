from flask import Flask, request, jsonify
import json
import os

print("API INICIANDO...")

app = Flask(__name__)

ARQUIVO = 'produtos.json'

def ler_dados():
    if not os.path.exists(ARQUIVO):
        return []
    try:
        with open(ARQUIVO, 'r') as f:
            return json.load(f)
    except:
        return []

def salvar_dados(dados):
    with open(ARQUIVO, 'w') as f:
        json.dump(dados, f, indent=4)

@app.route('/produtos', methods=['GET'])
def listar():
    return jsonify(ler_dados())

@app.route('/produtos', methods=['POST'])
def criar():
    dados = ler_dados()
    novo = request.json

    novo['id'] = len(dados) + 1
    dados.append(novo)

    salvar_dados(dados)
    return jsonify(novo), 201

@app.route('/produtos/<int:id>', methods=['PUT'])
def atualizar(id):
    dados = ler_dados()

    for p in dados:
        if p['id'] == id:
            p['nome'] = request.json.get('nome', p['nome'])
            p['preco'] = request.json.get('preco', p['preco'])
            salvar_dados(dados)
            return jsonify(p)

    return jsonify({'erro': 'não encontrado'}), 404

@app.route('/produtos/<int:id>', methods=['DELETE'])
def deletar(id):
    dados = ler_dados()
    novos = [p for p in dados if p['id'] != id]

    if len(dados) == len(novos):
        return jsonify({'erro': 'não encontrado'}), 404

    salvar_dados(novos)
    return jsonify({'mensagem': 'deletado'})

if __name__ == '__main__':
    app.run(debug=True)