"""
app.py - Sistema Web de Cadastro
Professor: Vou explicar linha por linha!
"""

# ====== PARTE 1: IMPORTAR AS BIBLIOTECAS ======
from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
from mysql.connector import Error

"""
EXPLICAÇÃO:
- Flask: Nosso "mago" que cria o site
- render_template: Para mostrar páginas HTML
- request: Para receber dados dos formulários
- redirect/url_for: Para mudar de página
- flash: Para mostrar mensagens
- mysql.connector: Para conversar com o MySQL
"""

# ====== PARTE 2: CRIAR O APLICATIVO FLASK ======
app = Flask(__name__)
app.secret_key = 'minha_chave_secreta_123'  # Para mensagens funcionarem

"""
EXPLICAÇÃO:
app = Flask(__name__) -> Criamos o "aplicativo Flask"
secret_key -> É como uma senha para o site funcionar direito
"""

# ====== PARTE 3: CONEXÃO COM O BANCO DE DADOS ======
def conectar_banco():
    """Função para conectar ao MySQL"""
    try:
        conexao = mysql.connector.connect(
            host='localhost',
            user='root',      # Seu usuário do MySQL
            password='',      # Sua senha (deixe vazio se não tiver)
            database='cadastro_web'  # Nome do nosso banco
        )
        return conexao
    except Error as e:
        print(f"❌ Erro ao conectar: {e}")
        return None

"""
EXPLICAÇÃO:
Esta função é como um "telefone" que liga para o MySQL
host='localhost' -> O MySQL está neste computador
user='root' -> Usuário padrão
password='' -> Sem senha (se tiver, coloque aqui)
"""

