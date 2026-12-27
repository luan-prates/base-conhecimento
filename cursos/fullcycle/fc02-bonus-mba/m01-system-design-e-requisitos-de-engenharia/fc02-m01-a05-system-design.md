---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Bônus MBA"
modulo: "System design e requisitos de engenharia"
aula: 5
titulo: "System design"
duracao: "05:30"
status: transcrita
conteudo_id: 15978
video_id: "7169ec8b-6c88-4d46-9a41-664ab559cec8"
temas: []
---

# System design

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Bônus MBA](../fc02-bonus-mba.md) › [System design e requisitos de engenharia](fc02-m01-system-design-e-requisitos-de-engenharia.md)

← [Design de API](../m01-system-design-e-requisitos-de-engenharia/fc02-m01-a04-design-de-api.md) · [Aprofundamento e questões criticas](../m01-system-design-e-requisitos-de-engenharia/fc02-m01-a06-aprofundamento-e-questoes-criticas.md) →

## Resumo da plataforma

### Diagramas expressivos de alto nível
Um diagrama de alto nível precisa comunicar o fluxo principal do sistema sem exigir explicações paralelas. Ele é expressivo quando alguém consegue olhar para os blocos e setas e entender quem entra no sistema, por onde a requisição passa e qual serviço executa a lógica central. O objetivo nessa etapa não é detalhar toda a infraestrutura, mas tornar visível a estrutura mínima coerente da solução. Se o desenho fica confuso logo no fluxo principal, qualquer aprofundamento posterior herda essa confusão.

### Whiteboard como primeira materialização da arquitetura
O whiteboard de alto nível transforma decisões já tomadas em uma visão arquitetural integrada. Retomando o cenário de solicitar corrida, aquilo que antes apareceu como requisito, entidades e endpoint agora vira um fluxo visual entre ator externo, ponto de entrada, serviço de negócio e persistência. Essa representação serve para validar se as peças realmente se conectam de forma consistente. Ela também cria uma base comum para discutir refinamentos sem perder a leitura do caso de uso principal.

### API Gateway como ponto de entrada
O API Gateway aparece como a porta de entrada da requisição no desenho arquitetural. Ele centraliza a recepção das chamadas e pode concentrar responsabilidades transversais, como autenticação, antes de encaminhar a operação para o serviço de negócio correto. No fluxo de solicitar corrida, o rider não conversa diretamente com o serviço interno; ele entra primeiro pelo gateway. Isso melhora a clareza do desenho porque separa acesso externo de processamento interno.

### Endpoint visível no fluxo
O endpoint da API não fica isolado da arquitetura; ele precisa aparecer como a operação que atravessa o ponto de entrada e aciona o caso de uso. Retomando o endpoint já derivado anteriormente, `request ride` funciona aqui como rótulo do fluxo que sai do rider, passa pelo API Gateway e chega ao serviço principal. Esse detalhe torna o diagrama mais legível porque conecta a interface externa à lógica interna. Sem esse vínculo, o desenho vira apenas uma coleção de caixas sem narrativa operacional.

### Serviço de ride matcher
O `ride matcher` é o serviço central de negócio nesse recorte arquitetural porque ele recebe a solicitação de corrida e tenta conectar rider e driver. Seu papel no diagrama é mostrar onde a lógica principal do caso de uso acontece, sem ainda entrar no algoritmo exato de seleção do motorista. Essa separação é importante porque o desenho de alto nível precisa identificar responsabilidades, não esgotar implementação. Ao nomear explicitamente esse serviço, o fluxo deixa claro que solicitar a corrida e encontrar atendimento fazem parte da mesma cadeia funcional.

### Persistência conectada ao serviço principal
A persistência entra no desenho como apoio operacional ao serviço central, não como protagonista da leitura inicial. Aqui basta indicar que a solicitação de corrida precisa ser registrada e consultada durante o processamento, sem rediscutir a modelagem já preparada anteriormente. A escolha entre banco relacional ou outra alternativa ainda está em aberto nessa fase, porque depende de restrições e refinamentos posteriores. O importante é explicitar que existe estado a ser armazenado e que o serviço de negócio depende disso.

### Clareza incremental no desenho
Arquitetura de alto nível é construída por camadas de clareza, não por explosão de detalhes desde o início. Primeiro aparece o ator externo, depois o ponto de entrada, em seguida o serviço principal e, por fim, a persistência mínima necessária para sustentar o fluxo. Esse encadeamento reduz ruído e ajuda a validar cada decisão antes de introduzir novas peças. Desenhar tudo de uma vez costuma esconder o caso de uso principal em vez de explicá-lo.

### Adiar complexidade para o deep dive
Filas, processamento assíncrono, estratégia de matching e tipo exato de banco são perguntas legítimas, mas não precisam ser resolvidas no primeiro desenho. Adiar essa complexidade é uma decisão metodológica: primeiro se estabiliza a arquitetura mínima coerente, depois se aprofunda cada ponto crítico conforme os requisitos exigirem. Isso evita otimização prematura e impede que o diagrama de alto nível vire um mapa ilegível de possibilidades. O deep dive existe justamente para tratar os refinamentos que ainda não são necessários para comunicar a solução base.

