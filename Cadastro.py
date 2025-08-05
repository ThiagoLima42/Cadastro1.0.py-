
usuarios = []

def menu():
    
    print("\n--- Sistema de Cadastro ---")
    print("1. Cadastrar novo usuário")
    print("2. Listar usuários cadastrados")
    print("3. Sair")

def cadastrar_usuario():
    
    print("\n--- Novo Cadastro ---")
    nome = input("Digite o nome: ")
    email = input("Digite o e-mail: ")
    
    usuario = {
        "nome": nome,
        "email": email
    }
    
  
    usuarios.append(usuario)
    print("Usuário cadastrado com sucesso!")

def listar_usuarios():
   
    print("\n--- Usuários Cadastrados ---")
    if not usuarios:
        print("Nenhum usuário cadastrado.")
    else:
        for i, usuario in enumerate(usuarios, 1):
            print(f"{i}. Nome: {usuario['nome']} - E-mail: {usuario['email']}")


while True:
    menu()
    opcao = input("Escolha uma opção: ")
    
    if opcao == "1":
        cadastrar_usuario()
    elif opcao == "2":
        listar_usuarios()
    elif opcao == "3":
        print("Saindo do sistema...")
        break
    else:
        print("Opção inválida. Tente novamente.")