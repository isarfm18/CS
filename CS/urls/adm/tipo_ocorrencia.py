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


@bp_tipo_ocorrencia.route('/alterar')
def alterar():
    return render_template('adm/tipo_ocorrencia/alterar.html', tipo=None, msg="", css_msg="")


@bp_tipo_ocorrencia.route('/buscar_para_alterar', methods=['POST'])
def buscar_para_alterar():
    nome = request.form.get('nme_tipo_ocorrencia', '').strip()
    dao = TipoOcorrenciaDAO()
    tipo_encontrado = None

    if nome:
        resultados = dao.read_by_filters([('nme_tipo_ocorrencia', 'ilike', f'%{nome}%')])
        if len(resultados) == 1:
            tipo_encontrado = resultados[0]
            msg = f"Tipo '{nome}' encontrado. Edite os campos abaixo."
            css_msg = "sucesso"
        elif len(resultados) > 1:
            msg = f"Foram encontrados {len(resultados)} tipos com esse nome. Seja mais específico."
            css_msg = "erro"
        else:
            msg = f"Nenhum tipo encontrado com o nome '{nome}'."
            css_msg = "erro"
    else:
        msg = "Informe o nome do tipo para buscar."
        css_msg = "erro"

    return render_template('adm/tipo_ocorrencia/alterar.html', msg=msg, css_msg=css_msg, tipo=tipo_encontrado)


@bp_tipo_ocorrencia.route('/salvar_alterar', methods=['POST'])
def salvar_alterar():
    dao = TipoOcorrenciaDAO()
    idt = int(request.form['idt_tipo_ocorrencia'])
    t = dao.read_by_idt(idt)

    t.nme_tipo_ocorrencia = request.form['nme_tipo_ocorrencia']
    t.tpo_tipo_ocorrencia = request.form['tpo_tipo_ocorrencia']
    t.txt_modelo_ocorrencia = request.form['txt_modelo_ocorrencia']
    t.sts_tipo_ocorrencia = request.form['sts_tipo_ocorrencia']

    if dao.update(t):
        msg = "Tipo de ocorrência alterado com sucesso!"
        css_msg = "sucesso"
    else:
        msg = "Erro ao tentar alterar tipo de ocorrência!"
        css_msg = "erro"

    return render_template('adm/tipo_ocorrencia/alterar.html', msg=msg, css_msg=css_msg, tipo=t)


# -----------------------------------------
# 🗑️ DELETE - Excluir Tipo de Ocorrência
# -----------------------------------------
@bp_tipo_ocorrencia.route('/excluir')
def excluir():
    return render_template('adm/tipo_ocorrencia/excluir.html', tipos=[], msg="", css_msg="")


@bp_tipo_ocorrencia.route('/buscar_para_excluir', methods=['POST'])
def buscar_para_excluir():
    nome = request.form.get('dsc_tipo_ocorrencia', '').strip()
    dao = TipoOcorrenciaDAO()
    tipos = dao.read_by_filters([('dsc_tipo_ocorrencia', 'ilike', f'%{nome}%')]) if nome else []

    msg = f"{len(tipos)} resultado(s) encontrado(s)." if tipos else "Nenhum tipo encontrado."
    css_msg = "sucesso" if tipos else "erro"

    return render_template('adm/tipo_ocorrencia/excluir.html', tipos=tipos, msg=msg, css_msg=css_msg)


@bp_tipo_ocorrencia.route('/confirmar_excluir/<int:idt>')
def confirmar_excluir(idt):
    dao = TipoOcorrenciaDAO()
    tipo = dao.read_by_idt(idt)

    if not tipo:
        return render_template('adm/tipo_ocorrencia/excluir.html', tipos=[], msg="Não encontrado!", css_msg="erro")

    if tipo.sts_tipo_ocorrencia == "A":
        return render_template('adm/tipo_ocorrencia/excluir.html', tipos=[tipo],
                               msg="Defina como INATIVO antes de excluir!", css_msg="erro")

    if dao.delete(idt):
        msg = f"'{tipo.dsc_tipo_ocorrencia}' excluído com sucesso!"
        css_msg = "sucesso"
    else:
        msg = "Erro ao tentar excluir!"
        css_msg = "erro"

    return render_template('adm/tipo_ocorrencia/excluir.html', tipos=[], msg=msg, css_msg=css_msg)
