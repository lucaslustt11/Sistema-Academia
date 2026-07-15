from datetime import datetime, timedelta

clientes = []
planos = []
instrutores = []
modalidades = []
matriculas = []

#PERSISTENCIA DE CLIENTES
def salvar_clientes():

    with open("clientes.txt", "w", encoding="utf-8") as arquivo:

        for cliente in clientes:

            linha = (
                f"{cliente['id']};"
                f"{cliente['nome']};"
                f"{cliente['idade']};"
                f"{cliente['telefone']};"
                f"{cliente['peso']};"
                f"{cliente['altura']}\n"
            )

            arquivo.write(linha)

def carregar_clientes():

    try:

        with open("clientes.txt", "r", encoding="utf-8") as arquivo:

            for linha in arquivo:

                dados = linha.strip().split(";")

                cliente = {

                    "id": int(dados[0]),
                    "nome": dados[1],
                    "idade": int(dados[2]),
                    "telefone": dados[3],
                    "peso": float(dados[4]),
                    "altura": float(dados[5])

                }

                clientes.append(cliente)

    except FileNotFoundError:

        pass
#PERSISTENCIA DE PLANOS
def salvar_planos():

    with open("planos.txt", "w", encoding="utf-8") as arquivo:

        for plano in planos:

            linha = (
                f"{plano['id']};"
                f"{plano['nome']};"
                f"{plano['valor']};"
                f"{plano['duracao']}\n"
            )

            arquivo.write(linha)

def carregar_planos():

    try:

        with open("planos.txt", "r", encoding="utf-8") as arquivo:

            for linha in arquivo:

                dados = linha.strip().split(";")

                plano = {

                    "id": int(dados[0]),
                    "nome": dados[1],
                    "valor": float(dados[2]),
                    "duracao": int(dados[3])

                }

                planos.append(plano)

    except FileNotFoundError:

        pass

#PERSISTENCIA DE INSTRUTORES
def salvar_instrutores():

    with open("instrutores.txt", "w", encoding="utf-8") as arquivo:

        for instrutor in instrutores:

            linha = (
                f"{instrutor['id']};"
                f"{instrutor['nome']};"
                f"{instrutor['especialidade']}\n"
            )

            arquivo.write(linha)

def carregar_instrutores():

    try:

        with open("instrutores.txt", "r", encoding="utf-8") as arquivo:

            for linha in arquivo:

                dados = linha.strip().split(";")

                instrutor = {

                    "id": int(dados[0]),
                    "nome": dados[1],
                    "especialidade": dados[2]

                }

                instrutores.append(instrutor)

    except FileNotFoundError:

        pass

#PERSISTENCIA DE MODALIDADES
def salvar_modalidades():

    with open("modalidades.txt", "w", encoding="utf-8") as arquivo:

        for modalidade in modalidades:

            linha = (
                f"{modalidade['id']};"
                f"{modalidade['nome']};"
                f"{modalidade['horario']};"
                f"{modalidade['instrutor_id']}\n"
            )

            arquivo.write(linha)

def carregar_modalidades():

    try:

        with open("modalidades.txt", "r", encoding="utf-8") as arquivo:

            for linha in arquivo:

                dados = linha.strip().split(";")

                modalidade = {

                    "id": int(dados[0]),
                    "nome": dados[1],
                    "horario": dados[2],
                    "instrutor_id": int(dados[3])

                }

                modalidades.append(modalidade)

    except FileNotFoundError:

        pass

#PERSISTENCIA DE MATRICULAS
def salvar_matriculas():

    with open("matriculas.txt", "w", encoding="utf-8") as arquivo:

        for matricula in matriculas:

            modalidades = ",".join(
                map(str, matricula["modalidades"])
            )

            linha = (
                f"{matricula['id']};"
                f"{matricula['cliente_id']};"
                f"{matricula['plano_id']};"
                f"{modalidades};"
                f"{matricula['valor']};"
                f"{matricula['data_adesao']};"
                f"{matricula['vencimento']};"
                f"{matricula['status']}\n"
            )

            arquivo.write(linha)

