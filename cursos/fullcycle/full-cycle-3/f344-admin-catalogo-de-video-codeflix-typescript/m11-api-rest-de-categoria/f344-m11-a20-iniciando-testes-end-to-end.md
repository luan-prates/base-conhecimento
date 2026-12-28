---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 20
titulo: "Iniciando testes end to end"
duracao: "12:35"
status: transcrita
conteudo_id: 11760
video_id: "98fbbfab-7639-459c-8e91-d9a981e78caf"
temas: []
---

# Iniciando testes end to end

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Sobre end to end no Nest.js](../m11-api-rest-de-categoria/f344-m11-a19-sobre-end-to-end-no-nest-js.md) · [Criando helper de teste para iniciar um app Nest](../m11-api-rest-de-categoria/f344-m11-a21-criando-helper-de-teste-para-iniciar-um-app-nest.md) →

## Transcrição

**[00:00]** Salve, guys. Beleza? Continuando a nossa saga aqui no nosso CodeFlix, o nosso admin do catálogo, nós vamos criar o nosso primeiro end-to-end aqui nessa aula. A gente vai começar pelo mais óbvio, que é a criação de categoria. E vai ser interessante criar esse end-to-end uma vez que a gente tem o conceito de fixture, porque nós já temos os dados de entrada e as expectativas prontas que foram usados lá no teste de integração. Então, meio que a gente já feriu o que está ok, nós vamos usar a mesma fixture lá, fazendo com que o nosso teste fique bem pequeno. Então, a construção desse teste, inclusive, vai ser bem interessante. Então, bora trabalhar com isso aqui.

**[00:46]** A gente vai criar uma pastinha, então, categories, para poder simbolizar para o teste de end-to-end. Ele está muito ligado aqui às rotas. E aí, dentro dele, a gente cria o create-category-e2e-expect.ts. E aí, eu posso usar isso aqui como referência, e a gente faz as mudanças correspondentes. Então, o describe, eu vou colocar categories-controller, que é o nome lá, oficial do nosso controller. E aí, a gente vai repetir esse nome para todos os outros tipos de... Estou pegando ali a categoria, estou fazendo a atualização. E eu quero fazer mais um describe, que vai ser o barra-categories-ocean.

**[01:39]** Vou deixar dessa forma aqui. E também, depois, se a gente quiser testar ali no terminal, passando o describe, fica fácil também. Então, o que vai mudar em relação aos outros testes é que a gente vai mudar aqui o verbo. Ou, às vezes, pode colocar um parâmetro ali, só para poder separar, por exemplo, um get do outro, enfim. Beleza. Aí, vamos comentar essa partezinha daqui. O primeiro teste que eu quero fazer... Vamos fazer o teste primeiro de criação. Vai ter os testes em relação às invalidações, mas a gente já viu ali como funciona a questão das fixtures, então, vai ser mais fácil.

**[02:32]** A gente pode colocar aqui em cima... Neste application que nós vamos precisar. E aí, vou copiar essa parte aqui. Ela pode ficar aqui em cima. A gente vai mudando o teste conforme for necessário. Então, aqui ele vai iniciar a aplicação, tem a aplicação disponível, beleza. Aí, aqui, para a gente poder fazer a nossa brincadeira, nós vamos trabalhar mais uma vez com o teste it. Então, a primeira coisa que eu vou pegar vai ser o meu arrange. Pegando lá da nossa fixture, eu quero pegar a arrange for create.

**[03:25]** Então, nós vamos ter o primeiro teste. Inclusive, vou até copiar o que a gente tem lá da integração, categories. Aqui na criação, nós temos esse cenário aqui. Inclusive, vou copiar o teste inteiro, acho que ele termina aqui. Então, copiei ele para cá, que aí vai ser a mesma coisa. Aí, vamos pensar aqui no caso da lógica do teste. Eu não preciso do controla, porque a gente vai fazer uma chamada com a rota, e a gente vai fazer uma chamada com a rota, mas eu vou precisar do repositório, da instância do repositório.

**[04:14]** A instância do repositório, a gente pode pegar ela... Posso colocar uma variável assim. CategoryRepo, que vai ser do tipo iCategoryRepository, para a gente poder trabalhar com a interface. Aí, aqui, eu posso fazer quase isso aqui que ele está pedindo, mas eu posso pegar do próprio app. Aí, aqui, nós vamos pegar, agora que eu criei um provider, por isso que o provider vai ser bom, categoryProvidersRepository, categoryRepositoryProvide. Vamos ter que ficar lembrando exatamente o nome disso. Então, aqui o repositório, eu já tenho.

**[05:03]** Então, aqui, para a gente poder começar o nosso teste, nós vamos passar uma request do super teste, que já está importada ali em cima com o app GetHttpServer. E aí, eu quero fazer um post para a barra Categories, enviando os dados do meu sender, a gente vai ter aqui a sequência de dados, para enviar justamente o nome, o nome com a descrição, o nome com o executivo e tal. A gente espera que seja 1.2.0.1. Coloco o status code aqui logo de cara. Mas, aqui, eu poderia até passar um outro aspect para poder avaliar o retorno.

