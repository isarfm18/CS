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
    # Exibe a tela de consulta vazia, com formulário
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

    if not setores:
        msg = "Nenhum setor encontrado."
        css_msg = "erro"
    else:
        msg = ""
        css_msg = ""

    return render_template(
        'adm/setor/consultar.html',
        setores=setores,
        filtro_usado=filtro_usado,
        msg=msg,
        css_msg=css_msg
    )


# -----------------------------------------
# 🟡 UPDATE - Atualizar Setor
# -----------------------------------------
@bp_setor.route('/atualizar')  # /adm/setor/atualizar
def atualizar():
    # Página inicial da atualização (sem filtros ainda)
    return render_template('adm/setor/atualizar.html', setores=[], filtro_usado='')


@bp_setor.route('/roda_atualizar', methods=['POST'])  # /adm/setor/rodar_atualizar
def roda_atualizar():
    nme_setor = request.form.get('nme_setor', '').strip()
    dao = SetorDAO()

    if nme_setor:
        setores = dao.read_by_like('nme_setor', nme_setor)
        filtro_usado = f'Nome do Setor: {nme_setor}'
    else:
        setores = dao.read_all()
        filtro_usado = 'Todos os setores cadastrados'

    if not setores:
        msg = "Nenhum setor encontrado."
        css_msg = "erro"
    else:
        msg = ""
        css_msg = ""

    return render_template(
        'adm/setor/atualizar.html',
        setores=setores,
        filtro_usado=filtro_usado,
        msg=msg,
        css_msg=css_msg
    )


# -----------------------------------------
# 🔴 DELETE - Excluir Setor
# -----------------------------------------
@bp_setor.route('/excluir/<int:idt>')
def excluir(idt):
    dao = SetorDAO()

    if dao.delete(idt):
        msg = 'Setor excluído com sucesso!'
        css_msg = "sucesso"
    else:
        msg = 'Falha ao tentar excluir setor! Verifique se existe alguma dependência!'
        css_msg = "erro"

    # Após excluir, volta para a tela de atualização (consulta)
    setores = dao.read_all()

    return render_template(
        'adm/setor/atualizar.html',
        msg=msg,
        css_msg=css_msg,
        setores=setores,
        filtro_usado='Todos os setores cadastrados'
    )
