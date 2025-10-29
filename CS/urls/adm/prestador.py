from flask import Blueprint, render_template, request
from database.prestador_dao import PrestadorDAO
from database.setor_dao import SetorDAO

bp_prestador = Blueprint('prestador', __name__, url_prefix='/adm/prestador')


# -----------------------------------------
# 🟢 CREATE - Incluir Prestador
# -----------------------------------------
@bp_prestador.route('/incluir')
def incluir():
    dao_setor = SetorDAO()
    lst_setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])
    return render_template('adm/prestador/incluir.html', msg="", css_msg="", lst_setores=lst_setores)


@bp_prestador.route('/salvar_incluir', methods=['POST'])
def salvar_incluir():
    dao = PrestadorDAO()
    prest = dao.new_object()

    prest.nme_prestador = request.form['nme_prestador']
    prest.mat_prestador = request.form['mat_prestador']
    prest.eml_prestador = request.form['eml_prestador']
    prest.tel_prestador = request.form['tel_prestador']
    prest.rml_prestador = request.form['rml_prestador']
    prest.pwd_prestador = request.form['pwd_prestador']
    prest.sts_prestador = request.form['sts_prestador']
    prest.cod_setor = request.form['cod_setor']

    if dao.insert(prest):
        msg = f"Prestador nº {prest.idt_prestador} inserido com sucesso!"
        css_msg = "sucesso"
    else:
        msg = "Erro ao tentar incluir prestador!"
        css_msg = "erro"

    dao_setor = SetorDAO()
    lst_setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])
    return render_template('adm/prestador/incluir.html', msg=msg, css_msg=css_msg, lst_setores=lst_setores)


# -----------------------------------------
# 🔍 READ - Consultar Prestador
# -----------------------------------------
@bp_prestador.route('/consultar')  # /adm/prestador/consultar
def consultar():
    dao_setor = SetorDAO()
    setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])
    return render_template('adm/prestador/consultar.html', prestadores=[], setores=setores, filtro_usado='')


@bp_prestador.route('/roda_consultar', methods=['POST'])  # /adm/prestador/roda_consultar
def roda_consultar():
    nme_prestador = request.form.get('nme_prestador', '').strip()
    cod_setor = request.form.get('cod_setor', '').strip()

    filtros = []
    if nme_prestador:
        filtros.append(('nme_prestador', 'ilike', f'%{nme_prestador}%'))
    if cod_setor:
        filtros.append(('cod_setor', '=', int(cod_setor)))

    filtro_usado = f'Prestador: {nme_prestador or "Não informado"} / Setor: {cod_setor or "Todos"}'

    dao = PrestadorDAO()
    prestadores = dao.read_by_filters(filtros) if filtros else dao.read_all()

    dao_setor = SetorDAO()
    setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])

    return render_template(
        'adm/prestador/consultar.html',
        prestadores=prestadores,
        setores=setores,
        filtro_usado=filtro_usado
    )
