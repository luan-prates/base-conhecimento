---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - .NET (Back-end)"
modulo: "Genres Infra - Interface Adapters"
aula: 3
titulo: "Implementando o Insert do GenreRepository"
duracao: "19:28"
status: parcial
conteudo_id: 8387
video_id: "68783b2c-3b8c-4920-a60d-e300b0d68731"
temas: []
---

# Implementando o Insert do GenreRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - .NET (Back-end)](../f336-admin-catalogo-de-video-codeflix-net-back-end.md) › [Genres Infra - Interface Adapters](f336-m09-genres-infra-interface-adapters.md)

← [Teste do Insert do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a02-teste-do-insert-do-genrerepository.md) · [Teste do GetGenre do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a04-teste-do-getgenre-do-genrerepository.md) →

## Transcrição

> A legenda da plataforma termina em 12:37 de 19:28. O restante está pendente.

**[00:00]** Opa! Fala pessoal, tudo bom? Seja muito bem-vindo, muito bem-vinda a mais uma aula. E na última aula a gente fez o nosso teste do Insert, do nosso repositório novo aí, o General Repository. E bom, a gente só fez o teste do Insert e agora bora implementar esse cara, beleza? Lembrando que a gente vai ter esse modelo aqui, o General Categories, que vai ser o caminho onde a gente vai estar criando ali os nossos relacionamentos, né? Então, bora lá! Vamos lá para o nosso Search, ok. Bom, aqui só para mostrar também o teste, né? Tá aqui na Integration e tá aqui, né? Integration barra infra, General Repository e Search.

**[00:46]** Ainda não está passando, nem vai dar para passar, né? Porque ele nem vai buildar, não existe esse modelo, não existe algumas coisinhas que a gente está testando aqui. Beleza, então vamos lá no nosso infra. Repositories, né? A gente só tem o General, perdão, né? Só tem a categoria Repository, vamos criar o General Repository. Add, new class. General Repository. Ok, public, public, tirar essas carinhas daqui. Belezinha, e a gente vai implementar aí o nosso General Repository. General Repository, né?

**[01:34]** Lá no Domain Repository, belezinha. Tá reclamando, né? Porque a gente tem que implementar a interface, vamos implementar. E bom, vamos deixar o nosso Implemented aí e vamos pegar o Insert, que é o que a gente está testando. O restante a gente vai, conforme a gente for avançando, a gente vai testando também, ok? Pegar aqui, o nosso canal Insert. Ok, então ele vai receber o General e um Cancellation Token. Beleza, até aí. Tudo certo. O que a gente faz? Esse General que a gente recebeu, a gente já sabe bem o que a gente faz com ele, né? Que é inserir. Porém, para inserir a gente vai precisar do DBContext, que a gente não tem aqui. Então vamos criar. Vamos dar esse guia aqui, bem parecido com o que a gente fez no nosso categoria Repository. Vou até pegar aqui essa parte, aqui até aqui.

**[02:19]** Belezinha. Vamos usar o nosso General e vamos colar esse cara. Ok. General Repository. General Repository, nosso construtor. Vai ser o Context, né? Que vai inserir aqui. E o nosso Context, ele é um CodeFlix categórico DBContext mesmo. Está tudo certo até aí. Só o nosso DB7 aqui que não vai ser um categórico, ele vai ser um General. Ok. Deixa eu pegar esse cara. Ok. E aqui vai ser Generals. Generals. Belezinha. E aqui vai ser Generals também. Generals. Ok. Bom. Nosso Repository. Beleza.

**[03:05]** Aqui também a gente vai ter o Generals. Generals Categories, né? Generals Categories. Que é o relacionamento. E esse cara vai ser o set do Generals Categories. Belezinha. Generals Categories. E vamos criar esses caras, né? Eu ainda não tenho lá no meu DBContext a nossa coleção de Generals. E também não tenho a minha coleção de Generals Categories. Bora criar esses caras. Ok, então. Eu venho aqui no meu DBContext. Aqui eu já tenho o Categories, né? Eu vou criar um carinha novo aqui. Vai ser a mesma coisa. Um public. DB7.

