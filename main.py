# pip install flask
from flask import Flask, request, make_response, jsonify

# importação da base de dados
from bd import Carros

# Esse modulo do flask vai subir a nossa AI localmente
# Vamos instanciar o modelo flask na nossa variavel app
app = Flask('carros')

# METODO 1 - VISUALIZAÇÃO DE DADOS (GET)
# 1 - O que esse metodo vai fazer?
# 2 - Onded ele vai fazer?


@app.route('/carrinho', methods=['GET'])
def get_carros():
    return Carros

# METODO 1.1- VISUALIZAÇÃO DE DADOS POR ID (GET)
@app.route('/carrinho/<int:id_pam>', methods=['GET'])
def get_carros_id(id_pam):
    for car in Carros:
        if car.get('id') == id_pam:
            return car

# METODO 2 - CRIAR NOVOS REGISTROS (POST)
# VERIFICAR OS DADOS QUE ESTAO PASSADOS NA REQUISIÇÃO E ARMAZENAR NA NOSSA
@app.route('/carrinho', methods=['POST'])
def criar_carro():
    car = request.json
    Carros.append(car)
    return make_response(
        jsonify(
            recadinho = 'Carro cadastrado com sucesso!',
            carrinho = car
        )
    )

# METODO 3 - DELETAR REGISTROS (DELETE)
@app.route('/carrinho/<int:id>', methods=['DELETE'])
def excluir_carro(id):
    for indice, car in enumerate(Carros):
        if car.get('id') == id:
            del Carros[indice]
            return jsonify(
                {'mensagem': 'Carro excluido com sucesso!'}
            )


# METODO 4 - EDITAR REGISTROS (PUT)
@app.route('/carrinho/<int:id>', methods=['PUT'])
def editar_carro(id):
    carro_alterado = request.get_json()
    for indice, carro in enumerate(Carros):
        if carro.get('id') == id:
            Carros[indice].update(carro_alterado)
            return jsonify(Carros[indice])



app.run(port=5000, host='localhost', debug=True)