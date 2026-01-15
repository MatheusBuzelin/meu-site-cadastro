# conexao.py - Vamos testar a conexão
print("🎯 Testando conexão com MySQL...")

try:
    import mysql.connector
    print("✅ mysql.connector importado!")
    
    # Tentar conectar
    conexao = mysql.connector.connect(
        host='localhost',
        user='root',
        password='',  # sem senha
        database='mysql'  # banco que já existe
    )
    
    if conexao.is_connected():
        print("✅ CONECTADO AO MYSQL COM SUCESSO!")
        print("🎉 TUDO FUNCIONANDO PERFEITAMENTE!")
        
        # Fechar conexão
        conexao.close()
        print("🔒 Conexão fechada!")
        
except Exception as erro:
    print(f"❌ DEU ERRO: {erro}")
    print("\n🆘 DICAS PARA RESOLVER:")
    print("1. O XAMPP está aberto?")
    print("2. O MySQL está verde no XAMPP?")
    print("3. Tentou acessar http://localhost/phpmyadmin?")