**[05:53]** Então, aqui, eu vou colocar o retorno de 1.2.0.1. Mas, eu posso separar também a avaliação desse retorno, mais para baixo, para poder ficar um pouco melhor. Então, consigo pegar a resposta HTTP que foi retornada. Vamos deixar isso aqui comentado. Vamos ver o que vai rolar aqui. Primeiro, com o console.log, depois a gente faz a sessão devida. Eu coloquei o repositório que precisava, a princípio. Deixa eu cancelar isso aqui e rodar de novo. Vamos ver. Ele deu um erro aqui em relação ao import do appmod, porque o appmod está errado também.

**[06:50]** E tem que voltar mais um diretório. Beleza. Eu tenho que tirar esse teste aqui. Deixa eu matar esse cara. Vai ter somente o nosso teste agora. Então, aqui nós temos uma instância que foi retornada em que nós temos a resposta HTTP. Então, olha que legal. Ele criou ali um endereço com a barra categoria e fez a chamada. E a gente tem um monte de coisas. Se ele desse um erro aqui no 201, a gente já viu que deu certo, porque ele nem mostraria esse console.log.

**[07:39]** Então, isso aqui, essa linha já passou. A gente tem certeza do que está acontecendo. Então, a primeira coisa que eu quero avaliar, a gente não tem aquele data envolvendo as categorias. Então, eu vou pegar as keys em response da nossa fixture. Eu já tenho isso lá. É assim que chama. Eu coloquei como variável. Então, eu quero avaliar se eu tenho um data que eu quero pegar o object keys de Boring para ver se a gente tem no final das contas um data no primeiro nível.

**[08:37]** Isso aqui já seria um bom teste para poder fazer. Inclusive, aqui está faltando uma coisa que eu esqueci, por isso que eu vi que ele colocou aquele teste lá, que eu esqueci do await ali. Vai ter uma promessa envolvendo. Aqui é porque a resposta também é muito grande, então a gente não consegue ver tudo aqui por conta do terminal. Então, aqui já deu certo, ou pelo menos eu imagino que deveria ter dado. Olha só a primeira questão que a gente tem aqui. Eu estou tentando avaliar se eu tenho data no primeiro nível. Ele falou, olha, não. No primeiro nível você tem id, nome, descrição, isActive e createdAt.

**[09:28]** Por quê? Mesmo levantando com o appModule aqui, eu não tenho nada. Então, eu não tenho nada. Mesmo levantando com o appModule aqui, eu não tenho aquela execução do bootstrap do meu nest. Então, essa partezinha não foi executada. A gente, na verdade, não precisaria executar tudo, mas eu não tenho lá o globalPipe, interceptor, inclusive, eu dupliquei interceptor, eu nem tinha visto aqui. Eu já vou fazer essa correção para poder ficar apenas uma linha. Eu não tenho essa execução aqui. Então, o que eu quero fazer? A gente vai habilitando aqui conforme a necessidade. Eu vou habilitar um globalConfig.ts porque aí eu posso criar...

**[10:22]** Inclusive, deixa eu já mostrar isso aqui para até ficar um pouco mais rápido aqui. A gente vai criar uma função que é para aplicar a configuração global. Eu passo a aplicação do nest. Então, eu coloco lá o ValidationPipe, o que a gente já tem de interceptor e os filtros também. Esse aqui a gente não tem ainda no momento. Esse aqui também não. Deixa eu tirar todos o que a gente importa da forma certinha aqui. Esse aqui vai ser o EntityValidationErrorFilter e esse filter aqui também. Agora que eu tenho isso aqui, eu posso chegar no meu teste e nós vamos aplicar essa configuração.

**[11:08]** Ela tem que ser antes de a gente fazer o init, antes de ele rodar os eventos. Pronto. Então, aqui ele já vai aplicar interceptor e tal. Aí o que eu posso fazer de mudança aqui também, para ficar até pequeno esse arquivo, eu faço um ApplyGlobalConfig passando o app. Então, agora o que vai ficar aumentando, vai ficar mudando ali, vai ser o nosso arquivo do GlobalConfig. Beleza. Tira essa partezinha aqui também. Foi de bola. Agora passou. Já está bom para a gente poder ter essa primeira experiência aqui, que é baseado no que a nossa aplicação já tinha.

**[12:01]** Não era tão simples assim fazer o end-to-end. Nós tivemos que fazer uma adaptação. Senão a gente não conseguiria ver ali o uso dos globais interceptos, filtros e outras coisas também. A gente termina esse teste aqui depois. Inclusive, dá para a gente poder organizar, nós vamos criar um helper para poder melhorar essa partezinha aqui também. A gente já viu aqui como é a dinâmica dos testes. Então, vamos evoluindo isso aí. E até a próxima.

---

← [Sobre end to end no Nest.js](../m11-api-rest-de-categoria/f344-m11-a19-sobre-end-to-end-no-nest-js.md) · [Criando helper de teste para iniciar um app Nest](../m11-api-rest-de-categoria/f344-m11-a21-criando-helper-de-teste-para-iniciar-um-app-nest.md) →
