---
tipo: material
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "REST"
aula: 3
titulo: "Ambiente para executar o Laminas API Tools"
duracao: ""
status: material
conteudo_id: 7231
video_id: ""
temas: []
---

# Ambiente para executar o Laminas API Tools

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [REST](f316-m03-rest.md)

← [Method e Content Negotiation](../m03-rest/f316-m03-a02-method-e-content-negotiation.md) · [Instalando Laminas API Tools](../m03-rest/f316-m03-a04-instalando-laminas-api-tools.md) →

## Conteúdo

Olá pessoal, tudo bem?

Para facilitar a execução do API Tools com Docker, criamos um esqueleto da aplicação já com Docker para facilitar os testes.

O projeto está em: [https://github.com/codeedu/api-tools-skeleton](https://github.com/codeedu/api-tools-skeleton).

Clone o projeto e execute o seguinte comando:

- docker compose up

Agora basta testar no browser http://localhost:8080

 ---

Partindo do princípio que estamos trabalhando com o nível 3 de maturidade do REST, vamos mostrar um exemplo simulando essa comunicação.

Após rodarmos o container (docker compose up ou Dev Container) vamos criar um arquivo do sqlite para criarmos o banco de dados do exemplo.

Rode o comando: touch test.sqlite, veja que foi criado um arquivo na raiz do projeto com o nome test.sqlite.

Após isso vamos entrar dentro do sqlite com o comando: sqlite3 test.sqlite.

Se rodarmos o comando .tables veremos que não existem tabelas, por isso vamos criar a tabela que será usada no exemplo a seguir.

Dentro deste terminal do sqlite vamos executar o comando: create table users(id int, name varchar(255), email varchar(255));

Então quando rodarmos .tables veremos a tabela criada dentro do sqlite.

Acessando a rota: localhost:8080 podemos seguir com o exemplo na aula abaixo.

É isso aí pessoal, até a próxima!

---

← [Method e Content Negotiation](../m03-rest/f316-m03-a02-method-e-content-negotiation.md) · [Instalando Laminas API Tools](../m03-rest/f316-m03-a04-instalando-laminas-api-tools.md) →
