from flask import Blueprint, render_template, request
from database.local_dao import LocalDAO
from database.setor_dao import SetorDAO

bp_local = Blueprint('local', __name__, url_prefix='/adm/local')


# ====================================================
# 🟢 CREATE (INCLUIR)
# ====================================================
@bp_local.route('/incluir')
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


# ====================================================
# 🔵 READ (CONSULTAR)
# ====================================================
@bp_local.route('/consultar')
def consultar():
    dao_setor = SetorDAO()
    setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])
    return render_template('adm/local/consultar.html', locais=[], setores=setores, filtro_usado='')


@bp_local.route('/roda_consultar', methods=['POST'])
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

    return render_template('adm/local/consultar.html',
                           locais=locais, setores=setores, filtro_usado=filtro_usado)


# ===========================
# ALTERAR (Buscar + Editar)
# ===========================
@bp_local.route('/alterar')
def alterar():
    """Página inicial da tela de alteração — mostra campo de busca."""
    return render_template('adm/local/alterar.html', local=None, msg="", css_msg="", setores=[])


@bp_local.route('/buscar_para_alterar', methods=['POST'])
def buscar_para_alterar():
    """Busca o local pelo nome e exibe o formulário de edição."""
    nome_local = request.form.get('nme_local', '').strip()

    dao_local = LocalDAO()
    dao_setor = SetorDAO()

    local_encontrado = None
    setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])

    if nome_local:
        resultados = dao_local.read_by_filters([('nme_local', 'ilike', f'%{nome_local}%')])
        if len(resultados) == 1:
            local_encontrado = resultados[0]
            msg = f"Local '{nome_local}' encontrado. Edite os campos abaixo."
            css_msg = "sucesso"
        elif len(resultados) > 1:
            msg = f"Foram encontrados {len(resultados)} locais com esse nome. Seja mais específico."
            css_msg = "erro"
        else:
            msg = f"Nenhum local encontrado com o nome '{nome_local}'."
            css_msg = "erro"
    else:
        msg = "Informe o nome do local para buscar."
        css_msg = "erro"

    return render_template('adm/local/alterar.html',
                           msg=msg, css_msg=css_msg,
                           local=local_encontrado, setores=setores)


@bp_local.route('/salvar_alterar', methods=['POST'])
def salvar_alterar():
    """Salva as alterações feitas no local."""
    dao_local = LocalDAO()
    dao_setor = SetorDAO()

    idt_local = int(request.form['idt_local'])
    local = dao_local.read_by_idt(idt_local)

    # Atualiza com os novos dados
    local.nme_local = request.form['nme_local']
    local.lat_local = float(request.form['lat_local'])
    local.lgt_local = float(request.form['lgt_local'])
    local.cod_setor = int(request.form['cod_setor'])
    local.sts_local = request.form['sts_local']

    if dao_local.update(local):
        msg = "Local alterado com sucesso!"
        css_msg = "sucesso"
    else:
        msg = "Erro ao tentar alterar o local!"
        css_msg = "erro"

    setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])
    return render_template('adm/local/alterar.html', msg=msg, css_msg=css_msg, local=local, setores=setores)


# ====================================================
#  DELETE (EXCLUIR)
# ====================================================
@bp_local.route('/excluir')
def excluir():
    # Tela inicial de exclusão: só busca
    return render_template('adm/local/excluir.html', locais=[], msg="", css_msg="")


@bp_local.route('/buscar_para_excluir', methods=['POST'])
def buscar_para_excluir():
    nome_local = request.form.get('nme_local', '').strip()

    dao_local = LocalDAO()
    locais = []

    if nome_local:
        locais = dao_local.read_by_filters([('nme_local', 'ilike', f'%{nome_local}%')])
        if not locais:
            msg = f"Nenhum local encontrado com nome '{nome_local}'"
            css_msg = "erro"
        else:
            msg = f"{len(locais)} registro(s) encontrado(s)."
            css_msg = "sucesso"
    else:
        msg = "Informe o nome para buscar."
        css_msg = "erro"

    return render_template('adm/local/excluir.html', locais=locais, msg=msg, css_msg=css_msg)


@bp_local.route('/confirmar_excluir/<int:idt>')
def confirmar_excluir(idt):
    dao_local = LocalDAO()
    local = dao_local.read_by_idt(idt)

    if not local:
        msg = "Local não encontrado!"
        css_msg = "erro"
        return render_template('adm/local/excluir.html', locais=[], msg=msg, css_msg=css_msg)

    # ✅ Regra de negócio: só excluir se estiver INATIVO
    if local.sts_local == "A":
        msg = f"Não é permitido excluir locais ATIVOS! Altere o status para Inativo antes de excluir."
        css_msg = "erro"
        return render_template('adm/local/excluir.html', locais=[local], msg=msg, css_msg=css_msg)

    # ✅ Agora sim, pode excluir
    if dao_local.delete(idt):
        msg = f"Local '{local.nme_local}' excluído com sucesso!"
        css_msg = "sucesso"
    else:
        msg = "Erro ao tentar excluir local!"
        css_msg = "erro"

    return render_template('adm/local/excluir.html', locais=[], msg=msg, css_msg=css_msg)
