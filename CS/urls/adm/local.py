from flask import Blueprint, render_template, request
from database.local_dao import LocalDAO
from database.setor_dao import SetorDAO

bp_local = Blueprint('local', __name__, url_prefix='/adm/local')


# -----------------------------
# CREATE
# -----------------------------
@bp_local.route('/incluir')  # /adm/local/incluir
def incluir():
    dao_setor = SetorDAO()
    lst_setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])
    return render_template('adm/local/incluir.html', msg="", css_msg="", lst_setores=lst_setores)


@bp_local.route('/salvar_incluir', methods=['POST'])
def salvar_incluir():
    dao = LocalDAO()
    local = dao.new_object()

    local.nme_local = request.form['nme_local']
    local.lat_local = request.form['lat_local']
    local.lgt_local = request.form['lgt_local']
    local.sts_local = request.form['sts_local']
    local.cod_setor = request.form['cod_setor']

    if dao.insert(local):
        msg = f"Local número {local.idt_local} inserido com sucesso!"
        css_msg = "sucesso"
    else:
        msg = "Erro ao tentar incluir local!"
        css_msg = "erro"

    dao_setor = SetorDAO()
    lst_setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])

    return render_template('adm/local/incluir.html', msg=msg, css_msg=css_msg, lst_setores=lst_setores)


# -----------------------------
# READ
# -----------------------------
@bp_local.route('/consultar')  # /adm/local/consultar
def consultar():
    dao_setor = SetorDAO()
    setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])
    return render_template('adm/local/consultar.html', locais=[], setores=setores, filtro_usado='')


@bp_local.route('/roda_consultar', methods=['POST'])  # /adm/local/roda_consultar
def roda_consultar():
    nme_local = request.form.get('nme_local', '').strip()
    cod_setor = request.form.get('cod_setor', '').strip()

    filtros = []
    if nme_local:
        filtros.append(('nme_local', 'ilike', f'%{nme_local}%'))
    if cod_setor:
        filtros.append(('cod_setor', '=', int(cod_setor)))

    filtro_usado = f'Nome do Local: {nme_local or "Não informado"} / Código do Setor: {cod_setor or "Todos"}'

    dao_local = LocalDAO()
    locais = dao_local.read_by_filters(filtros) if filtros else dao_local.read_all()

    dao_setor = SetorDAO()
    setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])

    return render_template('adm/local/consultar.html', locais=locais, setores=setores, filtro_usado=filtro_usado)

@bp_local.route('/alterar/<int:idt>')  # /adm/local/alterar/numero
def alterar_local(idt): # NOME DA FUNÇÃO CORRIGIDO
    dao = LocalDAO()
    local = dao.read_by_idt(idt)

    dao_setor = SetorDAO()
    setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])

    return render_template('adm/local/alterar.html', msg="", css_msg="",
                           local=local, setores=setores)


@bp_local.route('/salva_alterar', methods=['POST'])
def salva_alterar_local(): # NOME DA FUNÇÃO CORRIGIDO
    dao = LocalDAO()
    local = dao.read_by_idt(int(request.form['idt_local']))

    local.nme_local = request.form['nme_local']
    local.lat_local = float(request.form['lat_local'])
    local.lgt_local = float(request.form['lgt_local'])
    local.sts_local = request.form['sts_local']
    local.cod_setor = int(request.form['cod_setor'])

    if dao.update(local):
        msg = 'Local alterado com sucesso!'
        css_msg = "sucesso"
    else:
        msg = 'Falha ao tentar alterar local!'
        css_msg = "erro"

    dao_setor = SetorDAO()
    setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])

    return render_template('adm/local/alterar.html',
                           msg=msg, css_msg=css_msg, local=local, setores=setores)