# banco.py - Criar nosso banco de dados
import mysql.connector

print("🛠️ Criando banco de dados...")

# Conectar sem especificar banco
conexao = mysql.connector.connect(
    host='localhost',
    user='root',
    password=''
)

cursor = conexao.cursor()

# Criar banco de dados
cursor.execute("CREATE DATABASE IF NOT EXISTS meus_amigos")
print("✅ Banco 'meus_amigos' criado!")

# Usar o banco
cursor.execute("USE meus_amigos")

# Criar tabela de amigos
cursor.execute('''
CREATE TABLE IF NOT EXISTS amigos (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(100),
    idade INT,
    telefone VARCHAR(20)
)
''')
print("✅ Tabela 'amigos' criada!")

# Adicionar alguns amigos de exemplo
amigos_exemplo = [
    ('João Silva', 25, '(11) 9999-8888'),
    ('Maria Santos', 30, '(21) 8888-7777'),
    ('Pedro Oliveira', 22, '(31) 7777-6666')
]

cursor.executemany("INSERT INTO amigos (nome, idade, telefone) VALUES (%s, %s, %s)", amigos_exemplo)
conexao.commit()

print("✅ 3 amigos adicionados como exemplo!")
print("🎉 Banco de dados pronto para usar!")

cursor.close()
conexao.close()