def carregar_matriculas():

    try:

        with open("matriculas.txt", "r", encoding="utf-8") as arquivo:

            for linha in arquivo:

                dados = linha.strip().split(";")

                lista_modalidades = []

                for item in dados[3].split(","):

                    lista_modalidades.append(int(item))


                matricula = {

                    "id": int(dados[0]),

                    "cliente_id": int(dados[1]),

                    "plano_id": int(dados[2]),

                    "modalidades": lista_modalidades,

                    "valor": float(dados[4]),

                    "data_adesao": dados[5],

                    "vencimento": dados[6],

                    "status": dados[7]

                }

                matriculas.append(matricula)

    except FileNotFoundError:

        pass

#MENU PRINCIPAL
def menu_principal():
    print("\n========================================")
    print("      SISTEMA DE ACADEMIA")
    print("========================================")
    print("1 - Clientes")
    print("2 - Planos")
    print("3 - Instrutores")
    print("4 - Modalidades")
    print("5 - Matrículas")
    print("6 - Controle de Acesso")
    print("7 - Relatórios")
    print("0 - Sair")
    print("========================================")


#FUNÇÕES CLIENTES
def cadastrar_cliente():

    print("\n===== CADASTRO DE CLIENTE =====")

    nome = input("Nome: ")

    idade = int(input("Idade: "))

    telefone = input("Telefone: ")

    peso = float(input("Peso: "))

    altura = float(input("Altura: "))

    id_cliente = len(clientes) + 1

    cliente = {
        "id": id_cliente,
        "nome": nome,
        "idade": idade,
        "telefone": telefone,
        "peso": peso,
        "altura": altura
    }

    clientes.append(cliente)

    salvar_clientes()

    print("\nCliente cadastrado com sucesso!")

def listar_clientes():

    print("\n===== LISTA DE CLIENTES =====")

    if len(clientes) == 0:
        print("Nenhum cliente cadastrado.")
        return

    for cliente in clientes:

        print("----------------------------")
        print(f"ID: {cliente['id']}")
        print(f"Nome: {cliente['nome']}")
        print(f"Idade: {cliente['idade']}")
        print(f"Telefone: {cliente['telefone']}")
        print(f"Peso: {cliente['peso']} kg")
        print(f"Altura: {cliente['altura']} m")

def alterar_cliente():

    listar_clientes()

    if len(clientes) == 0:
        return

    id_cliente = int(input("\nDigite o ID do cliente: "))

    for cliente in clientes:

        if cliente["id"] == id_cliente:

            print("\nDigite os novos dados.")

            cliente["nome"] = input("Nome: ")
            cliente["idade"] = int(input("Idade: "))
            cliente["telefone"] = input("Telefone: ")
            cliente["peso"] = float(input("Peso: "))
            cliente["altura"] = float(input("Altura: "))

            salvar_clientes()

            print("\nCliente alterado com sucesso!")

            return

    print("Cliente não encontrado.")

def excluir_cliente():

    listar_clientes()

    if len(clientes) == 0:
        return

    id_cliente = int(input("\nDigite o ID do cliente: "))

    for cliente in clientes:

        if cliente["id"] == id_cliente:

            clientes.remove(cliente)

            salvar_clientes()

            print("Cliente removido com sucesso!")

            return

    print("Cliente não encontrado.")

    
        #MENU CLIENTES
#MENU CLIENTES
def menu_clientes():

    while True:
        print("\n========== CLIENTES ==========")
        print("1 - Cadastrar Cliente")
        print("2 - Listar Clientes")
        print("3 - Alterar Cliente")
        print("4 - Excluir Cliente")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_cliente()

        elif opcao == "2":
            listar_clientes()

        elif opcao == "3":
            alterar_cliente()

        elif opcao == "4":
            excluir_cliente()

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")

    #FUNÇÕES MENU

