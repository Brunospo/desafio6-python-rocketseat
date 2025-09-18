from flask import Blueprint, jsonify, request
from src.views.http_types.http_request import HttpRequest

from src.main.composer.criar_pessoa_fisica_composer import criar_pessoa_fisica_composer
from src.main.composer.listar_pessoas_fisicas_composer import listar_pessoas_fisicas_composer
from src.main.composer.realizar_extrato_pessoa_fisica_composer import realizar_extrato_pessoa_fisica_composer
from src.main.composer.sacar_dinheiro_pessoa_fisica_composer import sacar_dinheiro_pessoa_fisica_composer

from src.erros.error_handler import handle_errors

pessoa_fisica_bp = Blueprint("pessoa_fisica_routes", __name__)

@pessoa_fisica_bp.route('/pessoa_fisica', methods=['POST'])
def criar_pessoa_fisica():
    try:
        http_request = HttpRequest(body=request.json)
        view = criar_pessoa_fisica_composer()
        http_response = view.handle(http_request)

        return jsonify(http_response.body), http_response.status_code
    except Exception as exc:
        http_response = handle_errors(exc)
        return jsonify(http_response.body), http_response.status_code    

@pessoa_fisica_bp.route('/pessoas_fisicas', methods=['GET'])
def listar_pessoas_fisicas():
    try:
        htt_request = HttpRequest()
        view = listar_pessoas_fisicas_composer()
        http_response = view.handle(htt_request)

        return jsonify(http_response.body), http_response.status_code
    except Exception as exc:
        http_response = handle_errors(exc)
        return jsonify(http_response.body), http_response.status_code
    
@pessoa_fisica_bp.route('/pessoa_fisica/<nome_completo>', methods=['GET'])
def realizar_extrato_pessoa_fisica(nome_completo):
    try:
        http_request = HttpRequest(param={"nome_completo":nome_completo})
        view = realizar_extrato_pessoa_fisica_composer()
        http_response = view.handle(http_request)

        return jsonify(http_response.body), http_response.status_code
    except Exception as exc:
        http_response = handle_errors(exc)
        return jsonify(http_response.body), http_response.status_code

@pessoa_fisica_bp.route('/pessoa_fisica/sacar', methods=['POST'])
def sacar_dinheiro_pessoa_fisica():
    try:
        http_request = HttpRequest(body=request.json)
        view = sacar_dinheiro_pessoa_fisica_composer()
        http_response = view.handle(http_request)

        return jsonify(http_response.body), http_response.status_code
    except Exception as exc:
        http_response = handle_errors(exc)
        return jsonify(http_response.body), http_response.status_code    
    