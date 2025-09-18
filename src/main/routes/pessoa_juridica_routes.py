from flask import Blueprint, jsonify, request
from src.views.http_types.http_request import HttpRequest

from src.main.composer.criar_pessoa_juridica_composer import criar_pessoa_juridica_composer
from src.main.composer.listar_pessoas_juridicas_composer import listar_pessoas_juridicas_composer
from src.main.composer.realizar_extrato_pessoa_juridica_composer import realizar_extrato_pessoa_juridica_composer
from src.main.composer.sacar_dinheiro_pessoa_juridica_composer import sacar_dinheiro_pessoa_juridica_composer

from src.erros.error_handler import handle_errors

pessoa_juridica_bp = Blueprint("pessoa_juridica_routes", __name__)

@pessoa_juridica_bp.route('/pessoa_juridica', methods=['POST'])
def criar_pessoa_juridica():
    try:
        http_request = HttpRequest(body=request.json)
        view = criar_pessoa_juridica_composer()
        http_response = view.handle(http_request)

        return jsonify(http_response.body), http_response.status_code
    except Exception as exc:
        http_response = handle_errors(exc)
        return jsonify(http_response.body), http_response.status_code    

@pessoa_juridica_bp.route('/pessoas_juridicas', methods=['GET'])
def listar_pessoas_juridicas():
    try:
        htt_request = HttpRequest()
        view = listar_pessoas_juridicas_composer()
        http_response = view.handle(htt_request)

        return jsonify(http_response.body), http_response.status_code
    except Exception as exc:
        http_response = handle_errors(exc)
        return jsonify(http_response.body), http_response.status_code
    
@pessoa_juridica_bp.route('/pessoa_juridica/<nome_fantasia>', methods=['GET'])
def realizar_extrato_pessoa_juridica(nome_fantasia):
    try:
        http_request = HttpRequest(param={"nome_fantasia":nome_fantasia})
        view = realizar_extrato_pessoa_juridica_composer()
        http_response = view.handle(http_request)

        return jsonify(http_response.body), http_response.status_code
    except Exception as exc:
        http_response = handle_errors(exc)
        return jsonify(http_response.body), http_response.status_code

@pessoa_juridica_bp.route('/pessoa_juridica/sacar', methods=['POST'])
def sacar_dinheiro_pessoa_juridica():
    try:
        http_request = HttpRequest(body=request.json)
        view = sacar_dinheiro_pessoa_juridica_composer()
        http_response = view.handle(http_request)

        return jsonify(http_response.body), http_response.status_code
    except Exception as exc:
        http_response = handle_errors(exc)
        return jsonify(http_response.body), http_response.status_code    
    