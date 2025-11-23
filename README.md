# Sistema de Login em Python (SQLite)

Sistema de cadastro e login usando banco de dados **SQLite**.  
Ideal para iniciantes que querem aprender autenticação, hashing de senhas e operações básicas em banco de dados.

---

## Funcionalidades

- Criar conta com nome, e-mail e senha
- Hash seguro de senha usando `hashlib`
- Login verificando dados direto do banco
- Banco de dados criado automaticamente (`pessoas.db`)
- Proteção contra e-mails duplicados (UNIQUE)

---

## Tecnologias utilizadas

- Python 3  
- SQLite (biblioteca `sqlite3`, nativa do Python)  
- Hash SHA-256 (`hashlib`)

---

## Como executar

```bash
git clone https://github.com/thxxuz/sistema-login-python-sqlite
cd sistema-login-python-sqlite
python main.py
```

---

## Estrutura do projeto

```
sistema-login-python-sqlite/
│
├── main.py       -> código principal com cadastro e login
└── pessoas.db    -> banco de dados SQLite gerado automaticamente
```

---

## Resetar o sistema

Se quiser apagar todos os usuários cadastrados, exclua o banco:

```
pessoas.db
```

Ele será recriado automaticamente na próxima execução do sistema.

---

## Observações

Esse projeto é excelente para estudar:

- CRUD com SQLite  
- Uso de `cursor.execute()`  
- Queries com parâmetros (`?`) para evitar SQL Injection  
- Hashing seguro de senhas  
- Estrutura real de sistemas de login  

