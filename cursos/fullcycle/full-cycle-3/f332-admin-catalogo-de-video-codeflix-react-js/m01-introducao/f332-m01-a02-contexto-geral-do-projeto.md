---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Introdução"
aula: 2
titulo: "Contexto geral do projeto"
duracao: "07:03"
status: transcrita
conteudo_id: 9089
video_id: "c05aa55f-498b-4db4-93d9-684e392cd93e"
temas: []
---

# Contexto geral do projeto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Introdução](f332-m01-introducao.md)

← [Introdução](../m01-introducao/f332-m01-a01-introducao.md) · [Contexto do serviço](../m01-introducao/f332-m01-a03-contexto-do-servico.md) →

## Transcrição

**[00:00]** Olá, pessoal. Agora que a gente já se apresentou, vamos aqui entender como é que a nossa aplicação está sendo dividida. Está certo entender quem são os atores aqui no nosso projeto prático e entender o que a gente vai estar fazendo e como é que a gente vai estar dividindo a nossa parte da aplicação. Primeiro, eu queria dar esse panorama geral para que a gente entenda como é que está dividida todas as partes do nosso sistema, já que o nosso sistema está dividido em alguns serviços. Então, vamos dar uma olhadinha aqui. Eu estou usando essa ferramenta que eu gosto muito, que eu recomendo, para criar esses gráficos rapidamente, que é o Skole Draw. É uma ferramenta gratuita que você pode acessar na internet. Então, se você botar lá Skole Draw, ele vai te dar essa interface aqui.

**[00:45]** Isso é legal porque permite a gente prototipar de uma forma rápida e simples os diagramas que a gente vai estar utilizando e também ajuda a gente a entender de forma bem visual como é que as coisas estão divididas. Então, olha só. Nosso projeto aqui conta com três atores, três entidades, e eu queria explicar cada uma delas. A primeira, essa é a mais importante para a gente, vai ser o administrador do catálogo. O que é o administrador do catálogo? Vai ser a pessoa, como se fosse, por exemplo, um funcionário da Netflix, que ele vai estar administrando tudo o que está sendo cadastrado na minha plataforma e essa é a parte do sistema que a gente vai estar trabalhando. Então, por exemplo, imagina só que você foi lá, cadastrou um vídeo, como funcionário, você foi lá, cadastrou o vídeo, cadastrou o elenco, cadastrou a categoria e salvou.

**[01:33]** Esse vai ser o usuário que vai interagir com a aplicação que a gente vai estar criando aqui na parte de front-end. Então, o Single Page Application que a gente vai construir é para esse usuário, que vai estar administrando todo o catálogo de filmes, todas as partes de gênero, de categoria, de elenco, etc. Nós temos também o assinante, que é como se fosse você, um assinante da Netflix. E aí, esse assinante vai interagir com outra parte do sistema, que a gente nem vai entrar muito aqui a fundo, mas que seria a parte do catálogo ali do front-end. Quando você assina uma Netflix, por exemplo, você interage com a aplicação que vai estar listando todos os filmes, que vai estar disponibilizando o filme para você assistir de fato. E esse vai ser o usuário que vai interagir com essa aplicação. Nós temos também o administrador de assinantes, que são as pessoas responsáveis por gerenciar a sua assinatura, ver se está tudo certo.

**[02:25]** Então, esses são basicamente os três atores que nós temos no nosso sistema. E, como o nosso sistema está dividido, a gente tem um módulo aqui, o nosso Key Cloak, que é o nosso módulo responsável por autenticação. Esses dois carinhas vão interagir também com o Key Cloak. Então, por exemplo, toda vez que eles estiverem acessando uma aplicação, seja a nossa parte de administração ou o catálogo de front-end, parte de autenticação, verificar se o usuário está autenticado ou não, o Key Cloak vai ser o responsável por isso. Basicamente, esse front-end aqui vai interagir com a API, com a interface aqui, utilizando o protocolo HTTP, na arquitetura REST, para receber todas aquelas informações do nosso catálogo de filmes. E está interagindo ali com a parte de assinatura também. E a gente aqui tem o Kafka também, ajudando a fazer toda essa parte de comunicação com a nossa API.

