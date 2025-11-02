from flask import Blueprint, render_template, request
from database.setor_dao import SetorDAO
from database.servico_dao import ServicoDAO


bp_serv = Blueprint('serv', __name__, url_prefix='/adm/serv')


@bp_serv.route('/incluir')  # /adm/serv/incluir
def incluir():
    dao = SetorDAO()
    lst_setores = dao.read_by_filters([('sts_setor', '=', 'A')])
    return render_template('adm/serv/incluir.html', msg="", css_msg="", lst_setores=lst_setores)


@bp_serv.route('/salvar_incluir', methods=['POST'])  # /adm/serv/salvar_incluir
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


@bp_serv.route('/consultar')  # /adm/serv/consultar
def consultar():
    dao_setor = SetorDAO()
    setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])
    return render_template('adm/serv/consultar.html', servicos=[], setores=setores, filtro_usado='')


@bp_serv.route('/roda_consultar', methods=['POST'])  # /adm/serv/rodar_consultar
def roda_consultar():
    nme_servico = request.form['nme_servico']
    cod_setor = request.form['cod_setor']
    filtros = []
    if nme_servico:
        filtros.append(('nme_servico', 'ilike', f'%{nme_servico}%'))
    if cod_setor:
        filtros.append(('cod_setor', '=', int(cod_setor)))
    filtro_usado = f'Nome do Serviço: {nme_servico or "Não informado"} / Código do Setor: {cod_setor or "Todos"}'

    dao = ServicoDAO()
    servicos = dao.read_by_filters(filtros)

    dao_setor = SetorDAO()
    setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])
    return render_template('adm/serv/consultar.html', servicos=servicos, setores=setores, filtro_usado=filtro_usado)


@bp_serv.route('/alterar')
def alterar():
    return render_template('adm/serv/alterar.html', servico=None, msg="", css_msg="", setores=[])


@bp_serv.route('/buscar_para_alterar', methods=['POST'])
def buscar_para_alterar():
    nome = request.form.get('nme_servico', '').strip()
    dao = ServicoDAO()
    dao_setor = SetorDAO()

    servico_encontrado = None
    setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])

    if nome:
        resultados = dao.read_by_filters([('nme_servico', 'ilike', f'%{nome}%')])
        if len(resultados) == 1:
            servico_encontrado = resultados[0]
            msg = f"Serviço '{nome}' encontrado. Edite os campos abaixo."
            css_msg = "sucesso"
        elif len(resultados) > 1:
            msg = f"Foram encontrados {len(resultados)} serviços com esse nome. Seja mais específico."
            css_msg = "erro"
        else:
            msg = f"Nenhum serviço encontrado com o nome '{nome}'."
            css_msg = "erro"
    else:
        msg = "Informe o nome do serviço para buscar."
        css_msg = "erro"

    return render_template('adm/serv/alterar.html',
                           msg=msg, css_msg=css_msg,
                           servico=servico_encontrado, setores=setores)


@bp_serv.route('/salvar_alterar', methods=['POST'])
def salvar_alterar():
    dao = ServicoDAO()
    dao_setor = SetorDAO()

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
        msg = "Erro ao tentar alterar serviço!"
        css_msg = "erro"

    setores = dao_setor.read_by_filters([('sts_setor', '=', 'A')])
    return render_template('adm/serv/alterar.html', msg=msg, css_msg=css_msg, servico=serv, setores=setores)


@bp_serv.route('/excluir')
def excluir():
    dao_setor = SetorDAO()
    setores = dao_setor.read_all()
    return render_template('adm/serv/excluir.html', servicos=[], setores=setores, filtro_usado="", msg="", css_msg="")

@bp_serv.route('/roda_excluir', methods=['POST'])
def roda_excluir():
    nme_servico = request.form['nme_servico']
    cod_setor = request.form['cod_setor']
    dao = ServicoDAO()
    filtros = []
    if nme_servico:
        filtros.append(('nme_servico', 'ilike', f'%{nme_servico}%'))
    if cod_setor:
        filtros.append(('cod_setor', '=', cod_setor))
    servicos = dao.read_by_filters(filtros)
    dao_setor = SetorDAO()
    setores = dao_setor.read_all()
    return render_template('adm/serv/excluir.html', servicos=servicos, setores=setores, msg="", css_msg="", filtro_usado=f'Filtro: {nme_servico}')

@bp_serv.route('/confirmar_excluir/<int:idt>')
def confirmar_excluir(idt):
    dao = ServicoDAO()
    if dao.delete(idt):
        msg = "Serviço excluído com sucesso!"
        css_msg = "sucesso"
    else:
        msg = "Erro ao excluir serviço. Verifique dependências."
        css_msg = "erro"
    dao_setor = SetorDAO()
    setores = dao_setor.read_all()
    return render_template('adm/serv/excluir.html', servicos=[], setores=setores, msg=msg, css_msg=css_msg, filtro_usado="")