**[03:53]** Do nosso General. General. Que vai se chamar Generals. E aqui a inicialização dele vai ser um set de Generals. Ok. Perfeito até aqui. E aqui também vamos criar uns carinhas aqui embaixo. Que vai ser os nossos relacionamentos. Eu vou criar aqui um primeiro. E esse carinha vai ser o Generals. Generals Categories. E ele vai se chamar Generals Categories também. Belezinha. E não existe, né? A gente ainda não tem o Generals Categories. Deixa eu só colocar aqui também. Generals Categories. A gente não tem esse modelo, né? Então eu vou vir aqui. Dá um CTRL-C nesse cara. E eu vou criar ele. Na verdade eu vou criar aqui uma faixinha chamada Models.

**[04:38]** Add. New Folder. Models. Beleza. E aqui na Models eu vou criar esse cara. Que serão modelos só da minha parte de infra aqui. Que não vão vazar para o domínio. Ok. Vou criar esse cara. E esse cara ele vai ser bem simples. O que ele vai ter? Public. Esse carinha aqui na verdade vai ter o nosso relacionamento, né? Então eu vou ter um Category. Category aqui. Vai ser Category mesmo. Category. Ah, na verdade deixa eu fazer assim, né? Proc. Category que vai se chamar... Opa. Category que vai se chamar Category mesmo. Category. Ok.

**[05:24]** Deixa eu fazer ele. E um General. Que vai ser o relacionamento. Daí o Entity Framework já vai fazer esse relacionamento automático para a gente. E um General aqui também. General. Ok. E aí para... Eu também conseguir trabalhar sem ser pelos relacionamentos diretos. Eu vou criar aqui também... Um Guide. Category ID. E um Guide General ID. Guide General ID. Que vai ser o serviço que eu vou trabalhar diretamente, né? Porque aqui eu já... Na verdade eu iria criar uma Shadow Property. Então já expõe essa Shadow Property aqui. Beleza. E aqui ele está reclamando, né? Por causa do construtor. Falando que o construtor... A gente precisa colocar algum construtor aí. Mas acho que a gente pode só transformar esse carinha aqui.

**[06:11]** Em Nullable. Ah, em Nullable não vai ser uma boa opção não. Vamos aqui gerar um construtor. Beleza. É. No fim acho que a gente vai ter que transformar esses carinhas em Nullables mesmo. Porque às vezes eles podem ser nulos. Então... Vamos lá. Dá um Nullable aqui. E um Nullable aqui. Ok. Inclusive porque no início aqui a gente não vai receber esses caras. Nem precisa receber esses caras. Ok. Bom, beleza. Então... Então vamos lá. Ok. Criamos esse carinha aqui. Que vai ser o carinha que a gente vai usar para salvar. Vamos então ver aqui se o DBContext agora já está entendendo de onde vem esse carinha.

**[06:58]** Beleza. Dá um Nullables ali. Ele está reclamando... Ah, na verdade esse cara tem que estar aqui também. Beleza. Coloca aqui o 7 para baixo. Beleza. Então nós surgiram as categorias aí. Que vai ser a nossa entidade. E pivô ali na persistência para fazer esse relacionamento que a gente está fazendo. Ok. Então ele já está aqui. Nosso generate está aqui. Vamos lá voltar aqui para o nosso GenerateCategories. Então... Opa, perdão. Na verdade vamos lá para o nosso repositório. GenerateRepository. Aqui agora a gente já tem um GenerateCategories. E já tem um GenerateCategories aqui. Vamos só importar ele. Belezinha.

**[07:44]** Agora já tem um GenerateCategories aqui. E pivô. O nosso Insert. O que ele vai trabalhar? A gente vai fazer um... Primeiramente um Insert mesmo, né? A gente vai pegar aqui o nosso... Generous. AddAsync. E adicionar o nosso... GenerateAggregate, né? Vamos chamar de Generate mesmo. Generate. Só para ficar mais... Mais fácil aí. Ok, vou adicionar ele. Vou dar um Await aqui. Deixa eu... Esse cara vai ser assíncrono. Vou dar um Await, né? Para ele esperar. Await aqui. Adicionei esse carinha. Ok, na sequência eu verifico... Se o meu GenerateCategories... Generate. Categories.

