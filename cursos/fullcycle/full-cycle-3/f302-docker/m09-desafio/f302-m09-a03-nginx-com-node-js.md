---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Docker"
modulo: "Desafio"
aula: 3
titulo: "Nginx com Node.js"
duracao: ""
status: material
conteudo_id: 6750
video_id: ""
temas: []
---

# Nginx com Node.js

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Docker](../f302-docker.md) › [Desafio](f302-m09-desafio.md)

← [Desafio Go](../m09-desafio/f302-m09-a02-desafio-go.md)

## Conteúdo do material

**Título:** Nginx como Proxy Reverso com Node.js

**Objetivo** Neste desafio, você deve criar uma aplicação utilizando **Docker** que simule um ambiente real de desenvolvimento. O objetivo principal é configurar o **Nginx** para atuar como um Proxy Reverso, recebendo as requisições e encaminhando-as para uma aplicação **Node.js**, que por sua vez fará a persistência de dados em um banco **MySQL**.

**Tecnologias Obrigatórias**

- 

  **Linguagem:** Node.js (JavaScript)
- 

  **Servidor Web/Proxy:** Nginx
- 

  **Banco de Dados:** MySQL
- 

  **Orquestração:** Docker & Docker Compose

##### **Requisitos e Comportamento**

###### **Fluxo da Aplicação:**

- O usuário acessa o Nginx (na porta 8080).
- O Nginx, atuando como Proxy Reverso, encaminha a chamada para a aplicação Node.js.
- A aplicação Node.js conecta-se ao banco de dados MySQL.

######  

###### **Regras de Negócio:**

- Sempre que o usuário acessar o Nginx, a aplicação Node.js deve **inserir um registro** (um nome qualquer) na tabela people do banco de dados.
- A resposta da aplicação deve devolver uma página HTML contendo:

1. 

  O título: <h1>Full Cycle Rocks!</h1>
2. 

  A lista de nomes já cadastrados no banco de dados.

###### **Ambiente Docker:**

- 

  A aplicação deve subir e funcionar com um único comando: docker compose up (ou docker-compose up -d).
- 

  Não deve ser necessário rodar scripts manuais de instalação de dependências (ex: npm install) ou de criação de tabelas no banco fora do Docker.
- 

  **Volume:** É obrigatório o uso de volumes para a aplicação Node.js, garantindo que o ambiente de desenvolvimento esteja mapeado corretamente.

**Exemplo de Retorno (Browser)** Ao acessar http://localhost:8080, a tela deve exibir:

HTML

<h1>Full Cycle Rocks!</h1>

 

- Wescley

- Luiz

- (Outros nomes cadastrados...)

 

**Estrutura Obrigatória do Projeto** O projeto deve seguir a estrutura de pastas abaixo:

Plaintext

├── docker-compose.yml # Orquestração dos containers

├── node/

│ ├── index.js # Aplicação Node.js

│ ├── Dockerfile # Imagem da aplicação

│ └── package.json # Dependências

├── nginx/

│ ├── nginx.conf # Configuração do Proxy Reverso

│ └── Dockerfile # (Opcional, caso personalize a imagem)

└── README.md # Instruções de execução

 

**Ordem de Execução:** O avaliador deve ser capaz de rodar o projeto executando apenas o comando ‘docker compose up’ e tudo deverá estar funcionando sem a necessidade de executar nenhum comando adicional.

 

Após o comando, a aplicação deve estar disponível em: http://localhost:8080.

**Entregável**

1. 

  Link para o repositório público no GitHub (ou GitLab/Bitbucket).
2. 

  O repositório deve conter o README.md com as instruções.
3. 

  Todo o código deve estar na branch main.

---

← [Desafio Go](../m09-desafio/f302-m09-a02-desafio-go.md)
