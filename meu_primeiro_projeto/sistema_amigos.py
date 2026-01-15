# sistema_amigos.py - Sistema principal
import mysql.connector

def conectar():
    return mysql.connector.connect(
        host='localhost',
        user='root',
        password='',
        database='meus_amigos'
    )

def menu():
    print("\n" + "="*40)
    print("📒 SISTEMA DE AMIGOS - FÁCIL")
    print("="*40)
    print("1. 👀 Ver todos os amigos")
    print("2. ➕ Adicionar novo amigo")
    print("3. 🔍 Buscar amigo pelo nome")
    print("4. ❌ Sair")
    print("="*40)

def ver_amigos():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM amigos")
    
    amigos = cursor.fetchall()
    
    print("\n📋 MEUS AMIGOS:")
    print("-"*40)
    
    if not amigos:
        print("😢 Nenhum amigo cadastrado ainda!")
    else:
        for amigo in amigos:
            print(f"👤 {amigo[1]}, {amigo[2]} anos")
            print(f"   📞 {amigo[3]}")
            print("-"*40)
    
    cursor.close()
    conexao.close()

def adicionar_amigo():
    print("\n➕ ADICIONAR NOVO AMIGO")
    nome = input("Nome do amigo: ")
    idade = input("Idade: ")
    telefone = input("Telefone: ")
    
    conexao = conectar()
    cursor = conexao.cursor()
    
    cursor.execute("INSERT INTO amigos (nome, idade, telefone) VALUES (%s, %s, %s)", 
                   (nome, idade, telefone))
    conexao.commit()
    
    print(f"✅ {nome} foi adicionado aos seus amigos!")
    
    cursor.close()
    conexao.close()

def buscar_amigo():
    print("\n🔍 BUSCAR AMIGO")
    nome_busca = input("Digite parte do nome: ")
    
    conexao = conectar()
    cursor = conexao.cursor()
    
    cursor.execute("SELECT * FROM amigos WHERE nome LIKE %s", 
                   (f"%{nome_busca}%",))
    
    amigos = cursor.fetchall()
    
    if not amigos:
        print(f"😢 Nenhum amigo encontrado com '{nome_busca}'")
    else:
        print(f"\n🔎 ENCONTRADO(S):")
        for amigo in amigos:
            print(f"👤 {amigo[1]}, {amigo[2]} anos")
            print(f"   📞 {amigo[3]}")
    
    cursor.close()
    conexao.close()

# PROGRAMA PRINCIPAL
print("🎈 BEM-VINDO AO SISTEMA DE AMIGOS!")
print("Vamos começar...")

while True:
    menu()
    opcao = input("\nEscolha uma opção (1-4): ")
    
    if opcao == '1':
        ver_amigos()
    elif opcao == '2':
        adicionar_amigo()
    elif opcao == '3':
        buscar_amigo()
    elif opcao == '4':
        print("\n👋 Até logo! Obrigado por usar!")
        break
    else:
        print("❌ Opção inválida! Escolha 1, 2, 3 ou 4.")