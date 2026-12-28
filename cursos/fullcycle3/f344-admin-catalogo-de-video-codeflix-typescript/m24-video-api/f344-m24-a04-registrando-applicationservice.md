---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - API"
aula: 4
titulo: "Registrando ApplicationService"
duracao: "08:55"
status: transcrita
conteudo_id: 12162
video_id: "175e8a81-b2c1-4666-a33e-ae212a62faea"
temas: []
---

# Registrando ApplicationService

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - API](f344-m24-video-api.md)

← [Registro provisório do DomainEventMediator](../m24-video-api/f344-m24-a03-registro-provisorio-do-domaineventmediator.md) · [Acertando todas migrations do projeto](../m24-video-api/f344-m24-a05-acertando-todas-migrations-do-projeto.md) →

## Transcrição

**[00:00]** Salve, nerds. Beleza? Continuando a nossa saga aqui no nosso CodeSix, nosso time do catálogo. Agora nós vamos registrar o App Service, aquela camada que nós criamos lá na camada de serviços para poder gerenciar o Event of the Year, que é os eventos de domínio, ele propaga todos esses caras. A gente já viu isso aí nas aulas anteriores. Então, bora aqui para o VS Code, que o objetivo dele vai ser o mesmo que do Storage e do Domain Event Mediator. Nós vamos registrá-lo no Shared Module, porque eu não tenho nenhum outro módulo para poder criar também. Aí a gente tem que tomar o termômetro. Muitas vezes, se eu ficar criando aqui 531 mil módulos também, a minha aplicação vai se tornando burocrática para poder se manter.

**[00:45]** Então, use bom senso para isso. Então, aqui o App Service, como ele não tem uma interface, a gente vai registrar o próprio nome da classe também, porque lá no VideosProvider, nós estamos utilizando esse nome como dependência aqui. Então, fica até mais fácil nesse caso, já que eu tenho a classe. Então, nós vamos ter a Factory, que vai ser a Arrow Function, e a gente vai precisar aqui de duas coisas. A primeira coisa é o Event of Work. A segunda, o próprio Domain Event Manager que está aqui em cima. Ou melhor, eu estou chamando ele de Manager, é o Domain Event Mediator.

**[01:33]** Vamos declarar aqui, então, em Inject. Eu tenho a minha interface aqui e a minha classe. Agora, eu retorno um new App, agora eu retorno um new App, Application Service, com as duas dependências. Está tudo certinho aqui, porque as tipagens não foram demonstradas aqui como erro. Então, maravilha. Agora, um detalhe desse cara, que nós precisamos tomar o devido cuidado, porque quando eu estou falando de Unit of Work, nós estamos falando de uma unidade de trabalho que vai ser específica para aquela requisição.

**[02:26]** A gente já fez isso lá no Database Module, registrando o Unit of Work com o Scope Request. Então, eu tenho que criar o Unit of Work para cada requisição que está chegando. A mesma coisa vale para... o Application Service. Por quê? Porque eu tenho que criar uma instância ali que vai ser usada naquele caso de uso e que vai coordenar os ouvintes, fazendo com que silencie os eventos e controle a transação isolado das outras.

**[03:13]** Então, ele tem que ser criado por requisição. Então, tem que ter o Scope Request. Ele não pode ser totalmente Shared. Aqui o Domain Event Mediator é totalmente Shared. Ok. Vou registrar ali os ouvintes. Na verdade, os ouvintes nem registrados nele. Ele só vai propagar, emitir os eventos e os ouvintes vão ouvir. Na verdade, o que é registrado é aqui. Né? Vamos rodar, então, novamente aqui a aplicação, apesar que já deu certo ali, mas deu certo nada. Eu tenho que... Declarei isso aqui certo? Coloquei Unit of Work só agora que eu vi.

**[04:04]** Então, vamos declarar ele dessa forma aqui. Deu certo. Achei que eu tinha errado alguma coisa ali de módulo e tal. Era só o nome mesmo. Não lembrava que eu tinha declarado ele dessa forma. Então, toda vez que iniciar um caso de uso, ele vai pegar um novo Unit of Work e vai pegar aqui o Domain Event Mediator, que pode ser Shared, e vai propagando os eventos para os listeners coordenados com o Unit of Work, porque funciona assim. Por exemplo, eu tenho o caso, o useCasing, lá de upload dos audiovisuais. Vai ter o upload do vídeo e do vídeo mídia.

**[04:53]** Então, ele vai gerar uma nova instância de um App Service, nova instância, que vai acabar tendo o Unit of Work como uma nova instância. E aí, antes de ele terminar e fazer o commit, ele vai pegar os agregados e publicar os eventos. E aí, eu vou ter os ouvintes, antes do commit, executando o que a gente explicou lá atrás. Mas esse cara aqui pode ser um Shared. O Domain Event Mediator não tem problema nenhum ser um Shared, porque ele apenas publica e...

**[05:46]** Ele apenas, na verdade, registra os ouvintes e faz a publicação. Não tem... ser criado por... request. Show de bola. Então, já fizemos essa parte aqui. Vamos avançando mais na nossa aplicação. Inclusive, dá para a gente poder fazer um teste. Agora que eu lembrei que a gente já tem tudo que é necessário aqui no Video Providers. Eu já registrei tudo. Então, se eu ativar o Videos Module, em tese era para funcionar, mas aqui eu esqueci alguma coisa. Agora, ele deu um erro, na verdade, aqui. Foi... do Cast Member ID Existence.

**[06:33]** Provavelmente, eu devo ter... negligenciado ele aqui. Ativei o Providers. Eu coloquei a validação. Coloquei a validação. E aqui no módulo, coloquei o Validations também. Aqui que eu esquecia de exportar o serviço de validação. Então, Providers, Validations, mais o nosso validador. Aí tem. Agora, ele está achando que o Application Service. Eu tenho que fazer uma coisa. E, na verdade, eu não fiz essa... essa coisa para o Storage aqui também.

**[07:24]** Vamos declarar aqui o Exportes. Eu quero que todo mundo de fora utilize o iStorage. E... Domain Event Mediator, não. O Application Service, sim. E ele está dando um erro aqui agora no Process Audio, Vídeo, Mídia. Então, provavelmente, aqui em Providers, eu coloquei o Entity of Work errado aqui. Process, Vídeo, Mídia. Na verdade, eu coloquei Complete, né? Vou até mudar o nome dele aqui para Só Process. Aqui está o nome do Entity of Work errado. São detalhezinhos de nomes. Agora está tudo certo.

**[08:14]** Vamos até rodar novamente. Ok. Então, pessoal, nós temos aqui tudo criado. Inclusive, ele identificou o controlador de vídeos, o que é bom porque, às vezes, pode ser que o vídeo não... O controller não seja iniciado corretamente. Então, eu tenho a rota Post, o Get, para poder pegar um, e o Update, que são os que nós criamos, e o Pilot. Depois a gente vai falar sobre isso aqui. Então, agora, uma vez criado isso, nós vamos partir aqui para o controlador para que a gente tenha os nossos casos de uso funcionando. Então, vamos seguir a nossa saga. É isso aí e até a próxima.

---

← [Registro provisório do DomainEventMediator](../m24-video-api/f344-m24-a03-registro-provisorio-do-domaineventmediator.md) · [Acertando todas migrations do projeto](../m24-video-api/f344-m24-a05-acertando-todas-migrations-do-projeto.md) →
