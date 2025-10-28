from flask import Blueprint, render_template, request
from database.prestador_dao import PrestadorDAO
from database.setor_dao import SetorDAO

bp_prestador = Blueprint('prestador', __name__, url_prefix='/adm/prestador')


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