#FUNÇÕES PLANO
def cadastrar_plano():

    print("\n===== CADASTRO DE PLANO =====")

    nome = input("Nome do plano: ")

    valor = float(input("Valor (R$): "))

    duracao = int(input("Duração (dias): "))

    id_plano = len(planos) + 1

    plano = {
        "id": id_plano,
        "nome": nome,
        "valor": valor,
        "duracao": duracao
    }

    planos.append(plano)

    salvar_planos()

    print("\nPlano cadastrado com sucesso!")

def listar_planos():

    print("\n===== LISTA DE PLANOS =====")

    if len(planos) == 0:
        print("Nenhum plano cadastrado.")
        return

    for plano in planos:

        print("----------------------------")
        print(f"ID: {plano['id']}")
        print(f"Plano: {plano['nome']}")
        print(f"Valor: R$ {plano['valor']:.2f}")
        print(f"Duração: {plano['duracao']} dias")

def alterar_plano():

    listar_planos()

    if len(planos) == 0:
        return

    id_plano = int(input("\nDigite o ID do plano: "))

    for plano in planos:

        if plano["id"] == id_plano:

            print("\nDigite os novos dados.")

            plano["nome"] = input("Nome: ")
            plano["valor"] = float(input("Valor: "))
            plano["duracao"] = int(input("Duração (dias): "))

            salvar_planos()

            print("\nPlano alterado com sucesso!")

            return

    print("Plano não encontrado.")

def excluir_plano():

    listar_planos()

    if len(planos) == 0:
        return

    id_plano = int(input("\nDigite o ID do plano: "))

    for plano in planos:

        if plano["id"] == id_plano:

            planos.remove(plano)

            print("Plano removido com sucesso!")

            salvar_planos()

            return

    print("Plano não encontrado.")

    #MENU PLANOS

#MENU PLANOS
def menu_planos():
    while True:

        print("\n========== PLANOS ==========")
        print("1 - Cadastrar Plano")
        print("2 - Listar Planos")
        print("3 - Alterar Plano")
        print("4 - Excluir Plano")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_plano()

        elif opcao == "2":
            listar_planos()

        elif opcao == "3":
            alterar_plano()

        elif opcao == "4":
            excluir_plano()

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")


    #FUNÇÕES INSTRUTORES

#FUNÇÕES INSTRUTORES
def cadastrar_instrutor():

    print("\n===== CADASTRO DE INSTRUTOR =====")

    nome = input("Nome: ")

    especialidade = input("Especialidade: ")

    id_instrutor = len(instrutores) + 1

    instrutor = {
        "id": id_instrutor,
        "nome": nome,
        "especialidade": especialidade
    }

    instrutores.append(instrutor)

    salvar_instrutores()

    print("\nInstrutor cadastrado com sucesso!")

def listar_instrutores():

    print("\n===== LISTA DE INSTRUTORES =====")

    if len(instrutores) == 0:
        print("Nenhum instrutor cadastrado.")
        return

    for instrutor in instrutores:

        print("----------------------------")
        print(f"ID: {instrutor['id']}")
        print(f"Nome: {instrutor['nome']}")
        print(f"Especialidade: {instrutor['especialidade']}")

def alterar_instrutor():

    listar_instrutores()

    if len(instrutores) == 0:
        return

    id_instrutor = int(input("\nDigite o ID do instrutor: "))

    for instrutor in instrutores:

        if instrutor["id"] == id_instrutor:

            print("\nDigite os novos dados.")

            instrutor["nome"] = input("Nome: ")
            instrutor["especialidade"] = input("Especialidade: ")

            salvar_instrutores()

            print("\nInstrutor alterado com sucesso!")


            return

    print("Instrutor não encontrado.")

def excluir_instrutor():

    listar_instrutores()

    if len(instrutores) == 0:
        return

    id_instrutor = int(input("\nDigite o ID do instrutor: "))

    for instrutor in instrutores:

        if instrutor["id"] == id_instrutor:

            instrutores.remove(instrutor)

            salvar_instrutores()

            print("Instrutor removido com sucesso!")

            return

    print("Instrutor não encontrado.")

