usuarios = []
produtos = [[1, 'ração', 70, 30], [2, 'coleiras', 15, 25], [3, 'shampoo', 34, 40], [4, 'casinha de bicho', 25, 10]]
serviços = [
    ['banho', 40, [8,12,15]],
    ['tosa', 15, [8,14,17]],
    ['veterinario', 110, [9,15,17]]
]
op = 99

while op != 0:
    print('-----MENU INICIAL-----')
    print('1 - Login Administrador')
    print('2 - Cadastrar Usuário')
    print('3 - Menu do Cliente')
    print('0 - Sair')
    op = int(input('Digite a opção desejada: '))

    if op == 1:
        logado = False
        for i in range(3):
            login = input('Digite seu login: ')
            senha = input('Digite sua senha: ')
            if login == 'iandias@gmail.com' and senha == '24122004':
                print('*****Se você pode sonhar, pode realizar*****')
                logado = True
                admis_op = 99
                while admis_op != 0:
                    print('----Menu do Administrador----')
                    print('1 - Cadastrar produtos')
                    print('2 - Ver clientes cadastrados')
                    print('0 - Sair')
                    admis_op = int(input('Digite a opção desejada: '))

                    if admis_op == 1:
                        produto_cadastrado = len(produtos) + 1
                        nome = input('diga qual é o produto: ')
                        preço = float(input('digite o preço do produto: '))
                        quant = int(input('digite a quantidade de produtos: '))
                        produtos.append([produto_cadastrado, nome, preço, quant])
                        print('Produto cadastrado no sistema')

                    elif admis_op == 2:
                        if len(usuarios) > 0:
                            print(f'Há {len(usuarios)} clientes cadastrados no nosso site')
                            numero = 1
                            for u in usuarios:
                                print(f'{numero} - {u["login"]}')
                                numero += 1
                        else:
                            print('Não houve cadastros até agora.')

                    elif admis_op == 0:
                        print('Voltando para o MENU INICIAL')
                break
            else:
                print('Você é o Adinistrador, não erre a senha, é vergonhoso')

    elif op == 2:
        login = input('Digite seu login: ')
        senha = input('Digite sua senha: ')
        usua_existe = False
        for u in usuarios:
            if u['login'] == login:
                usua_existe = True
                break

        if usua_existe:
            print('Esse cliente já existe, tente novamente mais tarde')
        else:
            if "@" in login:
                if len(senha) >= 6:
                    usuarios.append({'login': login, 'senha': senha})
                else:
                    print('A senha deve ter pelo menos 6 caracteres')
            else:
                print('Login inválido')

    elif op == 3:
        login = input('Digite seu login: ')
        senha = input('Digite sua senha: ')
        limpo = False
        for u in usuarios:
            if u['login'] == login and u['senha'] == senha:
                limpo = True
                print('****Alegria em cada latido e ronronar****')
                break

        if limpo:
            usua_op = 123
            while usua_op != 0:
                print("_____| MENU DO CLIENTE |_____")
                print('1 - Serviços ao cliente')
                print('2 - Produtos para os animais')
                print('0 - Sair')
                usua_op = int(input('Digite a opção desejada: '))

                if usua_op == 1:
                    for s in range(len(serviços)):
                        print('Nome', serviços[s][0])
                        print('Horários')
                        for hora in serviços[s][2]:
                            print(hora, 'horas')
                
                elif usua_op == 2:
                    print('--- Produtos disponíveis ---')
                    for p in produtos:
                       print(f'ID: {p[0]} | Nome: {p[1]} | Preço: R${p[2]} | Quantidade: {p[3]}')
    
                    compra = input('Deseja comprar algum produto? (s/n): ')
                    if compra.lower() == 's':
                        id_prod = int(input('Digite o ID do produto que deseja comprar: '))
                        quant = int(input('Digite a quantidade desejada: '))
                        encontrado = False

                        for p in produtos:
                          if p[0] == id_prod:
                            encontrado = True
                            if quant <= p[3]:
                               p[3] -= quant
                               total = p[2] * quant
                               print(f'Compra realizada! Total: R${total:.2f}')
                               print(f'Quantidade restante de {p[1]}: {p[3]}')
                            else:
                              print('Quantidade indisponível em estoque!')
                            break

                        if not encontrado:
                          print('Produto não encontrado')
                elif usua_op == 0:
                    print('Voltando para o MENU PRINCIPAL')
        else:
            print('Login ou senha incorretos')

   
    elif op == 0:
        print('O amor de um pet não tem preço, mas o cuidado dele tem lugar certo.')
    else:
        print('Tente novamente')
