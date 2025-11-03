from flask import Blueprint, render_template, request
from database.setor_dao import SetorDAO
from database.servico_dao import ServicoDAO

bp_serv = Blueprint('serv', __name__, url_prefix='/adm/serv')


# ✅ INCLUIR
@bp_serv.route('/incluir')
def incluir():
    dao = SetorDAO()
    lst_setores = dao.read_by_filters([('sts_setor', '=', 'A')])
    return render_template('adm/serv/incluir.html', msg="", css_msg="", lst_setores=lst_setores)


@bp_serv.route('/salvar_incluir', methods=['POST'])
def salvar_incluir():
    dao = ServicoDAO()
    serv = dao.new_object()
    serv.nme_servico = request.form['nme_servico']
    serv.num_dias_servico = request.form['num_dias_servico']
    serv.vlr_servico = request.form['vlr_servico']
    serv.txt_modelo_servico = request.form['txt_modelo_servico']
    serv.sts_servico = request.form['sts_servico']
    serv.cod_setor = request.form['cod_setor']

    if dao.insert(serv):
        msg = f"Serviço número {serv.idt_servico} inserido com sucesso!"
        css_msg = "sucesso"
    else:
        msg = "Erro ao tentar incluir serviço!"
        css_msg = "erro"

    dao_setor = SetorDAO()
    lst_setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])

    return render_template('adm/serv/incluir.html', msg=msg, css_msg=css_msg, lst_setores=lst_setores)


# ✅ CONSULTAR
@bp_serv.route('/consultar')
def consultar():
    dao_setor = SetorDAO()
    setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])
    return render_template('adm/serv/consultar.html', servicos=[], setores=setores, filtro_usado='')


@bp_serv.route('/roda_consultar', methods=['POST'])
def roda_consultar():
    nme_servico = request.form['nme_servico']
    cod_setor = request.form['cod_setor']
    filtros = []
    if nme_servico:
        filtros.append(('nme_servico', 'ilike', f'%{nme_servico}%'))
    if cod_setor:
        filtros.append(('cod_setor', '=', int(cod_setor)))

    filtro_usado = f'Nome: {nme_servico or "Todos"} / Setor: {cod_setor or "Todos"}'
    dao = ServicoDAO()
    servicos = dao.read_by_filters(filtros)
    setores = SetorDAO().read_by_filters([('sts_setor', '=', 'A')])

    return render_template('adm/serv/consultar.html', servicos=servicos, setores=setores, filtro_usado=filtro_usado)


# ✅ ALTERAR
@bp_serv.route('/alterar')
def alterar():
    return render_template('adm/serv/alterar.html', servico=None, msg="", css_msg="", setores=[])


@bp_serv.route('/buscar_para_alterar', methods=['POST'])
def buscar_para_alterar():
    nome = request.form.get('nme_servico', '').strip()
    dao = ServicoDAO()
    setores = SetorDAO().read_by_filters([('sts_setor', '=', 'A')])

    servico_encontrado = None
    if nome:
        resultados = dao.read_by_filters([('nme_servico', 'ilike', f'%{nome}%')])
        if len(resultados) == 1:
            servico_encontrado = resultados[0]
            msg = "Serviço encontrado!"
            css_msg = "sucesso"
        elif len(resultados) > 1:
            msg = "Mais de um encontrado! Especifique melhor."
            css_msg = "erro"
        else:
            msg = "Nenhum encontrado!"
            css_msg = "erro"
    else:
        msg = "Informe o nome!"
        css_msg = "erro"

    return render_template('adm/serv/alterar.html',
                           servico=servico_encontrado, setores=setores,
                           msg=msg, css_msg=css_msg)


@bp_serv.route('/salvar_alterar', methods=['POST'])
def salvar_alterar():
    dao = ServicoDAO()
    idt = int(request.form['idt_servico'])
    serv = dao.read_by_idt(idt)

    serv.nme_servico = request.form['nme_servico']
    serv.num_dias_servico = int(request.form['num_dias_servico'])
    serv.vlr_servico = float(request.form['vlr_servico'])
    serv.txt_modelo_servico = request.form['txt_modelo_servico']
    serv.sts_servico = request.form['sts_servico']
    serv.cod_setor = int(request.form['cod_setor'])

    if dao.update(serv):
        msg = "Serviço alterado com sucesso!"
        css_msg = "sucesso"
    else:
        msg = "Erro ao tentar alterar!"
        css_msg = "erro"

    setores = SetorDAO().read_by_filters([('sts_setor', '=', 'A')])
    return render_template('adm/serv/alterar.html', servico=serv, setores=setores, msg=msg, css_msg=css_msg)


# ✅ EXCLUIR
@bp_serv.route('/excluir')
def excluir():
    return render_template('adm/serv/excluir.html', servicos=[], msg="", css_msg="")


@bp_serv.route('/buscar_para_excluir', methods=['POST'])
def buscar_para_excluir():
    nome = request.form.get('nme_servico', '').strip()
    dao = ServicoDAO()
    servicos = dao.read_by_filters([('nme_servico', 'ilike', f'%{nome}%')]) if nome else []

    msg = f"{len(servicos)} resultado(s) encontrado(s)." if servicos else "Nenhum serviço encontrado."
    css_msg = "sucesso" if servicos else "erro"

    return render_template('adm/serv/excluir.html', servicos=servicos, msg=msg, css_msg=css_msg)


@bp_serv.route('/confirmar_excluir/<int:idt>')
def confirmar_excluir(idt):
    dao = ServicoDAO()
    servico = dao.read_by_idt(idt)

    if not servico:
        return render_template('adm/serv/excluir.html', servicos=[], msg="Não encontrado!", css_msg="erro")

    if servico.sts_servico == "A":
        return render_template('adm/serv/excluir.html', servicos=[servico],
                               msg="Defina como INATIVO antes de excluir!", css_msg="erro")

    if dao.delete(idt):
        msg = f"'{servico.nme_servico}' excluído!"
        css_msg = "sucesso"
    else:
        msg = "Erro ao excluir!"
        css_msg = "erro"

    return render_template('adm/serv/excluir.html', servicos=[], msg=msg, css_msg=css_msg)
