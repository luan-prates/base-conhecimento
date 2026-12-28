---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "API GraphQL de Categória"
aula: 4
titulo: "Criando o schema do graphql e o category gateway em memória"
duracao: "12:29"
status: transcrita
conteudo_id: 11056
video_id: "8d23329d-e83b-4af9-b760-fe2a5e3505ed"
temas: []
---

# Criando o schema do graphql e o category gateway em memória

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [API GraphQL de Categória](f334-m05-api-graphql-de-categoria.md)

← [Incluindo a biblioteca do graphql no projeto](../m05-api-graphql-de-categoria/f334-m05-a03-incluindo-a-biblioteca-do-graphql-no-projeto.md) · [Configuração de testes integrados do graphql](../m05-api-graphql-de-categoria/f334-m05-a05-configuracao-de-testes-integrados-do-graphql.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai configurar o nosso esquema do GraphQL e adicionar algumas configurações de resources aqui do nosso querido GraphQL também, já deixar ele meio preparadinho. Então bora lá, como é que a gente define os esquemas aqui no Spring? Vou adicionar uma pasta dentro de resources chamada GraphQL. Aqui a gente vai criar um arquivo chamado esquema.gqrs, de GraphQL Query Language. O que a gente vai fazer aqui? Normalmente a gente cria tudo num lugar só, cria tudo aqui num arquivo só. Só que criar tudo num único arquivo tende a ficar muito grande.

**[01:14]** Então eu vou criar agora aqui, mas também vou ensinar uma outra técnica legal que é bastante utilizada, que é como splitar o nosso GraphQL em vários arquivos. Então vamos fazer primeiro tudo aqui e depois eu já mostro pra vocês como split. Então vamos lá, vamos declarar, lembra que eu falei? A gente precisa declarar o nosso type query, que é o tipo especial onde a gente declara todas as queries aqui dentro. E a gente vai também declarar, por exemplo, o nosso tipo category, que é justamente o do nosso agregado primário. O que o category tem? A gente tem que definir os campos agora. O category tem o id, que é do tipo id! Porque o id sempre é presente, ele não é opcional. E esse id é um tipo do próprio GraphQL. Além disso ele tem name, do tipo string, e ele também sempre tem name, não é opcional. E aí também tem description e esse sim é opcional, então eu não vou declarar como exclamação. A gente vai expor para o cliente um método chamado categories, que retorna uma lista, um array de category. Show de bola?

**[02:50]** E esse array sempre vai existir, o resultado sempre vai existir porque ele vai retornar o array com categorias ou um array vazio. E a gente também espera que esse cara tenha parâmetros, variáveis, para justamente buscar as categorias de uma maneira customizada. Então o que a gente vai passar aqui? Search string igual a um cara vazio. A gente vai passar aqui também page int igual a zero. Então começa com a página zero. Per page dois pontos int igual a dez. Vamos passar aqui também sort do tipo string igual a name.

**[03:46]** E vamos passar aqui direction do tipo string igual a ask. Normalmente é assim que a gente vê. Então vamos lá. Dessa forma ele funciona. Dessa forma a gente já está expondo uma query categories e a gente já está expondo o nosso tipo category aqui. Como que a gente pode fazer para ficar um pouquinho mais separado esses caras por tipo de agregado? Vou ensinar para vocês aqui. A gente vai criar aqui um diretório chamado categories dentro de GraphQL e aqui a gente vai criar o nosso esquema categories.gqls. Agora o que a gente vai fazer? Nada. A gente vai fazer a mesma coisa. A gente não precisa fazer mais nada aqui. A gente já estava declarando aqui dentro do nosso categories. Aqui só uma esquema raiz que a gente precisa mudar.

**[05:04]** A gente não vai declarar mais assim. A gente vai declarar underline dois pontos boolean. E a gente até pode declarar também já, por exemplo, mutation aqui para a gente depois fazer a mesma coisa. Então no esquema raiz, no esquema padrão, a gente só vai declarar esses dois caras. Dentro de cada pastinha vai ter o nome do nosso agregado, aqui dentro de categories, que a gente vai declarar as queries de category e os tipos de category. E poderia ter outros tipos aqui também. E aí o próprio framework, a própria ferramenta, vai fazer o merge de todos os arquivos gqls que a gente tem aqui e expor um único grafo para a gente. Vamos ver na prática como é que está se dando isso aqui. Além disso, a gente nem precisa expor. A gente precisa expor uma configuraçãozinha aqui, que é justamente a configuração que expõe uma UI automática, que ele já vem embedado aqui no nosso framework. Qual que é essa UI? Essa UI é configurada através do Spring, GraphQL, e aí o atributo chamado GraphQL, e um outro que é Enabled. E aí a gente vai usar o interpolation aqui, que é GraphQL.GraphQL

**[06:47]** com UI. Esse cara a gente vai criar, por exemplo, aqui em cima. A gente vai expor ele por padrão como FALSE. Eu sempre gosto de quebrar, dependendo se só tem um cara assim. Por padrão como FALSE, e no ambiente de desenvolvimento a gente vai deixar ele como TRUE. Então essa é a configuração básica que a gente precisa expor aqui para configurar essa UI automática. Agora a gente vai subir a aplicação para ver se está funcionando. Só que para subir a aplicação a gente precisa declarar um gateway. Lembra que deu problema? Então vamos lá, a gente vai criar o pacote category, e a gente já vai criar dentro dele um category em-memory-gateway. E aí esse cara implementa o nosso category gateway aqui. E a gente vai deixar. Vamos já fazer uma implementação em memória aqui.

**[08:03]** Final, que na verdade é ConcurrentReshMap, ele tem o ID e ele tem uma categoria. Então DB. Vamos criar aqui um construtor, ALT, INSERT, construtor. Ele não recebe nada e ele inicializa como um new ConcurrentReshMap. E aqui por exemplo no método save, basicamente retorna a category e a categoria. Beleza. DELETE BY ID, basicamente diz .DB.REMOVE an ID. FIND BY ID OPTIONAL OF nullable diz .DB.GET an ID. E aí o FIND ALL, NEW PAGINATION, basicamente a query, NEW PAGINATION, aqui a gente já tem todos, então PAGE AQUARE.PERPAGE AQUARE.TOTAL, na verdade é do cara, então diz.DB.VALUES

**[09:48]** Vamos colocar esse cara aqui para uma variável, então CTRL, ALT, V, VALUES, então VALUES.SIZE, e aí VALUES, que que é mesmo? E aí o DATA, que ele está esperando uma listagem, então NEW ARRAYLIST, show de bola. E esse aqui é o nosso queridinho FINALVAR. Beleza, então já temos uma implementação em memory aqui, e aí a gente anota com arroba COMPONENT, e aí a gente já consegue subir a nossa aplicação.

**[10:36]** Então vamos subir a nossa aplicação aqui, opa, deu algum probleminha, try to redefine existing, opa, faltou aqui, eu mostrei para vocês como quebrar, faltou EXTEND TYPE QUERY, óbvio né, porque senão eu estaria redefinindo o TYPE QUERY, não é isso que eu quero, eu quero estender o TYPE QUERY e adicionar novo comportamento a ele. Agora, deixa eu trazer aqui para vocês o navegador, para vocês conseguirem enxergar também, que que a gente vai fazer? LOCALHOST 2.8080-API-GRAPHIC-WIKI, e aí a gente vai cair nessa página bonita, aqui, aonde mostra a documentação, ele mostra para mim aqui, por exemplo, todas as queries que eu posso fazer, ele mostra aqui, o cacete, travou, travou.

**[11:41]** Voltar aqui, as mutations, que no caso eu não tenho nenhuma, e os tipos que eu estou declarando, então, vindo para o tipo de categoria, o tipo que a gente declarou aqui. Se eu tentar vir aqui e fazer uma query, lembra, vamos lá, CATEGORIES, aí de INAME, claramente vai dar pau, justamente porque a gente não tem um resolver para ele ainda, a gente ainda não implementou, a gente só está declarando aqui o GraphQL, e deu tudo certo, declaramos nosso esquema, e aí nas próximas aulas a gente vai agora começar a implementar esse cara. Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Incluindo a biblioteca do graphql no projeto](../m05-api-graphql-de-categoria/f334-m05-a03-incluindo-a-biblioteca-do-graphql-no-projeto.md) · [Configuração de testes integrados do graphql](../m05-api-graphql-de-categoria/f334-m05-a05-configuracao-de-testes-integrados-do-graphql.md) →