#MENU INSTRUTORES
def menu_instrutores():
    while True:

        print("\n========== INSTRUTORES ==========")
        print("1 - Cadastrar Instrutor")
        print("2 - Listar Instrutores")
        print("3 - Alterar Instrutor")
        print("4 - Excluir Instrutor")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_instrutor()

        elif opcao == "2":
            listar_instrutores()

        elif opcao == "3":
            alterar_instrutor()

        elif opcao == "4":
            excluir_instrutor()

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")


#FUNÇÕES MODALIDADES
def cadastrar_modalidade():

    print("\n===== CADASTRO DE MODALIDADE =====")

    if len(instrutores) == 0:
        print("Cadastre um instrutor primeiro.")
        return

    nome = input("Nome da modalidade: ")

    horario = input("Horário (Comercial/Reduzido): ")

    print("\nInstrutores disponíveis:")

    listar_instrutores()

    id_instrutor = int(input("\nDigite o ID do instrutor: "))

    encontrou = False

    for instrutor in instrutores:

        if instrutor["id"] == id_instrutor:
            encontrou = True
            break

    if not encontrou:
        print("Instrutor não encontrado.")
        return

    modalidade = {
        "id": len(modalidades) + 1,
        "nome": nome,
        "horario": horario,
        "instrutor_id": id_instrutor
    }

    modalidades.append(modalidade)

    salvar_modalidades()

    print("\nModalidade cadastrada com sucesso!")

def listar_modalidades():

    print("\n===== LISTA DE MODALIDADES =====")

    if len(modalidades) == 0:
        print("Nenhuma modalidade cadastrada.")
        return

    for modalidade in modalidades:

        nome_instrutor = "Não encontrado"

        for instrutor in instrutores:

            if instrutor["id"] == modalidade["instrutor_id"]:
                nome_instrutor = instrutor["nome"]
                break

        print("----------------------------")
        print(f"ID: {modalidade['id']}")
        print(f"Modalidade: {modalidade['nome']}")
        print(f"Horário: {modalidade['horario']}")
        print(f"Instrutor: {nome_instrutor}")

def alterar_modalidade():

    listar_modalidades()

    if len(modalidades) == 0:
        return

    id_modalidade = int(input("\nDigite o ID da modalidade: "))

    for modalidade in modalidades:

        if modalidade["id"] == id_modalidade:

            modalidade["nome"] = input("Novo nome: ")

            modalidade["horario"] = input("Novo horário: ")

            listar_instrutores()

            modalidade["instrutor_id"] = int(input("Novo ID do instrutor: "))

            salvar_modalidades()

            print("\nModalidade alterada com sucesso!")

            return

    print("Modalidade não encontrada.")

def excluir_modalidade():

    listar_modalidades()

    if len(modalidades) == 0:
        return

    id_modalidade = int(input("\nDigite o ID da modalidade: "))

    for modalidade in modalidades:

        if modalidade["id"] == id_modalidade:

            modalidades.remove(modalidade)

            salvar_modalidades()

            print("Modalidade removida com sucesso!")

            return

    print("Modalidade não encontrada.")

#MENU MODALIDADES
def menu_modalidades():
    while True:

        print("\n========== MODALIDADES ==========")
        print("1 - Cadastrar Modalidade")
        print("2 - Listar Modalidades")
        print("3 - Alterar Modalidade")
        print("4 - Excluir Modalidade")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar_modalidade()

        elif opcao == "2":
            listar_modalidades()

        elif opcao == "3":
            alterar_modalidade()

        elif opcao == "4":
            excluir_modalidade()

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")

