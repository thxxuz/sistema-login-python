
# Sistema de Login em Python (SQLite)

Este projeto é um sistema simples de cadastro e login utilizando Python e SQLite.

## Funcionalidades
- Cadastro de usuários
- Login de usuários
- Armazenamento em banco de dados SQLite
- Criação automática da tabela caso não exista

## Tecnologias
- Python 3
- SQLite (biblioteca nativa sqlite3)

## Como executar
1. Clone o repositório:
   git clone https://github.com/thxxuz/sistema-login-sqlite

2. Entre na pasta:
   cd sistema-login-sqlite

3. Execute o arquivo principal:
   python main.py

## Estrutura do projeto (exemplo)
main.py        → código principal  
funcoes.py     → funções de login e cadastro  
pessoas.db     → banco de dados (gerado automaticamente)  

## Observações
- A tabela do SQLite é criada automaticamente na primeira execução.
- Caso queira adicionar mais campos, basta alterar o comando CREATE TABLE.