# ====== PARTE 4: CRIAR BANCO DE DADOS ======
def criar_banco():
    """Criar banco e tabela se não existirem"""
    # Primeiro, conectar sem escolher banco
    conexao = mysql.connector.connect(
        host='localhost',
        user='root',
        password=''
    )
    
    cursor = conexao.cursor()
    
    # Criar banco de dados
    cursor.execute("CREATE DATABASE IF NOT EXISTS cadastro_web")
    print("✅ Banco 'cadastro_web' criado/verificado!")
    
    # Usar o banco
    cursor.execute("USE cadastro_web")
    
    # Criar tabela de pessoas
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS pessoas (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nome VARCHAR(100) NOT NULL,
            email VARCHAR(100) UNIQUE,
            telefone VARCHAR(20),
            cidade VARCHAR(50),
            data_cadastro TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    print("✅ Tabela 'pessoas' criada/verificada!")
    
    conexao.commit()
    cursor.close()
    conexao.close()

"""
EXPLICAÇÃO:
AUTO_INCREMENT -> O MySQL cria IDs automaticamente (1, 2, 3...)
PRIMARY KEY -> Identificador único de cada pessoa
VARCHAR(100) -> Texto com até 100 letras
TIMESTAMP -> Data/hora automática
"""

# ====== PARTE 5: ROTAS DO SITE ======
# Rota 1: Página Inicial
@app.route('/')
def index():
    """Mostrar todas as pessoas cadastradas"""
    conexao = conectar_banco()
    
    if conexao:
        cursor = conexao.cursor()
        cursor.execute("SELECT * FROM pessoas ORDER BY nome")
        pessoas = cursor.fetchall()  # Pega todos os resultados
        
        cursor.close()
        conexao.close()
        
        return render_template('index.html', pessoas=pessoas)
    else:
        flash('Erro ao conectar ao banco de dados!', 'erro')
        return render_template('index.html', pessoas=[])

"""
EXPLICAÇÃO:
@app.route('/') -> Quando alguém visitar "http://localhost:5000/"
def index() -> Nome da função que será executada
cursor.fetchall() -> Pega TODOS os resultados da consulta
render_template() -> Mostra a página HTML com os dados
"""

# Rota 2: Página de Cadastro (GET = ver formulário)
@app.route('/cadastrar', methods=['GET'])
def mostrar_formulario():
    """Mostrar formulário de cadastro"""
    return render_template('cadastrar.html')

"""
EXPLICAÇÃO:
methods=['GET'] -> Quando você VISITA a página
Apenas mostra o formulário vazio
"""

# Rota 3: Processar Cadastro (POST = enviar dados)
@app.route('/cadastrar', methods=['POST'])
def cadastrar():
    """Receber dados do formulário e salvar"""
    # Pegar dados do formulário
    nome = request.form['nome']
    email = request.form['email']
    telefone = request.form['telefone']
    cidade = request.form['cidade']
    
    conexao = conectar_banco()
    
    if conexao:
        try:
            cursor = conexao.cursor()
            
            # Inserir no banco
            sql = """
                INSERT INTO pessoas (nome, email, telefone, cidade) 
                VALUES (%s, %s, %s, %s)
            """
            valores = (nome, email, telefone, cidade)
            
            cursor.execute(sql, valores)
            conexao.commit()
            
            cursor.close()
            conexao.close()
            
            flash(f'{nome} foi cadastrado(a) com sucesso!', 'sucesso')
            return redirect(url_for('index'))
            
        except Error as e:
            flash(f'Erro ao cadastrar: {e}', 'erro')
            return redirect(url_for('mostrar_formulario'))
    
    return redirect(url_for('index'))

"""
EXPLICAÇÃO:
methods=['POST'] -> Quando você ENVIA o formulário
request.form['nome'] -> Pega o campo "nome" do formulário
%s -> Placeholders (lugares para colocar os valores)
flash() -> Mostra mensagem temporária
redirect() -> Manda o usuário para outra página
"""

# Rota 4: Página de Edição
@app.route('/editar/<int:id>', methods=['GET'])
def editar(id):
    """Mostrar formulário com dados da pessoa"""
    conexao = conectar_banco()
    
    if conexao:
        cursor = conexao.cursor()
        cursor.execute("SELECT * FROM pessoas WHERE id = %s", (id,))
        pessoa = cursor.fetchone()  # Pega apenas UM resultado
        
        cursor.close()
        conexao.close()
        
        if pessoa:
            return render_template('editar.html', pessoa=pessoa)
    
    flash('Pessoa não encontrada!', 'erro')
    return redirect(url_for('index'))

# Rota 5: Atualizar Dados
@app.route('/editar/<int:id>', methods=['POST'])
def atualizar(id):
    """Atualizar dados da pessoa"""
    nome = request.form['nome']
    email = request.form['email']
    telefone = request.form['telefone']
    cidade = request.form['cidade']
    
    conexao = conectar_banco()
    
    if conexao:
        cursor = conexao.cursor()
        
        sql = """
            UPDATE pessoas 
            SET nome = %s, email = %s, telefone = %s, cidade = %s
            WHERE id = %s
        """
        valores = (nome, email, telefone, cidade, id)
        
        cursor.execute(sql, valores)
        conexao.commit()
        
        cursor.close()
        conexao.close()
        
        flash(f'{nome} foi atualizado(a) com sucesso!', 'sucesso')
    
    return redirect(url_for('index'))

# Rota 6: Excluir Pessoa
@app.route('/excluir/<int:id>')
def excluir(id):
    """Excluir pessoa do banco"""
    conexao = conectar_banco()
    
    if conexao:
        cursor = conexao.cursor()
        
        # Primeiro, pegar o nome para a mensagem
        cursor.execute("SELECT nome FROM pessoas WHERE id = %s", (id,))
        resultado = cursor.fetchone()
        
        if resultado:
            nome_pessoa = resultado[0]
            
            # Agora excluir
            cursor.execute("DELETE FROM pessoas WHERE id = %s", (id,))
            conexao.commit()
            
            flash(f'{nome_pessoa} foi excluído(a) do sistema!', 'sucesso')
        
        cursor.close()
        conexao.close()
    
    return redirect(url_for('index'))

"""
EXPLICAÇÃO:
<int:id> -> Pega o número da URL (ex: /editar/5)
DELETE -> Comando SQL para remover
WHERE id = %s -> Só exclui a pessoa com esse ID
"""

# ====== PARTE 6: ARQUIVOS HTML QUE FALTAM ======
# Precisamos criar mais um arquivo HTML...

# ====== PARTE 7: INICIAR O SITE ======
if __name__ == '__main__':
    print("🚀 Iniciando sistema de cadastro web...")
    
    # Criar banco de dados
    criar_banco()
    
    # Adicionar algumas pessoas de exemplo
    conexao = conectar_banco()
    if conexao:
        cursor = conexao.cursor()
        
        # Verificar se já tem pessoas
        cursor.execute("SELECT COUNT(*) FROM pessoas")
        total = cursor.fetchone()[0]
        
        if total == 0:
            exemplos = [
                ('Ana Silva', 'ana@email.com', '(11) 9999-8888', 'São Paulo'),
                ('Carlos Santos', 'carlos@email.com', '(21) 8888-7777', 'Rio de Janeiro'),
                ('Mariana Oliveira', 'mariana@email.com', '(31) 7777-6666', 'Belo Horizonte')
            ]
            
            cursor.executemany("""
                INSERT INTO pessoas (nome, email, telefone, cidade) 
                VALUES (%s, %s, %s, %s)
            """, exemplos)
            
            conexao.commit()
            print("✅ 3 pessoas de exemplo adicionadas!")
        
        cursor.close()
        conexao.close()
    
    # Iniciar o site
    print("🌐 Site rodando em: http://localhost:5000")
    print("📝 Acesse no navegador!")
    print("🛑 Para parar: Ctrl+C no terminal")
    
    app.run(debug=True, port=5000)