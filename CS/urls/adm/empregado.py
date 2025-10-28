from flask import Blueprint, render_template, request
from database.empregado_dao import EmpregadoDAO
from database.local_dao import LocalDAO

bp_empregado = Blueprint('empregado', __name__, url_prefix='/adm/empregado')


@bp_empregado.route('/incluir')
def incluir():
    dao_local = LocalDAO()
    lst_locais = dao_local.read_by_filters([('sts_local', '=', 'A')])
    return render_template('adm/empregado/incluir.html', msg="", css_msg="", lst_locais=lst_locais)


@bp_empregado.route('/salvar_incluir', methods=['POST'])
def salvar_incluir():
    dao = EmpregadoDAO()
    emp = dao.new_object()

    emp.eml_empregado = request.form['eml_empregado']
    emp.mat_empregado = request.form['mat_empregado']
    emp.nme_empregado = request.form['nme_empregado']
    emp.sts_empregado = request.form['sts_empregado']
    emp.tel_empregado = request.form['tel_empregado']
    emp.rml_empregado = request.form['rml_empregado']
    emp.pwd_empregado = request.form['pwd_empregado']
    emp.cod_local = request.form['cod_local']

    if dao.insert(emp):
        msg = f"Empregado nº {emp.idt_empregado} inserido com sucesso!"
        css_msg = "sucesso"
    else:
        msg = "Erro ao tentar incluir empregado!"
        css_msg = "erro"

    dao_local = LocalDAO()
    lst_locais = dao_local.read_by_filters([('sts_local', '=', 'A')])

    return render_template('adm/empregado/incluir.html', msg=msg, css_msg=css_msg, lst_locais=lst_locais)
