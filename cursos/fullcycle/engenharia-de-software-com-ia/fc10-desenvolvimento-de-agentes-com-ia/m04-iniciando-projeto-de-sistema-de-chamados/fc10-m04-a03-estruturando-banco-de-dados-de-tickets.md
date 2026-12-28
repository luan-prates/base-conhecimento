---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Iniciando projeto de sistema de chamados"
aula: 3
titulo: "Estruturando banco de dados de tickets"
duracao: "06:33"
status: transcrita
conteudo_id: 18558
video_id: "1c973f35-52b6-42dc-b230-5f45b1de50ca"
temas: []
---

# Estruturando banco de dados de tickets

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Iniciando projeto de sistema de chamados](fc10-m04-iniciando-projeto-de-sistema-de-chamados.md)

← [Criando base do agente de recepção dos tickets](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a02-criando-base-do-agente-de-recepcao-dos-tickets.md) · [Criando tool de registrar o ticket](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a04-criando-tool-de-registrar-o-ticket.md) →

## Transcrição

**[00:00]** Nesta aula, nós vamos estruturar o banco de dados para trabalhar com os tickets. Não vamos usar nada elaborado, vamos continuar trabalhando com o SQLite, como já é uma dependência que já está adicionada aqui, mas como nós já tínhamos adicionado o Postgres também, basta, na verdade, mudar a conexão e levantar o container que está no projeto. Isso vai ser apenas a mudança de um arquivo. Então, nós já temos o SQLAlchemy adicionado. E aqui a pasta do banco de dados. Tem tudo que a gente precisa aqui. Tem a parte de definição da conexão. Então, aqui nós apontamos o banco de dados para dentro da pasta Agents.

**[00:47]** Como nós vamos ter dois agentes utilizando o banco de dados, eu vou salvar na raiz. Não vou salvar dentro do Ticket Receptionist, não. Senão vai ficar ruim. Então temos uma função para iniciar o banco de dados, para poder fechar a conexão. Esse aqui vai acabar criando as tabelas e que fecha a conexão caso seja necessário. Em questão de models, como nós estamos trabalhando com um ORM, eu tenho a categoria do ticket que vai ser um enum que está sincronizado com o que nós temos lá no prompt. Então tem a categoria de billing, bug, feature request, enfim. O ticket status, para que nós saibamos qual é o status dele, se está pendente, se está esperando uma aprovação, se está resolvido, se foi escalado.

**[01:40]** Eu coloquei aqui os status para simbolizar o que nós poderíamos fazer com o ticket. Um modelo de classificação que é idêntico ao que nós definimos lá no agente, mas no agente tem uma diferença. Porque, lembrando que nós... Tendemos a trabalhar com os dados puros aqui. Nós não vamos ficar puxando nenhum objeto complexo por conta da questão de serialização. As coisas são gravadas no banco e também enviadas para LLM, então elas precisam ser serializáveis e deserializáveis facilmente. Mas, na verdade, não temos nada demais, a não ser que o ticket categórico é um enum, então fica fácil para que a gente depois faça verificações, as tal coisa.

**[02:34]** billing ou qualquer coisa assim. Então, esse aqui é o model que vai gerar uma tabela de tickets no banco de dados. A tabela vai ser tickets, como essa variável está definida, tem o id, que eu coloquei um id personalizado, aqui é o tck, mas um id aleatório, utilizando como base o UUID4, não vai ser um UUID4, mas vai apenas utilizar como base. A gente poderia definir qualquer coisa, não é o caso, mas nós vamos ter a relação desse ticket com o usuário, a mensagem do ticket que é string, o status que tem relação ali com o ticket status também, que é o enum. O classification, como nós podemos organizar para não ficar muitos campos, ele vira esse embedded, nós podemos chamar isso aqui de condensador de campos, porque aí eu faço ticket classification quanto qualquer coisa.

**[03:36]** A resposta, que é o resultado final do que nós vamos resolver, é gravada aqui. Se tiver algum erro, nós podemos gravar. E data de atualização e de criação. Ele pega de forma automática. Então, nós temos que preencher esses dados aqui. Na verdade, logo de cara, não tem que preencher a resposta, porque nós não temos erro também. Nós não vamos preencher, vamos mais preencher a classificação e o Customer ID. Também nós temos um repositório para que nós possamos, nós não lidamos ali com o modo diretamente. Então, aqui também eu quero aproveitar o momento para poder falar sobre questão de camadas. Eu não estou aqui preocupado em usar abordagens como Clean Architecture, Domain Design, Application Service.

**[04:30]** Tudo isso cabe junto com os agentes, não tem nenhuma restrição. Claro que você precisa saber o que você está fazendo, saber escolher o que você vai usar nos momentos adequados. A minha ideia aqui de repositório é justamente aquela ideia do repositório da ORM, que nós possamos fazer um CRUD com as operações. Na verdade, um CRUD com os modos. Então, eu posso passar um TicketMode aqui no CreateTicket, ele vai fazer a criação, no modo do SQLAlchemy. Update também e um getTicket. Toda vez usa esse asyncSession e nós temos benefícios de trabalhar com ele. Eu não quero entrar em detalhes de questões de outras libs, a não ser o nosso desenvolvimento com os agentes.

**[05:20]** Nós vamos ter esse repo e vamos chamar essas operações nos momentos adequados. Também temos um reset.py, que vai apagar todas as tabelas do banco de dados e recriá-las quando for necessário. Então, nós podemos chegar aqui e fazer um python db reset, já para poder iniciar, então nós já vamos ter as tabelas criadas aqui. Se precisar apagar, só rodar novamente este comando. Então, o mínimo que a gente precisa, parte de conexão, modelos, repositório e o reset. Poderíamos até colocar seeds, se for necessário. E nós vamos chamar esse DB, não tem nada aqui, complexo, nós vamos chamar esse DB, na verdade dá para chamar o repo diretamente, por exemplo, db.repo, aí dá para fazer o create ticket, enfim.

**[06:23]** Agora, com o nosso banco de dados estruturado, vamos continuar para que a gente possa criar o nosso agente de gerenciamento de tickets, de criação de tickets.

---

← [Criando base do agente de recepção dos tickets](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a02-criando-base-do-agente-de-recepcao-dos-tickets.md) · [Criando tool de registrar o ticket](../m04-iniciando-projeto-de-sistema-de-chamados/fc10-m04-a04-criando-tool-de-registrar-o-ticket.md) →
