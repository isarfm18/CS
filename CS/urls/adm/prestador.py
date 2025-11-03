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


@bp_prestador.route('/alterar')
def alterar():
    return render_template('adm/prestador/alterar.html', prestador=None, msg="", css_msg="", setores=[])


@bp_prestador.route('/buscar_para_alterar', methods=['POST'])
def buscar_para_alterar():
    nome = request.form.get('nme_prestador', '').strip()
    dao = PrestadorDAO()
    dao_setor = SetorDAO()

    prestador_encontrado = None
    setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])

    if nome:
        resultados = dao.read_by_filters([('nme_prestador', 'ilike', f'%{nome}%')])
        if len(resultados) == 1:
            prestador_encontrado = resultados[0]
            msg = f"Prestador '{nome}' encontrado. Edite os campos abaixo."
            css_msg = "sucesso"
        elif len(resultados) > 1:
            msg = f"Foram encontrados {len(resultados)} prestadores com esse nome. Seja mais específico."
            css_msg = "erro"
        else:
            msg = f"Nenhum prestador encontrado com o nome '{nome}'."
            css_msg = "erro"
    else:
        msg = "Informe o nome do prestador para buscar."
        css_msg = "erro"

    return render_template('adm/prestador/alterar.html', msg=msg, css_msg=css_msg, prestador=prestador_encontrado,
                           setores=setores)


@bp_prestador.route('/salvar_alterar', methods=['POST'])
def salvar_alterar():
    dao = PrestadorDAO()
    dao_setor = SetorDAO()

    idt = int(request.form['idt_prestador'])
    p = dao.read_by_idt(idt)

    p.mat_prestador = request.form.get('mat_prestador', None)
    p.nme_prestador = request.form['nme_prestador']
    p.eml_prestador = request.form['eml_prestador']
    p.tel_prestador = request.form['tel_prestador']
    p.rml_prestador = request.form['rml_prestador']
    pwd = request.form.get('pwd_prestador', '').strip()
    if pwd:
        p.pwd_prestador = pwd
    p.cod_setor = int(request.form['cod_setor'])
    p.sts_prestador = request.form['sts_prestador']

    if dao.update(p):
        msg = "Prestador alterado com sucesso!"
        css_msg = "sucesso"
    else:
        msg = "Erro ao tentar alterar prestador!"
        css_msg = "erro"

    setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])
    return render_template('adm/prestador/alterar.html', msg=msg, css_msg=css_msg, prestador=p, setores=setores)


# -----------------------------------------
# 🗑️ DELETE - Excluir Prestador
# -----------------------------------------
@bp_prestador.route('/excluir')
def excluir():
    return render_template('adm/prestador/excluir.html', prestadores=[], msg="", css_msg="")


@bp_prestador.route('/buscar_para_excluir', methods=['POST'])
def buscar_para_excluir():
    nome = request.form.get('nme_prestador', '').strip()
    dao = PrestadorDAO()
    prestadores = dao.read_by_filters([('nme_prestador', 'ilike', f'%{nome}%')]) if nome else []

    msg = f"{len(prestadores)} resultado(s) encontrado(s)." if prestadores else "Nenhum prestador encontrado."
    css_msg = "sucesso" if prestadores else "erro"

    return render_template('adm/prestador/excluir.html', prestadores=prestadores, msg=msg, css_msg=css_msg)


@bp_prestador.route('/confirmar_excluir/<int:idt>')
def confirmar_excluir(idt):
    dao = PrestadorDAO()
    prest = dao.read_by_idt(idt)

    if not prest:
        return render_template('adm/prestador/excluir.html', prestadores=[], msg="Prestador não encontrado!",
                               css_msg="erro")

    if prest.sts_prestador == "A":
        return render_template('adm/prestador/excluir.html', prestadores=[prest],
                               msg="Defina como INATIVO antes de excluir!", css_msg="erro")

    if dao.delete(idt):
        msg = f"Prestador '{prest.nme_prestador}' excluído com sucesso!"
        css_msg = "sucesso"
    else:
        msg = "Erro ao tentar excluir!"
        css_msg = "erro"

    return render_template('adm/prestador/excluir.html', prestadores=[], msg=msg, css_msg=css_msg)
