from flask import Blueprint, render_template, request
from database.tipo_ocorrencia_dao import TipoOcorrenciaDAO

bp_tipo_ocorrencia = Blueprint('tipo_ocorrencia', __name__, url_prefix='/adm/tipo_ocorrencia')


# -----------------------------
# CREATE
# -----------------------------
@bp_tipo_ocorrencia.route('/incluir')  # /adm/tipo_ocorrencia/incluir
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


# -----------------------------
# READ
# -----------------------------
@bp_tipo_ocorrencia.route('/consultar')  # /adm/tipo_ocorrencia/consultar
def consultar():
    return render_template('adm/tipo_ocorrencia/consultar.html', tipos=[], filtro_usado='')


@bp_tipo_ocorrencia.route('/roda_consultar', methods=['POST'])  # /adm/tipo_ocorrencia/roda_consultar
def roda_consultar():
    nme_tipo = request.form.get('nme_tipo_ocorrencia', '').strip()
    tpo = request.form.get('tpo_tipo_ocorrencia', '').strip()

    filtros = []
    if nme_tipo:
        filtros.append(('nme_tipo_ocorrencia', 'ilike', f'%{nme_tipo}%'))
    if tpo:
        filtros.append(('tpo_tipo_ocorrencia', '=', tpo))

    filtro_usado = f'Tipo: {nme_tipo or "Não informado"} / Categoria: {tpo or "Todos"}'

    dao = TipoOcorrenciaDAO()
    tipos = dao.read_by_filters(filtros) if filtros else dao.read_all()

    return render_template('adm/tipo_ocorrencia/consultar.html', tipos=tipos, filtro_usado=filtro_usado)
