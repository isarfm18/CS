from flask import Blueprint, render_template, request
from database.setor_dao import SetorDAO

bp_setor = Blueprint('setor', __name__, url_prefix='/adm/setor')


# -----------------------------------------
# 🟢 CREATE - Incluir Setor
# -----------------------------------------
@bp_setor.route('/incluir')  # /adm/setor/incluir
def incluir():
    return render_template('adm/setor/incluir.html', msg="", css_msg="")


@bp_setor.route('/salvar_incluir', methods=['POST'])  # /adm/setor/salvar_incluir
def salvar_incluir():
    dao = SetorDAO()
    setor = dao.new_object()
    setor.sgl_setor = request.form['sgl_setor']
    setor.nme_setor = request.form['nme_setor']
    setor.eml_setor = request.form['eml_setor']
    setor.sts_setor = request.form['sts_setor']

    if dao.insert(setor):
        msg = f"Setor número {setor.idt_setor} inserido com sucesso!"
        css_msg = "sucesso"
    else:
        msg = "Erro ao tentar incluir setor!"
        css_msg = "erro"

    return render_template('adm/setor/incluir.html', msg=msg, css_msg=css_msg)


# -----------------------------------------
# 🔍 READ - Consultar Setor
# -----------------------------------------
@bp_setor.route('/consultar')  # /adm/setor/consultar
def consultar():
    return render_template('adm/setor/consultar.html', setores=[], filtro_usado='')


@bp_setor.route('/roda_consultar', methods=['POST'])  # /adm/setor/roda_consultar
def roda_consultar():
    nme_setor = request.form.get('nme_setor', '').strip()
    dao = SetorDAO()

    if nme_setor:
        setores = dao.read_by_like('nme_setor', nme_setor)
        filtro_usado = f'Nome do Setor: {nme_setor}'
    else:
        setores = dao.read_all()
        filtro_usado = 'Todos os setores cadastrados'

    msg = "Nenhum setor encontrado." if not setores else ""
    css_msg = "erro" if not setores else ""

    return render_template(
        'adm/setor/consultar.html',
        setores=setores,
        filtro_usado=filtro_usado,
        msg=msg,
        css_msg=css_msg
    )


@bp_setor.route('/alterar')
def alterar():
    return render_template('adm/setor/alterar.html', setor=None, msg="", css_msg="")


@bp_setor.route('/buscar_para_alterar', methods=['POST'])
def buscar_para_alterar():
    nome = request.form.get('nme_setor', '').strip()
    dao = SetorDAO()
    setor_encontrado = None

    if nome:
        resultados = dao.read_by_filters([('nme_setor', 'ilike', f'%{nome}%')])
        if len(resultados) == 1:
            setor_encontrado = resultados[0]
            msg = f"Setor '{nome}' encontrado. Edite os campos abaixo."
            css_msg = "sucesso"
        elif len(resultados) > 1:
            msg = f"Foram encontrados {len(resultados)} setores com esse nome. Seja mais específico."
            css_msg = "erro"
        else:
            msg = f"Nenhum setor encontrado com o nome '{nome}'."
            css_msg = "erro"
    else:
        msg = "Informe o nome do setor para buscar."
        css_msg = "erro"

    return render_template('adm/setor/alterar.html', msg=msg, css_msg=css_msg, setor=setor_encontrado)


@bp_setor.route('/salvar_alterar', methods=['POST'])
def salvar_alterar():
    dao = SetorDAO()
    idt = int(request.form['idt_setor'])
    setor = dao.read_by_idt(idt)

    setor.sgl_setor = request.form['sgl_setor']
    setor.nme_setor = request.form['nme_setor']
    setor.eml_setor = request.form['eml_setor']
    setor.sts_setor = request.form['sts_setor']

    if dao.update(setor):
        msg = "Setor alterado com sucesso!"
        css_msg = "sucesso"
    else:
        msg = "Erro ao tentar alterar setor!"
        css_msg = "erro"

    return render_template('adm/setor/alterar.html', msg=msg, css_msg=css_msg, setor=setor)


# ================================
# 📌 EXCLUIR — tela inicial
# ================================
@bp_setor.route('/excluir')
def excluir():
    return render_template('adm/setor/excluir.html', setores=[], msg="", css_msg="")


@bp_setor.route('/buscar_para_excluir', methods=['POST'])
def buscar_para_excluir():
    nome = request.form.get('nme_setor', '').strip()
    dao = SetorDAO()
    setores = []

    if nome:
        setores = dao.read_by_filters([('nme_setor', 'ilike', f'%{nome}%')])
        msg = f"{len(setores)} registro(s) encontrado(s)." if setores else f"Nenhum setor encontrado com '{nome}'."
        css_msg = "sucesso" if setores else "erro"
    else:
        msg = "Informe o nome para buscar."
        css_msg = "erro"

    return render_template('adm/setor/excluir.html', setores=setores, msg=msg, css_msg=css_msg)


@bp_setor.route('/confirmar_excluir/<int:idt>')
def confirmar_excluir(idt):
    dao = SetorDAO()
    setor = dao.read_by_idt(idt)

    if not setor:
        return render_template('adm/setor/excluir.html', setores=[], msg="Setor não encontrado!", css_msg="erro")

    if setor.sts_setor == "A":
        return render_template('adm/setor/excluir.html', setores=[setor],
                               msg="Defina o setor como INATIVO antes de excluir!", css_msg="erro")

    if dao.delete(idt):
        msg = f"Setor '{setor.nme_setor}' excluído com sucesso!"
        css_msg = "sucesso"
    else:
        msg = "Erro ao tentar excluir o setor!"
        css_msg = "erro"

    return render_template('adm/setor/excluir.html', setores=[], msg=msg, css_msg=css_msg)