#FUNÇÕES MATRICULAS
def realizar_matricula():

    if len(clientes) == 0:
        print("Cadastre um cliente primeiro.")
        return

    if len(planos) == 0:
        print("Cadastre um plano primeiro.")
        return

    if len(modalidades) == 0:
        print("Cadastre uma modalidade primeiro.")
        return

    print("\n===== REALIZAR MATRÍCULA =====")

    print("\nCLIENTES:")
    listar_clientes()

    cliente_id = int(input("\nID do cliente: "))

    print("\nPLANOS:")
    listar_planos()

    plano_id = int(input("\nID do plano: "))

    print("\nMODALIDADES:")
    listar_modalidades()

    modalidades_escolhidas = input("\nDigite os IDs separados por vírgula: ")

    lista_modalidades = []

    for item in modalidades_escolhidas.split(","):
        lista_modalidades.append(int(item))

    valor = 0
    dias = 30

    for plano in planos:

        if plano["id"] == plano_id:

            valor = plano["valor"]
            dias = plano["duracao"]

            break

    valor += len(lista_modalidades) * 20

    for id_modalidade in lista_modalidades:

        for modalidade in modalidades:

            if modalidade["id"] == id_modalidade:

                if modalidade["horario"].lower() == "reduzido":

                    valor -= 10

    hoje = datetime.now()

    vencimento = hoje + timedelta(days=dias)

    matricula = {

        "id": len(matriculas) + 1,

        "cliente_id": cliente_id,

        "plano_id": plano_id,

        "modalidades": lista_modalidades,

        "valor": valor,

        "data_adesao": hoje.strftime("%d/%m/%Y"),

        "vencimento": vencimento.strftime("%d/%m/%Y"),

        "status": "Ativa"

    }

    matriculas.append(matricula)

    salvar_matriculas()

    print("\nMatrícula realizada com sucesso!")

def listar_matriculas():

    print("\n===== MATRÍCULAS =====")

    if len(matriculas) == 0:
        print("Nenhuma matrícula cadastrada.")
        return

    for matricula in matriculas:

        nome_cliente = "Cliente não encontrado"

        nome_plano = "Plano não encontrado"

        for cliente in clientes:

            if cliente["id"] == matricula["cliente_id"]:

                nome_cliente = cliente["nome"]

                break

        for plano in planos:

            if plano["id"] == matricula["plano_id"]:

                nome_plano = plano["nome"]

                break

        print("----------------------------")
        print(f"ID: {matricula['id']}")
        print(f"Cliente: {nome_cliente}")
        print(f"Plano: {nome_plano}")
        print(f"Valor: R$ {matricula['valor']:.2f}")
        print(f"Adesão: {matricula['data_adesao']}")
        print(f"Vencimento: {matricula['vencimento']}")
        print(f"Status: {matricula['status']}")

def renovar_matricula():

    listar_matriculas()

    if len(matriculas) == 0:
        return

    id_matricula = int(input("\nID da matrícula: "))

    for matricula in matriculas:

        if matricula["id"] == id_matricula:

            dias = 30

            for plano in planos:

                if plano["id"] == matricula["plano_id"]:

                    dias = plano["duracao"]

                    break

            novo_vencimento = datetime.now() + timedelta(days=dias)

            matricula["vencimento"] = novo_vencimento.strftime("%d/%m/%Y")

            matricula["status"] = "Ativa"

            salvar_matriculas()

            print("Matrícula renovada!")

            return

    print("Matrícula não encontrada.")

def cancelar_matricula():

    listar_matriculas()

    if len(matriculas) == 0:
        return

    id_matricula = int(input("\nID da matrícula: "))

    for matricula in matriculas:

        if matricula["id"] == id_matricula:

            matricula["status"] = "Cancelada"

            salvar_matriculas()

            print("Matrícula cancelada!")

            return

    print("Matrícula não encontrada.")

#MENU MATRICULAS
def menu_matriculas():

    while True:

        print("\n========== MATRÍCULAS ==========")
        print("1 - Realizar Matrícula")
        print("2 - Listar Matrículas")
        print("3 - Renovar Matrícula")
        print("4 - Cancelar Matrícula")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            realizar_matricula()

        elif opcao == "2":
            listar_matriculas()

        elif opcao == "3":
            renovar_matricula()

        elif opcao == "4":
            cancelar_matricula()

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")

