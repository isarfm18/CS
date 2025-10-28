from flask import Blueprint, render_template, request
from database.tipo_ocorrencia_dao import TipoOcorrenciaDAO

bp_tipo_ocorrencia = Blueprint('tipo_ocorrencia', __name__, url_prefix='/adm/tipo_ocorrencia')


@bp_tipo_ocorrencia.route('/incluir')
def incluir():
    return render_template('adm/tipo_ocorrencia/incluir.html', msg="", css_msg="")


@bp_tipo_ocorrencia.route('/salvar_incluir', methods=['POST'])
def salvar_incluir():
    dao = TipoOcorrenciaDAO()
    tipo = dao.new_object()

    tipo.nme_tipo_ocorrencia = request.form['nme_tipo_ocorrencia']
    tipo.tpo_tipo_ocorrencia = request.form['tpo_tipo_ocorrencia']
    tipo.sts_tipo_ocorrencia = request.form['sts_tipo_ocorrencia']
    tipo.txt_modelo_ocorrencia = request.form['txt_modelo_ocorrencia']

    if dao.insert(tipo):
        msg = f"Tipo de Ocorrência nº {tipo.idt_tipo_ocorrencia} inserido com sucesso!"
        css_msg = "sucesso"
    else:
        msg = "Erro ao tentar incluir tipo de ocorrência!"
        css_msg = "erro"

    return render_template('adm/tipo_ocorrencia/incluir.html', msg=msg, css_msg=css_msg)
