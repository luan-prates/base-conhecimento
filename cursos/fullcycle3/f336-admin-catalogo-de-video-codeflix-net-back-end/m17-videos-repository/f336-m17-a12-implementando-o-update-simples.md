---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Vídeos - Repository"
aula: 12
titulo: "Implementando o update simples"
duracao: "09:17"
status: transcrita
conteudo_id: 10301
video_id: "b5ce8a62-7e74-4d24-a065-d044fb3a5706"
temas: []
---

# Implementando o update simples

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Vídeos - Repository](f336-m17-videos-repository.md)

← [Adicionando os Includes ao teste do Insert](../m17-videos-repository/f336-m17-a11-adicionando-os-includes-ao-teste-do-insert.md) · [Testando o update com os value objects a entidades da agregação](../m17-videos-repository/f336-m17-a13-testando-o-update-com-os-value-objects-a.md) →

## Transcrição

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vindo a mais uma aula. Na última aula a gente fechou a parte do Insert, os testes integrados do nosso repositório referente ao Insert. E agora a gente vai partir para fazer o nosso teste referente ao Update, ok? Então vamos lá, a gente vai começar igual a gente fez aqui. O nosso primeiro teste é bem tranquilo, sem envolver mídias e etc, somente os dados mesmo. Então o que eu farei? Eu vou vir aqui, gerar um novo teste, bem baseado lá naquele primeiro. Esse teste aqui vai ser o Update, o Update Simple, beleza. Vou pegar esse cara aqui também, Update. Ok, vamos ver o Fixture, beleza.

**[00:48]** A gente vai já inserir esse carinha que a gente criou, Example Video aqui então, né. Antes da gente ir para o nosso Act. Então, bom, gerei um vídeo ali, exemplo. Já vou vir aqui no meu contexto. dbcontext.addAsync, ok. E aí eu mando bala no nosso Example Video que a gente acabou de criar, Example Video. E aqui eu já faço o nosso dbcontext.setChangeAsync. Enfim, pode ser Async, pode ser sem ser o Async, mas... Deixa eu colocar o Async aqui, já que a gente já está usando o Async nos outros ali. Perfeito. Bom, então ok, agora vai salvar esse cara, né.

**[01:34]** Então eu preciso criar um outro cara que é para eu pegar os dados atualizados, né. Então eu vou acabar criando um segundo carinha aqui. Que vai ser o nosso var, né, newVarious. Esse newVarious vai acabar que eu vou criar mesmo um vídeo. Eu vou usar aqui a minha fixture e criar um GetExampleVideo para pegar só os novos valores ali do vídeo, né. Valores diferentes do que eu já tenho. Aqui, beleza, eu vou criar um repositório com o nosso dbcontext. Mas na verdade esse repositório que eu vou criar, eu vou acabar criando um novo dbcontext para ele, né. Só para a gente garantir que esse dbcontext não vai ter nenhum... nenhum tipo de...

**[02:20]** de cache ali, né, ou nenhum tipo de tracking. Eu quero realmente zerar, porque eu quero criar um novo de fato. Então o que eu farei? Eu vou vir aqui, também né, eu vou gerar esse dbcontext aqui, eu vou chamar ele de... ArrangeDbContext. dbcontext.arrange. Ok. E agora eu vou fazer exatamente o que eu fiz aqui e criar um dbcontext do... do nosso... Act, né. Então eu vou vir aqui, dbcontext.act. Act. Fixture, cria dbcontext, ok, vídeo repositório e aí vai ser o nosso dbcontext.act. Mas aí eu passo o true para ele manter o estado aqui, né. dbcontext.act. Tchã, tchã, tchã, beleza.

**[03:07]** Bom, seguindo aqui então. Vídeo repositório, insert. Aí eu vou inserir o example video. Na verdade eu não vou inserir mais, né. Então vai ser update. Mas ainda vai ser o example video, né. E bom, aí a gente precisava ter alterado ele primeiro. Então vamos alterar esse cara aqui, né. E aí vai ser no Act mesmo. O que eu farei vai ser o newVelo. Opa, na verdade, né. Nosso example video. E aí tem vários, né. A gente tem o update aqui. Update. E aí a gente vai fazer o update com os dados básicos, né. E os dados básicos que a gente recebe no update são. Primeiramente, né, o title. E aí a gente vai aproveitar, né, o nosso newVelos. NewVelos.

**[03:52]** Na verdade. Vou chamar de newVelosVideo. NewVelosVideo, ok. NewVelosVideo.title. Depois a gente vai ter. NewVelosVideo.description. Qual era mesmo? Description. NewVelosVideo.yearLaunched. YearLaunched. Também. NewVelosVideo. Opened, né.

