---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Clean Architecture"
modulo: "Iniciando com Use cases"
aula: 1
titulo: "Relembrando projeto"
duracao: "04:31"
status: transcrita
conteudo_id: 7965
video_id: "c2ef6f34-d860-46c8-9ba4-fd1370a468da"
temas: []
---

# Relembrando projeto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Clean Architecture](../f322-clean-architecture.md) › [Iniciando com Use cases](f322-m03-iniciando-com-use-cases.md)

← [Repositório](../m02-codigo-fonte/f322-m02-a01-repositorio.md) · [Criando nosso primeiro DTO](../m03-iniciando-com-use-cases/f322-m03-a02-criando-nosso-primeiro-dto.md) →

## Transcrição revisada pela plataforma

Olá pessoal, tudo bem? Agora vamos começar a colocar a mão na massa com a nossa Clean Architecture e nós vamos utilizar como base, a nossa estrutura de um projeto que trabalhamos, no final das contas, com patterns de DDD. Você vai perceber que durante os próximos capítulos e os próximos vídeos, nós vamos poder aproveitar completamente uma estrutura de um projeto com os patterns de DDD na nossa Clean Architecture. O importante é entendermos os conceitos que estão por trás de tudo que a gente vai trabalhar. Então, a primeira coisa que eu quero que você visualize nesse momento é o seguinte: Qual é a ideia que a Clean Architecture vai trazer para a gente? Ela vai nos ajudar a conseguir isolar os nossos componentes? Ela vai conseguir isolar o nosso domínio? Ela vai conseguir trabalhar com casos de uso. Ou seja, tudo o que a gente for trabalhar na nossa aplicação, vão ser casos de uso, qualquer coisa que alguém for fazer, qualquer intenção que acontecer na nossa aplicação, no final do dia, vão ser casos de uso que nós vamos trabalhar. 

 

Então, o que vamos fazer? Como já temos uma lógica básica por trás dos panos na nossa aplicação, eu quero começar com você agora, exatamente na criação de casos de uso, para que você consiga entender a ideia principal que a gente vai trabalhar. Mas, antes de nós irmos direto para os casos de uso, eu quero lembrar alguns pontos contigo, em relação a essa estrutura que estamos trabalhando, e nós utilizamos os patterns de DDD. Portanto, aqui a gente vai trabalhar com o Type Script, todo repositório você terá acesso, deixando disponível para você. E aqui, no final das contas, temos duas separações básicas de domínio e de infraestrutura. Onde no domínio, eu tenho a área de check out, área de cliente e a área de gerenciamento de produtos. Se eu for na área de clientes, aqui eu tenho as entidades de clientes, eu tenho a factory do cliente, o repositório e tenho o value objects. Agora, uma coisa que eu quero muito que você coloque na sua cabeça, quando nós estamos trabalhando com o Clean Arch, se a gente lembrar bem o que o Uncle Bob e o Robert Martin coloca, é o seguinte: o meio da aplicação são as nossas entidades, ou seja, as nossas enterprises business rules. E, no final das contas, o que são as nossas enterprises business rules nessa história? É cada módulozinho desse, nós temos regras de negócio baseadas por módulos que trabalhamos. Aqui é o coração da aplicação. Então, aquelas entities, onde nós trabalhamos, onde é falado na Clean Architecture, não é somente essa pasta Entity, é tudo isso aqui. Então é isso que eu quero, que você cada dia mais tenha essa ideia, tenha essa clareza na sua mente. E qual é a nossa ideia agora? Agora que temos o domínio separado, ou eu até poderia substituir essa pasta por entities, que é o que o Uncle Bob acaba falando, aquele miolo da aplicação, o que a gente vai fazer? Vamos criar a segunda volta agora, que é a parte de casos de uso. A parte de casos de uso, vai usar o miolo dessa aplicação para conseguir executar operações na nossa aplicação. E é exatamente isso que vamos ver agora no nosso próximo vídeo. Maravilha, vamos nessa!

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai começar a colocar a mão na massa com a nossa Clean Architecture. E nós vamos utilizar aqui como base a nossa estrutura de um projeto que a gente trabalhou no final das contas com patterns de DDD. Você vai perceber que durante os próximos capítulos e os próximos vídeos nós vamos poder aproveitar completamente uma estrutura de um projeto com os patterns de DDD na nossa Clean Architecture. O importante é nós entendermos conceitos que estão por trás de tudo que a gente vai trabalhar.

**[00:47]** Então a primeira coisa que eu quero que você visualize nesse momento aqui é o seguinte, o que a ideia que a Clean Architecture vai trazer pra gente? Ela vai ajudar a gente conseguir isolar os nossos componentes, ela vai conseguir isolar o nosso domínio, ela vai conseguir trabalhar com casos de uso, ou seja, tudo que a gente for trabalhar na nossa aplicação vão ser casos de uso. Qualquer coisa que alguém for fazer, qualquer intenção que acontecer na nossa aplicação, no final do dia vão ser casos de uso que nós vamos trabalhar. Então o que a gente vai fazer? Como a gente já tem uma lógica básica por trás dos panos da nossa aplicação, eu quero começar com você agora exatamente na criação de casos de uso, para que você consiga entender a ideia principal que a gente vai trabalhar. Mas antes de nós irmos direto aqui para os casos de uso, eu quero lembrar alguns pontos aqui contigo em relação a essa nossa estrutura que a gente está trabalhando e nós utilizamos aqui os patterns de DDD. Então aqui a gente vai trabalhar com TypeScript, todo repositório aqui você vai ter acesso, estou deixando disponível para você. E aqui no final das contas a gente tem duas separações básicas aqui, de domínio e de infraestrutura, onde no domínio eu tenho a área de checkout, eu tenho a área de cliente, eu tenho a área de gerenciamento

**[02:31]** de produtos. Se eu for na área de clientes aqui, eu tenho as entidades de clientes, eu tenho a área do cliente, eu tenho o repositório e eu tenho o value object. Agora uma coisa que eu quero que muito, muito, muito, muito, você coloque na sua cabeça. Quando nós estamos trabalhando com CleanArc, se a gente lembrar bem o que o Uncle Bob, o Robert Martin coloca, ele coloca o seguinte, o meio da aplicação são as nossas entidades, ou seja, as nossas Enterprise Business Rules. E no final das contas, o que são as nossas Enterprise Business Rules nessa história aqui? É cada módulo desse. Aqui a gente tem regras de negócio baseadas por módulos que a gente trabalhou, aqui é o coração da aplicação. Então aquelas entities onde nós trabalhamos, onde é falado CleanArchitecture, não é somente essa pasta entity, é tudo isso aqui. Então é isso que eu quero que você fique cada dia mais tenha essa ideia, tenha essa clareza aqui na sua mente. E qual que é a nossa ideia agora? Agora que a gente tem o domínio separado, ou eu até poderia substituir essa pasta por entities, que é o que o Uncle Bob acaba falando, aquele miolo da aplicação, o que a gente vai fazer? A gente vai criar a segunda volta agora aqui, que é a parte de casos de uso. A parte

**[04:14]** de casos de uso vai usar o miolo dessa aplicação para conseguir executar operações na nossa aplicação. E é exatamente isso que a gente vai ver agora no nosso próximo vídeo. Maravilha? Então vamos nessa, meu povo!

---

← [Repositório](../m02-codigo-fonte/f322-m02-a01-repositorio.md) · [Criando nosso primeiro DTO](../m03-iniciando-com-use-cases/f322-m03-a02-criando-nosso-primeiro-dto.md) →
