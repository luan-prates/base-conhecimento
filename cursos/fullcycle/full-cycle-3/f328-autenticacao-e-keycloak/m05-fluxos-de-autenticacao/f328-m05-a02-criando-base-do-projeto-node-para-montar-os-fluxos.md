---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Fluxos de autenticação"
aula: 2
titulo: "Criando base do projeto Node para montar os fluxos"
duracao: "09:42"
status: transcrita
conteudo_id: 10937
video_id: "15e5c4b8-92cc-48ff-99b4-98eec5f2bb0b"
temas: []
---

# Criando base do projeto Node para montar os fluxos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Fluxos de autenticação](f328-m05-fluxos-de-autenticacao.md)

← [Como vamos estudar os fluxos de autenticação](../m05-fluxos-de-autenticacao/f328-m05-a01-como-vamos-estudar-os-fluxos-de-autenticacao.md) · [Teoria do Authorization Code](../m06-fluxo-de-auth-authorization-code/f328-m06-a01-teoria-do-authorization-code.md) →

## Transcrição

**[00:00]** Salve, beleza? Continuando a nossa saga aqui no KeyCloak. Então, nós vamos gerar aqui uma aplicação Node. Na verdade, vão ser vários pequenos projetos para a gente poder trabalhar com esses fluxos de autenticação. Então, eu já acabei gerando algumas coisas aqui. Na verdade, foi apenas a pasta authentication flow que já vai ficar aí no código fonte. Além do Docker Compose, nós vamos ter o serviço app aí da nossa aplicação com o build apontando para o Dockerfile, expondo a porta 3000 e o volume, pegando tudo que está aqui no nosso projeto, copiando para dentro da pasta app. Então, veja que eu estou colocando o Docker Compose dentro da pasta authentication flow.

**[00:46]** Ele não está ficando junto aqui com o KeyCloak. Inclusive, eu acho que eu posso até fazer uma mudança aqui para ficar mais interessante. Vou criar uma pastinha KeyCloak parando aqui o meu container. Então, eu vou mover esse Docker Compose aqui para dentro e o meu .docker também para cá. Só que eu acho que vou ter que fazer a cópia com o sudo aqui. Vou copiar tudo que está em .docker para keycloak.docker.

**[01:37]** Beleza. Vamos ver se ele copiou aqui bonitinho. Está lá o meu .docker com debedeira. Vai permanecer o meu banco de dados. Eu vou deixar esse aqui por enquanto para ver se eu não cometi nada de errado. Então, vamos só fazer aqui uma execução. Agora eu tenho que entrar dentro de KeyCloak mesmo. Aqui o meu MySQL subiu, com o KeyCloak também subindo. Aqui subindo o Quarkus. Ali que o desenvolvimento está ok.

**[02:23]** Vamos fazer um update aqui. Estamos aqui com o nosso usuário, os realms estão aí. Então, não perdemos nada. Show de bola. Por enquanto eu vou parar aqui o meu KeyCloak. Então, nós temos aqui o meu Docker Compose, separadinho dentro dessa pasta. E o meu Docker Fire. Por isso que eu falei que eu não quero aqui dar dicas para a gente poder montar ambiente de desenvolvimento. Essas dicas estão em outros módulos aqui do curso, inclusive lá no projeto prático. Quero usar o mínimo possível aqui. Então, vou usar uma imagem node19slim, que é baseada no Debian, que é bem pequenininha.

**[03:09]** O diretório de trabalho vai ser o próprio barra-home, barra-node, barra-app, com o usuário node para não ser o root. E a princípio não vamos executar nada, a gente só vai parar o container para ele poder se manter vivo. Contain ao menos f-dev-null. Então, vou fazer o seguinte. Dentro dessa pasta, vou rodar o Docker Compose-D. Não preciso me preocupar aqui para ver os logs. Acredito que vai rodar. Deixa ele criar o container aqui. Inclusive, acho que eu tenho uma outra pasta com o mesmo nome. Ele colocou recreate ali, mas tudo bem. Então, vamos fazer aqui um docker-compose-zap-app-bash.

**[03:54]** A gente tem o bash lá dentro. Então, aqui vão vir as nossas configurações. Eu vou fazer um init-y com npm para criar um package.json. Isso aqui vai ser essencial para que a gente tenha ali todas as nossas bibliotecas. E o typescript, já vou instalá-lo como desenvolvimento com npm. Só ver aqui a versão que ele pegou. Essa aqui é a versão 5. A gente já tem aí a versão 5. E agora, eu quero criar o meu, na verdade, npx-tsc-init. Para ele gerar o test-config.json.

