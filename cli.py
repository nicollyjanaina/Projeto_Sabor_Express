import os

from use_cases.create_restaurant import RestauranteJaExisteError

# Essas variáveis guardam os use cases já prontos, entregues pela função
# configurar() (chamada uma vez só, pelo main.py). É a versão "procedural"
# da injeção de dependência: em vez de receber no __init__ de uma classe,
# recebemos no início e guardamos em variáveis do módulo.
_create_use_case = None
_list_use_case = None
_toggle_use_case = None
_update_use_case = None
_delete_use_case = None


def configurar(create_use_case, list_use_case, toggle_use_case, update_use_case, delete_use_case):
    global _create_use_case, _list_use_case, _toggle_use_case, _update_use_case, _delete_use_case
    _create_use_case = create_use_case
    _list_use_case = list_use_case
    _toggle_use_case = toggle_use_case
    _update_use_case = update_use_case
    _delete_use_case = delete_use_case


def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')


def exibir_nome_do_programa():
    print("""
░██████╗░█████╗░██████╗░░█████╗░██████╗░  ███████╗██╗░░██╗██████╗░██████╗░███████╗░██████╗░██████╗
██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗  ██╔════╝╚██╗██╔╝██╔══██╗██╔══██╗██╔════╝██╔════╝██╔════╝
╚█████╗░███████║██████╦╝██║░░██║██████╔╝  █████╗░░░╚███╔╝░██████╔╝██████╔╝█████╗░░╚█████╗░╚█████╗░
░╚═══██╗██╔══██║██╔══██╗██║░░██║██╔══██╗  ██╔══╝░░░██╔██╗░██╔═══╝░██╔══██╗██╔══╝░░░╚═══██╗░╚═══██╗
██████╔╝██║░░██║██████╦╝╚█████╔╝██║░░██║  ███████╗██╔╝╚██╗██║░░░░░██║░░██║███████╗██████╔╝██████╔╝
╚═════╝░╚═╝░░╚═╝╚═════╝░░╚════╝░╚═╝░░╚═╝  ╚══════╝╚═╝░░╚═╝╚═╝░░░░░╚═╝░░╚═╝╚══════╝╚═════╝░╚═════╝░
""")


def exibir_opcoes():
    print('1. Cadastrar restaurante')
    print('2. Listar restaurantes')
    print('3. Alternar estado do restaurante')
    print('4. Atualizar dados do restaurante')
    print('5. Remover restaurante')
    print('6. Sair\n')


def finalizar_app():
    exibir_subtitulo('Finalizar app')
    print('Até logo!')
    raise SystemExit(0)


def voltar_ao_menu_principal():
    input('\nDigite uma tecla para voltar ao menu ')
    iniciar_menu()


def opcao_invalida():
    print('Opção inválida!\n')
    voltar_ao_menu_principal()


def exibir_subtitulo(texto):
    limpar_tela()
    linha = '*' * (len(texto))
    print(linha)
    print(texto)
    print(linha)
    print()


def cadastrar_novo_restaurante():
    exibir_subtitulo('Cadastro de novos restaurantes')
    nome_do_restaurante = input('Digite o nome do restaurante que deseja cadastrar: ')
    categoria = input(f'Digite o nome da categoria do restaurante {nome_do_restaurante}: ')

    try:
        _create_use_case.execute(nome_do_restaurante, categoria)
        print(f'O restaurante {nome_do_restaurante} foi cadastrado com sucesso!')
    except (RestauranteJaExisteError, ValueError) as erro:
        print(f'Erro: {erro}')

    voltar_ao_menu_principal()


def listar_restaurantes():
    exibir_subtitulo('Listando restaurantes')
    restaurantes = _list_use_case.execute()

    if not restaurantes:
        print('Nenhum restaurante cadastrado ainda.')
    else:
        print(f'{"Nome do restaurante".ljust(22)} | {"Categoria".ljust(20)} | Status')
        for restaurante in restaurantes:
            nome_restaurante = restaurante.nome
            categoria = restaurante.categoria
            ativo = 'ativado' if restaurante.ativo else 'desativado'
            print(f'- {nome_restaurante.ljust(20)} | {categoria.ljust(20)} | {ativo}')

    voltar_ao_menu_principal()


def alternar_estado_restaurante():
    exibir_subtitulo('Alterando estado do restaurante')
    nome_restaurante = input('Digite o nome do restaurante que deseja alterar o estado: ')

    restaurante = _toggle_use_case.execute(nome_restaurante)

    if restaurante is None:
        print('O restaurante não foi encontrado')
    else:
        mensagem = (
            f'O restaurante {nome_restaurante} foi ativado com sucesso'
            if restaurante.ativo
            else f'O restaurante {nome_restaurante} foi desativado com sucesso'
        )
        print(mensagem)

    voltar_ao_menu_principal()


def atualizar_restaurante():
    exibir_subtitulo('Atualizar dados do restaurante')
    nome_atual = input('Digite o nome do restaurante que deseja atualizar: ')
    novo_nome = input('Novo nome (Enter para manter o atual): ')
    nova_categoria = input('Nova categoria (Enter para manter a atual): ')

    try:
        restaurante = _update_use_case.execute(nome_atual, novo_nome, nova_categoria)
        if restaurante is None:
            print('O restaurante não foi encontrado')
        else:
            print(f'Restaurante atualizado com sucesso: {restaurante.nome} / {restaurante.categoria}')
    except RestauranteJaExisteError as erro:
        print(f'Erro: {erro}')

    voltar_ao_menu_principal()


def remover_restaurante():
    exibir_subtitulo('Remover restaurante')
    nome_restaurante = input('Digite o nome do restaurante que deseja remover: ')

    removido = _delete_use_case.execute(nome_restaurante)

    if removido:
        print(f'O restaurante {nome_restaurante} foi removido com sucesso')
    else:
        print('O restaurante não foi encontrado')

    voltar_ao_menu_principal()


def escolher_opcao():
    try:
        opcao_escolhida = int(input('Escolha uma opção: '))

        if opcao_escolhida == 1:
            cadastrar_novo_restaurante()
        elif opcao_escolhida == 2:
            listar_restaurantes()
        elif opcao_escolhida == 3:
            alternar_estado_restaurante()
        elif opcao_escolhida == 4:
            atualizar_restaurante()
        elif opcao_escolhida == 5:
            remover_restaurante()
        elif opcao_escolhida == 6:
            finalizar_app()
        else:
            opcao_invalida()
    except ValueError:
        opcao_invalida()


def iniciar_menu():
    limpar_tela()
    exibir_nome_do_programa()
    exibir_opcoes()
    escolher_opcao()