**[08:31]** Pontãos. Maior que zero. Se for maior que zero é porque ele tem. Então eu passo aqui var... Categories. Igual. E aí eu... Crio aqui... Na verdade nem categories, né? Relations. Vai ser igual a... Eu faço o meu GenerateCategories. GenerateCategories. Pontos. Select. E aqui no Select eu crio um novo... Um novo carinha desse que eu havia... Criado agora, né? Um GenerousCategories aqui. Criou um novo GenerousCategories. Eu passo primeiro o meu ID. Deixa só ver se tem que importar isso, né?

**[09:17]** Vou só quebrar aqui para ficar mais fácil de ver esse cara. Select, né? Aí, nesse Select aqui... Na verdade eu vou receber... O parâmetro, né? Que é o meu ID. Category. ID. E depois do Category.ID aqui... Eu posso preencher esse carinha. Então o meu GenerateCategories. Se o primeiro é o Category.ID... Então é de fato o que veio. Category.ID. Ok? E o segundo aqui é o ID do meu Genera. Que é o meu Genera que eu acabei de adicionar aqui. Então, Genera.ID. Ok. Então, perfeito. Deixa só ver esse carinha. Termina aqui. Eu vou pegar esses caras para criar o quê?

**[10:02]** Eu vou criar uma lista aqui de GenerousCategories. E aí agora eu vou vir no meu underline. GenerousCategories. Opa, foi errado. GenerousCategories, não. GenerousCategories. Ok. Beleza. Eu vou vir no GenerousCategories. AddRangeAsync. E adiciono essa galera que eu peguei aqui. Relations. Ok. Relations. E dou um Await aqui também. Await. Perfeito. Então, o que ele vai fazer? Ele vai adicionar o gênero. E bom, se eu tenho categorias relacionadas. Então, ele pega aqui, né. Categories. Ele dá um Select para criar um array aí. Uma lista de GenerousCategories. E dá um AddAsync para adicionar essa galera.

**[10:49]** Aí junto com a adição do nosso Genera. Ou seja, né. Para criar aí esse relacionamento. Ok. Para criar essas entidades de relacionamento que a gente criou aqui na parte de infra. Beleza. E bom. Belezinha até aí. Só que aqui a gente tem um problema. Quer ver? Acho que é que eu vou deixar rodar. Só para a gente pegar o problema. Esse GenerousCategories aqui. Ele vai mapear, mas ele vai dar um erro. Mas vamos deixar rodar. Vamos ver se agora a gente consegue rodar. Dá o Run. Opa. Alguma coisa está faltando lá. Vamos lá. GenerousRepository. Does not exist in GenerousRepository. Bom. Eu acabei de criar. Vamos lá no nosso repositório para ver o que é. Generous. Opa.

**[11:35]** Não. Na verdade. GenerousRepository. Olha aí. Public GenerousRepository. Existe. Na namespace repositories. Ah. Talvez. Eu acabei criando na namespace aqui. Eu acho que não. Era para ser. Era só na repositories. Vamos ver se agora ele acha. Bom. Achou uma pelo menos. Agora aqui na verdade eu acho que tinha que ter colocado o link. Não havia colocado. Agora vamos ver. List. Does not contain a definition for getAwaiter. Ok. AtulistAsync. Atulist. AtulistAsync. Async. Não tem AtulistAsync. AtulistAsync. Beleza.

**[12:20]** AtulistAsync então. E aí. GenerousCategories. ShouldHaveCount. Na verdade é esse cara aqui que era para ser. Acabou. Passando o batido aqui. Vamos ver agora. GenerousCategories. Should. Opa. Should. ShouldHaveCounted. Ok. Agora acho que tem. Não tem.

---

← [Teste do Insert do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a02-teste-do-insert-do-genrerepository.md) · [Teste do GetGenre do GenreRepository](../m09-genres-infra-interface-adapters/f336-m09-a04-teste-do-getgenre-do-genrerepository.md) →