**[04:41]** Opened. E aí a gente vai ter NewVelosVideo.webshed. Ok. NewVelosVideo. É, bom, caso você não queira usar o NewVelosVideo, né. Eu não vejo problema de usar um outro cara, né. Porque a gente já cria um cara com os dados básicos. Mas caso você prefira, você também pode acabar gerando ali em cima, né. O newTitle, newDescription, newYearLaunched, etc. E assim por diante também. É uma outra opção. Mas eu já vou usar o nosso método que já gera um cara randômico já para aproveitar os dados dele aqui. Então acho que a gente tem o rating. Perfecto. Beleza. Executando esse cara.

**[05:29]** E aí a continuação aqui, a gente já nem precisa, né. Porque aqui como eu já atualizei o ExampleVideo e no teste unitário a gente já garante que esse update realmente vai estar atualizando. Então, eu já sei que ele atualizou. Bonitinho, né. Esse cara faz parte do Act. Ok. E aí vídeo atualizar update. Passa o ExampleVideo, né. Um cancellation token aqui mesmo. Aí dá um Save Change. E aí depois de uma search, eu vou lá, busco esse cara. Nosso DBVideo aí, né. E aí a gente faz todo o assertion aqui. Tem que bater o ID com o ExampleVideo ID. Enfim, o assertion pode seguir exatamente como já testava, né. CreatedAt. A gente já não precisa mais verificar esse cara que a gente já testou ali. A gente só precisa testar se tudo está batendo como que a gente alterou, né. E aí a gente aqui criou um novo DBContext.

**[06:15]** Pegou esse vídeo desse novo DBContext que a gente criou. E seguiu fazendo aqui os assertions. E aí esses carinhas aqui seguem como no. E esses carinhas aqui seguem vazios. Ok. É isso que a gente precisa testar. Aqui, na verdade, é. Vou deixar quebrado. Ah não. Nem precisa, né. Aqui deixar quebrado sim. Beleza. Então, vamos lá. Vamos rolar esse cara pra ver. Ok. A gente vai, provavelmente, pegar o exception. É o esperado. O que acontece. Perfeito, né. Um exception aqui nós implementar. Ok. Então, bora implementar esse cara. Bora lá no nosso update. E aí o update aqui.

**[07:01]** Opa. Bora lá no... Na implementação desse cara. Opa, aqui não. Aqui, né. RepositoryUpdate. CacheMemory. É. Bora navegar por aqui. Vai ser mais fácil. A gente vem aqui. Nossos repositórios. E aí a gente vem aqui no VideoRepository. Esse VideoRepository vai ter o update aqui embaixo. Insert. Belezinha. E o nosso cara update. Tá aqui. Então, a gente vai pegar esse cara. Passar pra cima. E aí a gente vai criar um body pra esse cara. E aí o que a gente vai fazer no update, né. O update vai acabar sendo o nosso...

**[07:47]** O que a gente já tem ali. O nosso... Na verdade é um contexto. Vídeos, né. .update. E aí o update a gente realmente não tem um... Não tem um... Um async ainda, né. A gente manda o agregate pra dentro. Então, vídeos. Update. Agregate. Em tese, por hora. É isso que a gente precisa fazer, né. E aqui eu posso só fazer um... Return. Task. . Ok. Por hora é isso que eu preciso aqui, né. Não preciso de mais... De mais nada. Vídeos. Update. E aí eu mando o agregate ali. Ele já vai atualizar. Em tese é isso, né. Vamos ver. Porque a gente não tá falando lá da...

**[08:33]** Da... Da sub-entidades ali, né. Das entidades que estão dentro dessa agregação. E também a gente não tá falando do... Ali das relações. Então, em tese os dados já é pra... Pra tá ok. E boa. Tá ok mesmo. Realmente ele executou o update e já atualizou. Belezinha? Bom, nessa aula aqui então, né. A gente fica aí... Pelo... Pelo update simples. Na próxima aula a gente parte pro update. Com, né. As... As entidades ali de... Né. De vídeo. De trailer. E as imagens, né. Tanto as outras entidades. Quanto também os values objects. E aí dando certo. Depois a gente parte pros relacionamentos. Belezinha? Obrigadão por ficar comigo mais uma aula. E até a próxima. Abraços. Valeu.

---

← [Adicionando os Includes ao teste do Insert](../m17-videos-repository/f336-m17-a11-adicionando-os-includes-ao-teste-do-insert.md) · [Testando o update com os value objects a entidades da agregação](../m17-videos-repository/f336-m17-a13-testando-o-update-com-os-value-objects-a.md) →