**[03:17]** Então, para não entrar muito fora do nosso serviço, eu queria explicar basicamente o que a gente vai estar fazendo. Então, a gente vai estar responsável mais pela parte do administrador, do catálogo de vídeos, está certo? Então, aqui nós teremos a nossa aplicação, que vai ser construída com o React. Então, imagina só que eu vou ter uma página, eu vou ter uma Single Page Application, onde nós vamos poder cadastrar gênero, cadastrar elenco, cadastrar a categoria, cadastrar os vídeos. Não só isso, a gente vai fazer todas as operações. Nós podemos atualizar, nós podemos cadastrar, nós podemos deletar. Nós temos toda essa liberdade aqui. Essa página vai interagir através do protocolo HTTP com o nosso back-end. O nosso back-end vai ser a aplicação responsável por salvar todas essas informações.

**[04:06]** Então, nós vamos comunicar com esse back-end, vamos mandar informações para esse back-end. Esse back-end vai ser o responsável por pegar essas informações, de fato, acessar o banco de dados e fazer as operações que nós estamos passando. Então, nosso front-end só é responsável pela parte de comunicação. A gente vai ter essas entidades representadas no nosso front-end e, a partir daí, utilizando o REST, comunicando via HTTP, nós vamos nos comunicar diretamente com o nosso back-end. E o nosso back-end vai ser o responsável para atualizar o banco de dados. Então, em momento algum, a gente chega a tocar no banco de dados, o que a gente faz é simplesmente utilizar o nosso single-page application para interagir via HTTP com o back-end. Então, aqui também nós temos a parte de autenticação, que é muito importante, pois todas as operações que nós vamos fazer, nós vamos enviar para o nosso back-end, elas têm que ser autenticadas.

**[05:03]** Eu tenho que ter certeza que o usuário, aquele administrador, ele tem permissões para fazer, para efetuar qualquer operação dessas. Então, por isso, nós temos aqui o Key Cloak, que vai ser o responsável por toda a parte de autenticação. Nós vamos nos autenticar nesse serviço, nós vamos receber ali dados de autenticação e a gente vai trafegar esses dados de autenticação aqui nessa comunicação. Então, toda vida que a gente estiver dentro do nosso front-end, enviando um request, por exemplo, para fazer uma deleção, para fazer um cadastro, para fazer uma modificação, o Key Cloak vai ser o responsável por, primeiro, autenticar o usuário, me mandar esses dados de autenticação e esses dados é que eu vou enviar para o meu back-end para dizer, olha, eu sou um usuário autenticado, eu tenho poder, eu tenho permissão para executar essa determinada função e o meu back-end vai responder de acordo.

**[05:50]** Então, se eu tiver autenticado, ele vai, de fato, seguir com a operação, seja ela qual for, seja uma deleção, seja uma adição, qualquer um tipo dessas operações que nós vamos estar aqui criando dentro de cada entidade dessa, dentro de gênero, elenco, categoria e dos nossos vídeos. Ou, se algo der errado, se a minha autenticação expirar, se eu estiver tentando fazer isso com algum usuário que não exista, o nosso back-end vai ser o responsável também por mandar a mensagem, por nos enviar, por nos dizer que, olha, você não tem permissão para fazer essa operação e ele vai me retornar um status code, um código onde eu vou poder, dentro da minha aplicação, tratar isso também. Então, é muito importante que a gente entenda essa comunicação, entenda como essas coisas estão sendo feitas, porque toda a nossa aplicação vai meio que girar em torno disso.

**[06:37]** Vai ser dessa forma que a gente vai criar toda a parte de conexão com a API do nosso back-end e toda a parte de tratamento de erro, que é muito importante. Então, com essa visão mais macro do nosso projeto, eu acho que a gente já está bem pronto, na verdade, agora para ir um pouco mais a fundo e entender o passo a passo que nós temos de fazer para começar aqui com o nosso catálogo, com o nosso admin de vídeos.

---

← [Introdução](../m01-introducao/f332-m01-a01-introducao.md) · [Contexto do serviço](../m01-introducao/f332-m01-a03-contexto-do-servico.md) →
