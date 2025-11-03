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


@bp_empregado.route('/alterar')
def alterar():
    return render_template('adm/empregado/alterar.html', empregado=None, msg="", css_msg="", locais=[])


@bp_empregado.route('/buscar_para_alterar', methods=['POST'])
def buscar_para_alterar():
    nome = request.form.get('nme_empregado', '').strip()
    dao = EmpregadoDAO()
    dao_local = LocalDAO()

    empregado_encontrado = None
    locais = dao_local.read_by_filters([('sts_local', '=', 'A')])

    if nome:
        resultados = dao.read_by_filters([('nme_empregado', 'ilike', f'%{nome}%')])
        if len(resultados) == 1:
            empregado_encontrado = resultados[0]
            msg = f"Empregado '{nome}' encontrado. Edite os campos abaixo."
            css_msg = "sucesso"
        elif len(resultados) > 1:
            msg = f"Foram encontrados {len(resultados)} empregados com esse nome. Seja mais específico."
            css_msg = "erro"
        else:
            msg = f"Nenhum empregado encontrado com o nome '{nome}'."
            css_msg = "erro"
    else:
        msg = "Informe o nome do empregado para buscar."
        css_msg = "erro"

    return render_template('adm/empregado/alterar.html', msg=msg, css_msg=css_msg, empregado=empregado_encontrado,
                           locais=locais)


@bp_empregado.route('/salvar_alterar', methods=['POST'])
def salvar_alterar():
    dao = EmpregadoDAO()
    dao_local = LocalDAO()

    idt = int(request.form['idt_empregado'])
    emp = dao.read_by_idt(idt)

    emp.eml_empregado = request.form['eml_empregado']
    emp.mat_empregado = request.form['mat_empregado']
    emp.nme_empregado = request.form['nme_empregado']
    emp.tel_empregado = request.form['tel_empregado']
    emp.rml_empregado = request.form['rml_empregado']
    # não sobrescreve senha a menos que preenchida
    pwd = request.form.get('pwd_empregado', '').strip()
    if pwd:
        emp.pwd_empregado = pwd
    emp.cod_local = int(request.form['cod_local'])
    emp.sts_empregado = request.form['sts_empregado']

    if dao.update(emp):
        msg = "Empregado alterado com sucesso!"
        css_msg = "sucesso"
    else:
        msg = "Erro ao tentar alterar empregado!"
        css_msg = "erro"

    locais = dao_local.read_by_filters([('sts_local', '=', 'A')])
    return render_template('adm/empregado/alterar.html', msg=msg, css_msg=css_msg, empregado=emp, locais=locais)


# -----------------------------------------
# 🗑️ DELETE - Excluir Empregado
# -----------------------------------------
@bp_empregado.route('/excluir')
def excluir():
    return render_template('adm/empregado/excluir.html', empregados=[], msg="", css_msg="")


@bp_empregado.route('/buscar_para_excluir', methods=['POST'])
def buscar_para_excluir():
    nome = request.form.get('nme_empregado', '').strip()
    dao = EmpregadoDAO()
    empregados = dao.read_by_filters([('nme_empregado', 'ilike', f'%{nome}%')]) if nome else []

    msg = (f"{len(empregados)} resultado(s) encontrado(s)." if empregados else "Nenhum empregado encontrado.")
    css_msg = "sucesso" if empregados else "erro"

    return render_template('adm/empregado/excluir.html', empregados=empregados, msg=msg, css_msg=css_msg)


@bp_empregado.route('/confirmar_excluir/<int:idt>')
def confirmar_excluir(idt):
    dao = EmpregadoDAO()
    emp = dao.read_by_idt(idt)

    if not emp:
        return render_template('adm/empregado/excluir.html', empregados=[], msg="Empregado não encontrado!",
                               css_msg="erro")

    if emp.sts_empregado == "A":
        return render_template('adm/empregado/excluir.html', empregados=[emp],
                               msg="Defina como INATIVO antes de excluir!", css_msg="erro")

    if dao.delete(idt):
        msg = f"Empregado '{emp.nme_empregado}' excluído com sucesso!"
        css_msg = "sucesso"
    else:
        msg = "Erro ao tentar excluir!"
        css_msg = "erro"

    return render_template('adm/empregado/excluir.html', empregados=[], msg=msg, css_msg=css_msg)