### Integração com requisitos funcionais e não funcionais
O desenho arquitetural nasce do requisito funcional principal e depois é tensionado pelos requisitos não funcionais já conhecidos. No caso de solicitar corrida, o fluxo visual resolve primeiro a operação central; em seguida, disponibilidade, latência e outras restrições passam a orientar extensões e ajustes. Essa ordem importa porque evita discutir mecanismos técnicos sem saber exatamente qual comportamento eles sustentam. O diagrama de alto nível, portanto, é a ponte entre intenção de negócio e aprofundamento técnico.

## Transcrição

**[00:00]** bom galera, agora que a gente já aprendeu fazer o design dos API você vai ter que aprender a parte que acaba sendo não digo que é mais complexa uma vez que você entendeu isso aqui você vai ter que ir pra parte de whiteboard ou fazer realmente o system design que são os desenhos mesmo aqui e esses desenhos, eles tem que ser extremamente expressivos, o fluxo dele tem que estar muito claro, pra que todo mundo que vá fazer, pra que todo mundo que vá olhar consiga entender, tá? Então, eu vou dar um exemplo aqui pra gente, ó. Eu tenho um usuário, né, e nesse usuário eu posso colocar aqui, por exemplo, que é o rider, né, o cara, o passageiro que tá solicitando uma request, aí eu tenho aqui, por exemplo, uma entrada, aqui, tenho uma entrada aqui que é uma API Gateway, então eu vou colocar aqui uma API Gateway, onde o cara recebe todas as requisições, essa API Gateway é responsável por fazer um todas as requisições, essa API Gateway, ela é responsável por fazer um monte de coisa, desde autenticação, você pode até colocar aqui as principais funções da API Gateway aqui, pra deixar clara as principais responsabilidades desse cara aqui, tá?

**[01:18]** Mas o fato é que o Rider, provavelmente, ele vai bater aqui nessa API Gateway, né? Então ele vai bater aqui nessa API Gateway, então ele vai bater aqui nessa nossa API Gateway, e uma vez que ele bate na nossa API Gateway, a gente pode colocar aqui, request ride. Entendeu? Então fica muito fácil agora entender o que está acontecendo aqui. Na hora que eu tenho request ride, eu posso ter, por exemplo, um serviço aqui, tá? De, por exemplo, um ride matcher, por exemplo, tá? Estou dando um exemplo aqui, tá, pessoal? Não estou dizendo que vai ser assim. Por quê? Quando eu vou solicitar uma nova ride, o que que vai acontecer?

**[02:08]** Eu vou solicitar esse cara aqui, esse cara provavelmente vai encaminhar esse cara, pra quê? Pra que a gente tentar fazer um match, né? De quem? Do rider com o motorista. Então esse cara aqui vai tá buscando. Mas aqui, ó, já matei aqui a solicitação motorista. Então, esse cara aqui vai estar buscando. Mas aqui, já matei a solicitação da ride. Então, se você olhar aqui, esse requisito, ele já está muito claro do que ele vai fazer. Eu já matei aquele primeiro parte, que é o rider solicitou uma nova corrida. E aqui, provavelmente, vai cair um sistema onde faz o ride matcher, né? Ou seja, posso até colocar aqui ride matcher com... Ride...

**[02:57]** Ride matcher, pode ser. Porque ele vai juntar aqui pra mim o rider e o driver aqui para mim. Então, ele vai tentar encontrar o driver mais próximo desse cara aqui. Agora, como esse cara aqui vai fazer, aí provavelmente já vão ter outras situações aqui nesse caso. Provavelmente, aqui a gente vai precisar de algum tipo de banco de dados, será que é um banco de dados relacional? Acredito que não, acredito que sim, depende. Você vai ter que pensar nisso aqui, então esse cara aqui, ele tem provavelmente um banco de dados, que ele vai guardar essas informações aqui da solicitação, aqui da solicitação, né?

**[03:45]** E provavelmente, em algum momento, ele vai ficar fazendo essa solicitação, gravando no banco e tentando fazer todo esse match aqui, né? Ah, Wesley, mas isso acontece de forma assíncrona? Como é que isso vai cair numa fila? Calma, vamos resolver esses requisitos de forma mais devagar e daí a gente vai melhorando isso numa próxima etapa, que normalmente é uma etapa de aprofundamento ou deep dive, tá? Mas a ideia aqui do System Design é, para cada requisito, você vai complementando e conforme você vai complementando, você vai integrando uma parte com a outra aqui. Então, essa aqui é a ideia principal. Fechou?

**[04:31]** Então, essa parte aqui é a parte propriamente dita que a gente faz o System Design. Ou High Level View, ou high level view, barra whiteboard. Beleza? Então, tem vários nomes que as pessoas acabam chamando, mas é a partir daqui que começa. Mas, novamente, sempre quando você for fazer isso, você tem que estar ligado nos requisitos do que vai acontecer. E vão chegar momentos que você vai ter que olhar também nos requisitos não funcionais para conseguir incrementar isso e fazer com que a gente atenda esses requisitos não funcionais aqui também.

**[05:18]** Beleza? Então, é isso aí. Próximo vídeo a gente vai falar sobre aprofundamento em questões mais complexas que acabam acontecendo nesse tipo de System Design. Vamos nessa.

---

← [Design de API](../m01-system-design-e-requisitos-de-engenharia/fc02-m01-a04-design-de-api.md) · [Aprofundamento e questões criticas](../m01-system-design-e-requisitos-de-engenharia/fc02-m01-a06-aprofundamento-e-questoes-criticas.md) →