**[04:42]** Se precisar de alguma configuração específica aqui no... Quero usar o test-config.json da maneira que ele vem ao mundo aqui. Com as configurações padrões, etc. Lembrando, eu não quero que você entenda de Node especificamente aqui nesse módulo. Por enquanto, o que a gente pode fazer para melhorar a nossa experiência... Porque a gente vai atualizando as coisas do projeto. Seria interessante que a gente tivesse um Node.mon. Porque ele faz o watchlist dos arquivos. E recarrega o servidor para a gente quando necessário. Mas a gente pode usar outros projetos aí, dependendo se for para front-end. Isso aqui é mais para o back, de modo geral.

**[05:30]** E vamos criar aqui, pelo menos, um projeto express. Para ver se isso tudo está funcionando. Express é um dinossauro e framework web para Node.js. Então, eu vou instalar esse carinha. E aí, eu vou fazer aqui o seguinte. Se é um index.ts, aí aqui em cima. Eu vou importar esse express de express. E aí, eu quero fazer... Pode ser só apenas uma rota. Criar aqui a instância da aplicação express.

**[06:20]** Aí a gente cria... Uma rota do tipo get. Ele vai exigir aqui que eu instale a tipagem do express do TypeScript. Porque ela fica separada do pacote. Senão o VS Code não vai conseguir me dar autocomplete. Agora sim, agora tem o get ali bonitinho. Então, na barra. Quando eu acessar, vem aqui uma arrow function. Recebo a requisição e a resposta. Posso colocar aqui, sei lá, um hi there, tá bom? E o listen na porta 3000. Para ele poder rodar o servidor para mim.

**[07:06]** Listen na porta 3000. Show de bola. Aí agora, a gente pode colocar aqui apenas como uma referência. Um start. Aí eu colocaria assim. O meu node mon. Menos menos exec. Aí eu vou usar aqui para ele poder rodar diretamente com o TypeScript. Para não precisar nem compilar. O testnode sm, que é o tipo de módulo. ECMAScript módulo, que é esse que a gente está usando aqui. Nós não estamos utilizando o require, né? Então, aqui vem aprontando para o index. Ao rodar isso aqui, ele vai obviamente dar erro. Porque eu não tenho o testnode instalado.

**[07:55]** Então, vamos fazer um npm install testnode menos menos save menos dev. Beleza. Aqui, o listen na porta 3000. Se eu abrir esse projeto. Está ali o hi there. Então, pronto. Ok. Então, eu não quero nada sofisticado. Nada demais. Apenas aqui o express quando for necessário. Para poder trabalhar com o node. Lembrando que nós vamos ter um momento depois das linguagens de programação. E até para o caso do próprio node. A gente pode pegar o nest.js da vida. E fazer a comunicação com o QCloak. O capítulo, as aulas aqui.

**[08:40]** Eu quero que você entenda os fundamentos desses fluxos de autenticação. Inclusive, você vai poder pegar esses fundamentos aí. E já fazer a autenticação. Usando a sua própria linguagem de programação. O que esses fluxos de autenticação também não são difíceis de trabalhar. O que acontece muitas vezes. A gente vê se tem alguma lib ali. Do framework, da linguagem de programação. Porque acaba distraindo esse processo. Muitas vezes, porque a gente não conhece os fundamentos também. Maravilha, pessoal. Então, nós temos essa aplicação aqui feita. A gente sempre vai colocando os fluxos de autenticação aqui dentro. E nós já vamos trabalhar com o primeiro fluxo de autenticação. E o segundo fluxo de autenticação na aula seguinte.

**[09:28]** Nós vamos entender como que a gente faz uma autenticação. Para esse tipo de aplicação aqui. Que é uma aplicação que está rodando ali do lado do servidor. Então, vamos seguir na nossa saga. É isso aí. E até a próxima.

---

← [Como vamos estudar os fluxos de autenticação](../m05-fluxos-de-autenticacao/f328-m05-a01-como-vamos-estudar-os-fluxos-de-autenticacao.md) · [Teoria do Authorization Code](../m06-fluxo-de-auth-authorization-code/f328-m06-a01-teoria-do-authorization-code.md) →
