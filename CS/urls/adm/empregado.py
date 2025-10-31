from flask import Blueprint, render_template, request
from database.empregado_dao import EmpregadoDAO
from database.local_dao import LocalDAO

bp_empregado = Blueprint('empregado', __name__, url_prefix='/adm/empregado')


# -----------------------------
# CREATE
# -----------------------------
@bp_empregado.route('/incluir')  # /adm/empregado/incluir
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


# -----------------------------
# READ
# -----------------------------
@bp_empregado.route('/consultar')  # /adm/empregado/consultar
def consultar():
    dao_local = LocalDAO()
    locais = dao_local.read_by_filters([('sts_local', '=', 'A')])
    return render_template('adm/empregado/consultar.html', empregados=[], locais=locais, filtro_usado='')


@bp_empregado.route('/roda_consultar', methods=['POST'])  # /adm/empregado/roda_consultar
def roda_consultar():
    nme_empregado = request.form.get('nme_empregado', '').strip()
    cod_local = request.form.get('cod_local', '').strip()

    filtros = []
    if nme_empregado:
        filtros.append(('nme_empregado', 'ilike', f'%{nme_empregado}%'))
    if cod_local:
        filtros.append(('cod_local', '=', int(cod_local)))

    filtro_usado = f'Nome do Empregado: {nme_empregado or "Não informado"} / Local: {cod_local or "Todos"}'

    dao_empregado = EmpregadoDAO()
    empregados = dao_empregado.read_by_filters(filtros) if filtros else dao_empregado.read_all()

    dao_local = LocalDAO()
    locais = dao_local.read_by_filters([('sts_local', '=', 'A')])

    return render_template('adm/empregado/consultar.html', empregados=empregados, locais=locais,
                           filtro_usado=filtro_usado)


# -----------------------------------------
# 🟡 UPDATE - Atualizar Empregado
# -----------------------------------------

@bp_empregado.route('/alterar/<int:idt_empregado>')  # /adm/emp/alterar/numero
def alterar(idt_empregado):
    dao = EmpregadoDAO()
    empregado = dao.read_by_idt(idt_empregado)

    dao_local = LocalDAO()
    locais = dao_local.read_by_filters([('sts_local', '=', 'A')])

    return render_template(
        'adm/empregado/alterar.html',
        msg="",
        css_msg="",
        empregado=empregado,
        locais=locais
    )


@bp_empregado.route('/salva_alterar', methods=['POST'])  # /adm/emp/salva_alterar
def salva_alterar():
    dao = EmpregadoDAO()
    empregado = dao.read_by_idt(int(request.form['idt_empregado']))

    empregado.eml_empregado = request.form['eml_empregado']
    empregado.mat_empregado = request.form['mat_empregado']
    empregado.nme_empregado = request.form['nme_empregado']
    empregado.tel_empregado = request.form['tel_empregado']
    empregado.rml_empregado = request.form['rml_empregado']
    empregado.pwd_empregado = request.form['pwd_empregado']
    empregado.sts_empregado = request.form['sts_empregado']
    empregado.cod_local = int(request.form['cod_local'])

    if dao.update(empregado):
        msg = "Empregado alterado com sucesso!"
        css_msg = "sucesso"
    else:
        msg = "Falha ao tentar alterar empregado!"
        css_msg = "erro"

    dao_local = LocalDAO()
    locais = dao_local.read_by_filters([('sts_local', '=', 'A')])

    return render_template(
        'adm/empregado/alterar.html',
        msg=msg,
        css_msg=css_msg,
        empregado=empregado,
        locais=locais
    )

