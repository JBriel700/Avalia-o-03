# Catálogo de Componentes

O sistema consiste em uma API desenvolvida com Django para o
cadastro e gerenciamento de componentes de computador.

A interface web utiliza HTML, CSS e JavaScript para consumir
a API, permitindo listar, cadastrar, alterar a disponibilidade
e excluir componentes sem recarregar a página.

## Tecnologias utilizadas

- Python
- Django
- SQLite
- HTML
- CSS
- JavaScript

## Como instalar e executar

Clone o repositório e acesse a pasta do projeto.

Crie o ambiente virtual:

```bash
python -m venv venv
```

Ative o ambiente virtual no Windows:

```bash
venv\Scripts\activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute as migrações:

```bash
python manage.py migrate
```

Inicie o servidor:

```bash
python manage.py runserver
```

Acesse a página inicial:

http://127.0.0.1:8000/

## Admin

Endereço: http://127.0.0.1:8000/admin/

Usuário: admin

Senha: admin123

As credenciais são destinadas exclusivamente a testes locais.

## Banco de dados

O projeto utiliza SQLite. O arquivo db.sqlite3 está incluído
no repositório e contém três componentes cadastrados para teste
e o usuário administrador.

## Rotas da API

| Método | URL | Descrição | Respostas |
|--------|-----|-----------|-----------|
| GET | `/api/componentes/` | Lista os componentes | 200 |
| POST | `/api/componentes/` | Cadastra um componente | 201, 400 |
| GET | `/api/componentes/<id>/` | Busca um componente | 200, 404 |
| PUT | `/api/componentes/<id>/` | Altera um componente | 200, 400, 404 |
| DELETE | `/api/componentes/<id>/` | Exclui um componente | 204, 404 |

## Exemplo de componente em JSON

```json
{
    "nome": "RTX 5070",
    "fabricante": "NVIDIA",
    "categoria": "Placa de Vídeo",
    "preco": "2699.90",
    "disponivel": true
}
```