#FUNÇÕES CONTROLE
def registrar_entrada():

    if len(matriculas) == 0:
        print("Nenhuma matrícula cadastrada.")
        return

    print("\n===== REGISTRAR ENTRADA =====")

    listar_matriculas()

    id_matricula = int(input("\nDigite o ID da matrícula: "))

    for matricula in matriculas:

        if matricula["id"] == id_matricula:

            hoje = datetime.now()

            vencimento = datetime.strptime(
                matricula["vencimento"],
                "%d/%m/%Y"
            )

            if hoje > vencimento:

                matricula["status"] = "Inadimplente"

                print("\nACESSO BLOQUEADO!")
                print("Mensalidade vencida.")

            else:

                print("\nACESSO LIBERADO!")

                print(
                    "Entrada registrada em:",
                    hoje.strftime("%d/%m/%Y %H:%M")
                )

            return

    print("Matrícula não encontrada.")

#MENU CONTROLE
def controle_acesso():

    while True:

        print("\n========== CONTROLE DE ACESSO ==========")
        print("1 - Registrar Entrada")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            registrar_entrada()

        elif opcao == "0":
            break

        else:
            print("Opção inválida!")

#FUNÇÕES RELATÓRIOS
def relatorio_ativas():

    print("\n===== MATRÍCULAS ATIVAS =====")

    encontrou = False

    for matricula in matriculas:

        if matricula["status"] == "Ativa":

            encontrou = True

            nome_cliente = "Cliente não encontrado"

            for cliente in clientes:

                if cliente["id"] == matricula["cliente_id"]:

                    nome_cliente = cliente["nome"]
                    break

            print("----------------------------")
            print(f"Cliente: {nome_cliente}")
            print(f"Vencimento: {matricula['vencimento']}")
            print(f"Valor: R$ {matricula['valor']:.2f}")

    if not encontrou:
        print("Nenhuma matrícula ativa encontrada.")

def relatorio_inadimplentes():

    print("\n===== ALUNOS INADIMPLENTES =====")

    encontrou = False

    for matricula in matriculas:

        if matricula["status"] == "Inadimplente":

            encontrou = True

            nome_cliente = "Cliente não encontrado"

            for cliente in clientes:

                if cliente["id"] == matricula["cliente_id"]:

                    nome_cliente = cliente["nome"]
                    break

            print("----------------------------")
            print(f"Cliente: {nome_cliente}")
            print(f"Vencimento: {matricula['vencimento']}")
            print(f"Valor: R$ {matricula['valor']:.2f}")

    if not encontrou:
        print("Nenhum aluno inadimplente.")

#MENU RELATÓRIOS
def relatorios():

    while True:

        print("\n========== RELATÓRIOS ==========")
        print("1 - Matrículas Ativas")
        print("2 - Alunos Inadimplentes")
        print("0 - Voltar")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            relatorio_ativas()

        elif opcao == "2":
            relatorio_inadimplentes()

        elif opcao == "0":
            break

        else:
            print("Opção inválida.")

#PROGRAM. PRINCIPAL

while True:
    #SALVAR DADOS
    carregar_clientes()

    carregar_planos()

    carregar_instrutores()

    carregar_modalidades()

    carregar_matriculas()
    
    #MENU PRINCIPAL
    menu_principal()

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        menu_clientes()

    elif opcao == "2":
        menu_planos()

    elif opcao == "3":
        menu_instrutores()

    elif opcao == "4":
        menu_modalidades()

    elif opcao == "5":
        menu_matriculas()

    elif opcao == "6":
        controle_acesso()

    elif opcao == "7":
        relatorios()

    elif opcao == "0":
        print("Sistema encerrado.")
        break

    else:
        print("Opção inválida!")