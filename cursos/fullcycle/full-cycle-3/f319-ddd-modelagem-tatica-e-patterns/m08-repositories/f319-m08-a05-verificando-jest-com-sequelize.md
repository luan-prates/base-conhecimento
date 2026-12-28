---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "DDD: Modelagem Tática e Patterns"
modulo: "Repositories"
aula: 5
titulo: "Verificando Jest com Sequelize"
duracao: "05:10"
status: transcrita
conteudo_id: 7798
video_id: "5eaf2649-d4d2-4a2a-8612-0655fffa5197"
temas: []
---

# Verificando Jest com Sequelize

[Full Cycle 3.0](../../00-full-cycle-3.md) › [DDD: Modelagem Tática e Patterns](../f319-ddd-modelagem-tatica-e-patterns.md) › [Repositories](f319-m08-repositories.md)

← [Configurando sequelize](../m08-repositories/f319-m08-a04-configurando-sequelize.md) · [Implementando ProductRepository](../m08-repositories/f319-m08-a06-implementando-productrepository.md) →

## Transcrição

**[00:00]** Bom pessoal, então vamos seguir aqui, e a primeira coisa que você já deve ter percebido é o seguinte, Wesley, eu percebi que no vídeo anterior estava cheio de errinho vermelho aqui. Por que agora está funcionando? Pessoal, o lance é o seguinte, eu não mudei nada de código, o que acontece é que eu fechei meu Visual Studio Code, abri ele de novo, o Visual Studio Code não tinha percebido a mudança que eu fiz no meu teste com o FI. Então se acontecer com você, você já sabe o que fazer, beleza? Agora o que a gente vai fazer? A gente vai começar os nossos testes, e a gente tem que fazer algumas mudanças aqui. Primeira mudança que a gente precisa fazer, de uma forma ou de outra, é fazer a adição do nosso Product Model aqui no nosso SQLite.

**[00:54]** Por que eu estou dizendo isso? Porque essa adição, ela vai falar para o SQLite que aquele Model existe. Então eu vou colocar assim, Product Model aqui pra gente, e etc, não precisa nem ter um await aqui na frente desse cara na realidade. E uma outra coisa que eu preciso colocar é, eu vou falar o seguinte, SQLite Sync. Por que eu estou fazendo esse cara aqui? Para ele realmente criar as tabelas do meu banco de dados de forma automaticamente, os relacionamentos para me ajudar aqui. E aqui eu tenho um errinho, está aqui o nosso erro, o afterEach, ele é exatamente no mesmo nível aqui do forEach, legal?

**[01:41]** Vamos botar esse cara para rodar, vamos ver se a gente encontra algum erro, e eu acredito que a gente vai encontrar, mas tudo bem. Vamos ver se a gente tem algum problema aqui com essa configuração do nosso SQLite. Vamos lá, e ele deu um erro, e o erro que ele deu aqui, ele está falando que não foi possível entender esse nosso token aqui. O que acontece galera, o nosso TypeScript está entendendo esse nosso decorator, mas a gente está usando o SWC, e o SWC que não está entendendo na hora de a gente rodar esse cara. Então o que a gente vai fazer aqui? A gente vai fazer uma pequena configuração no SWC para nos ajudar nesse processo. Eu vou criar aqui na pasta um arquivo .swcrc, isso mesmo.

**[02:38]** O que esse arquivo vai fazer? Ele tem configurações específicas do SWC. Uma das configurações específicas, vamos ver se o nosso Autopilot descobre, é o seguinte, eu vou colocar JSC, dois pontos, e eu vou colocar aqui que o meu parser, dois pontos, e eu vou colocar o meu syntax, syntax é igual a TypeScript, legal? E aqui que vem a sacada, eu vou colocar aqui decorators é igual a true. Além disso, eu vou colocar aqui um transform, transform, e eu vou falar aqui legacy decorator dois pontos true, e decorator metadata é true aqui também, e por que esse cara está dando um erro aqui para mim?

**[03:57]** Porque eu não abri o meu objeto lá em cima, obviamente, né? Aqui para mim, legal? Então é basicamente esse cara aqui que a gente está trabalhando, né? Esse cara vai para cá, é isso aí, esse cara vai para cá. Então é esse JWC, parser e etc, esse objeto que a gente precisa aqui, vamos ver se agora vai funcionar, galera. Vou rodar de novo e vamos ver se ele consegue pegar o nosso SWCRC aqui para a gente. Vamos lá. E agora deu erro, mas ele falou o erro é diferente, agora já é o erro do Jesse aqui falando que a gente tem pelo menos um teste.

**[04:53]** Então, bom, estamos superado a parte aqui do SQLizer aparentemente, né? E agora vai chegar a hora de a gente fazer o que? Começar a fazer o teste específico do nosso repositório. A gente continua aí no nosso próximo vídeo.

---

← [Configurando sequelize](../m08-repositories/f319-m08-a04-configurando-sequelize.md) · [Implementando ProductRepository](../m08-repositories/f319-m08-a06-implementando-productrepository.md) →
