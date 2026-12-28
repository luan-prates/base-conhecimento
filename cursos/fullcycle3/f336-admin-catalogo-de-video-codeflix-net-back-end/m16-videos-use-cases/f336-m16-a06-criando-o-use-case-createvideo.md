---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Videos - Use Cases"
aula: 6
titulo: "Criando o use case CreateVideo"
duracao: "09:55"
status: transcrita
conteudo_id: 9764
video_id: "cd467e9c-782c-4335-9d33-83f7b0a4a72d"
temas: []
---

# Criando o use case CreateVideo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Videos - Use Cases](f336-m16-videos-use-cases.md)

← [Criando a interface do repositório do video](../m16-videos-use-cases/f336-m16-a05-criando-a-interface-do-repositorio-do-video.md) · [Testando a validação da entidade video](../m16-videos-use-cases/f336-m16-a07-testando-a-validacao-da-entidade-video.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Nessa aula a gente vai dar para o segmento, né? Ah, o nosso teste ainda está quebrando, porque não existe ainda o Create Video. A gente criou a interface, criou aqui os mocs, agora já parou de quebrar... Criou o moc não, né? Criou o contrato do vídeo-repositório, já parou de quebrar. Mas, o nosso Create Video ainda está quebrando. Então, nessa aula a gente vai partir para criar, de fato, o nosso Use Case. Então, vamos lá. Voltar lá no nosso Search. Application. Vamos lá nos Use Cases. Vídeo. E Create Video. Ok? Então, aqui a gente tem a interface e agora a gente vai criar, de fato, a implementação. Que vai se chamar Create Video mesmo. Create Video. Esse, sim, será uma classe. Vou remover essa galera aqui.

**[00:47]** Aqui, eu vou só quebrar uma linha, né? Para ficar um pouquinho longe. Esse cara vai ser public, porque outras camadas vão precisar dele. E aqui, ele implementa o eCreateVideo. Ok? E aí, a gente vai só trazer a implementação. Que é uma task, né? Que executa essa galerinha aqui. Que recebe esses parâmetros, né? E executa aí o que a gente precisa. Então, eu vou quebrar aqui. Quebrar também. Por enquanto, a gente deixa o Throw. E aqui também, a gente vai criar o construtor desse cara, né? Primeiramente, a gente vai criar o que ele tem aqui de dependência. Private. Video Only. Primeiramente, com i. Vídeo-Repositório. E aí, a gente vai chamar esse cara de... Repositório mesmo. Repositório.

**[01:32]** Na verdade, vamos chamar ele de Vídeo-Repositório. Ok? Vai ser o Vídeo-Repositório. A gente vai criar um segundo cara aqui. Que vai ser o nosso iUnitOfWork. UnitOfWork. iUnitOfWork. Beleza? E esse cara, a gente vai chamar ele aqui de UnitOfWork. Ok. Vamos trazer ele também. Bom, belezinha. Então, a gente já trouxe o que a gente precisa. Vamos gerar um construtor que receba esses dois caras. Generate a constructor. Ok. Vamos gerar um construtor que vai receber os dois. Belezinha. E aí, no handle, a gente trabalha. O que esse handle vai fazer por enquanto? A gente vai receber o request. Que a gente vai renomear para input.

**[02:18]** Para ficar mais bonitinho aqui. Mais condizente, como acontece. Ele está reclamando do quê? Cancel token. Not all codeback returns. Ok. A gente só vai dar um return null aqui. Esse cara aqui também, eu poderia colocar async. Porque, de fato, vai ser async. Return null aqui, só para ele parar de reclamar. Ok. E, bom. Vamos lá, então. Primeiro passo aqui. Bom, vamos nos guiar pelo teste. A gente falou que o teste é para chamar um insert com o vídeo. Com os dados que eu passei. Inclusive, aqui, created at should not be empty. Deu algum ruim, porque created at é um dateTime. Ah, ele não tem o not be empty, né? Então, vamos colocar somente should not be. Not be.

**[03:04]** E aí, dateTime. Default dateTime. DateTime. Só para garantir que algo foi colocado nele, né? E aqui também o duration está comigo. Vamos só ver lá o que esse duration aqui vai ter. Vou vir aqui no retorno que ele vai retornar. A gente não colocou duration? É, acabou não tendo duration aqui. Então, vamos colocar int aqui. Int. Duration. Ok. E aí, a gente volta lá no nosso teste. Duration está aqui agora.

**[03:54]** Belezinha. Vamos voltar no nosso SDK. Então, ok? Então, eu vou estar salvando primeiramente. Vamos lá. Primeiro, na verdade, a gente vai criar o vídeo, né? Var videos. Vai ser igual a new video. Está aí tudo bem. Porém, aqui eu acho que ele não vai achar. Mesmo que eu tente importar, ele não vai importar. Porque esse cara... Opa, ele até deu uma inteligência aqui. Domain Entities Video, né? Só que aí ele não sabe quem é o Domain Entities. Foi pela metade. Quase acertou, né? Mas, ok. Vamos voltar lá em cima. Opa. Voltar lá em cima. Using. Domain Entities, o que vai ser? O Cycle, né? .codeflix.application.catalog.application.

**[04:43]** Na verdade, Domain, né? A gente está apagando para a entidade Domain. Domain.Entities. Ok. E aí, Domain Entities, agora tem que achar o vídeo. Só que eu acho que está reclamando por causa do construtor. That is no argument given. Ok. Isso mesmo. Então, vamos lá. Primeiro argumento. É o title, né? Então, a gente vai pegar o nosso input.title. Input.title. O próximo argumento, né? É o input.description. Depois, yourLaunched. Então, input.yourLaunched. Ok. Depois, o input. A gente está no Opened. Opened. Input. PubShared.

**[05:29]** Input.Duration. E também temos o input.Rating. Rating. Ok. Bom, a princípio é isso que a gente vai precisar, então, para criar o nosso vídeo. Está reclamando aqui do que? Assignment of a value to video. Ok. Então, vídeo. E aí, a gente vai chamar o nosso repositório, né? Aqui. Repositório.Insert. Vídeo. E o nosso Cancellation Token. Cancellation Token. Beleza. Aqui, a gente vai dar um await. No final, bom, salvei, deu tudo certo, continua aqui. Vou dar um await.

**[06:14]** E chamo o nosso Unit of Work. UnitOfWork.Commit. Comitei esse cara. Vou fazer o Return. E aí eu vou retornar um novo, né? O CreateVideoOutput, que eu coloquei no contrato, que é o que eu vou retornar. CreateVideoOutput. E esse cara, conforme a gente viu lá, a gente já fez, né? Então, a gente vai retornar o ID. A gente volta aqui. Pega o nosso vídeo.ID. Depois a gente manda também o nosso vídeo. O próximo é o CreatedAt. Então, vai lá. CreatedAt. Na sequência. Vídeo.

**[07:00]** A gente também vai colocar o title. Title. Então, Published. Vídeo.Published. Na sequência também, Vídeo.Description. Vídeo.Rating. Também teremos ali o Vídeo.YearLaunched. Vídeo.YearLaunched. E Vídeo.Opened. Vídeo.Opened. E Vídeo.Duration. Vídeo.Duration. Ok. Vídeo.Duration. Beleza.

**[07:45]** CreatedAt aqui ficou meio esquisito, né? A vírgula ali, eu apertei um M. Belezinha. Comite aqui. Na verdade, eu preciso cancelar um token, que é o cara que entrou ali. Então, eu vou quebrar aqui, só. Distanciei, né? Executei. Comitei a permissão e retornei. É isso, em tese, o primeiro passo do nosso Create Video. Vamos ver aqui se agora o nosso teste vai passar. Vamos abrir aqui. Vamos lá no nosso teste. Ele já ainda está aqui no Unit Test. E aí... Ah, a gente pode também aqui... Vamos tentar mudar aqui um pouco. Ah, que legal. Surgiu aqui o Live Unit Test. Esse cara é novo. Ah, eu posso mudar a organização um pouquinho aqui. Pra ser... Projeto Class Stage. Que aí a gente consegue vir aqui no Unit.

**[08:37]** É, na verdade, acaba que não ajudou tanto, né? Se eu conseguisse pegar aqui Project... Ah, aqui. Project Namespace. Ok, vai ajudar melhor. Vem no Unit Test. Aí no Unit Test eu vou ter alguns aqui. Bastante. Que eu quero pegar... O Application Video. Isso. Então eu pego esse cara aqui. Tenho o Create Video. Vamos rodar, ver se está rodando. E, bom, a gente vai ter bastante coisinhas aí. Vai ter a questão da Acceptance, quando estiver inválido. Vai ter outras questões também aí referente ao Storage. As questões de validação.

**[09:22]** Também vai ter as questões referentes ao relacionamento, né? Que vai ter relacionamento com Gems, com Cache Members e com Categories. Então vai ter bastante coisinha. Mas, bom, a priori aí, nosso primeiro teste passou. Realmente era isso aqui que a gente precisava. E na próxima aula a gente parte, então... Antes da gente partir para as questões de Storage, a gente parte para as questões de validação também, né? Se o Acceptance está caindo lá fora. Se a gente está pegando a validação certinho. E depois também fazer um bag refactoring aqui, né? Pra gente quebrar algumas coisinhas aí que dá pra gente quebrar. Beleza? Bom, muito obrigado por estar comigo em mais uma aula. E até a próxima. Valeu. Abração.

---

← [Criando a interface do repositório do video](../m16-videos-use-cases/f336-m16-a05-criando-a-interface-do-repositorio-do-video.md) · [Testando a validação da entidade video](../m16-videos-use-cases/f336-m16-a07-testando-a-validacao-da-entidade-video.md) →
