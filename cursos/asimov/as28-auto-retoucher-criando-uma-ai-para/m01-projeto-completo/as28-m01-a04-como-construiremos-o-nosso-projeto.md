---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Auto Retoucher - Criando uma AI para fotógrafos (projeto)"
modulo: "Projeto completo"
aula: 4
titulo: "Como construiremos o nosso projeto"
duracao: "05:08"
status: transcrita
conteudo_id: 72319
video_id: "bb711154-70bc-4fb4-bcef-167e9d80b14f"
temas: []
---

# Como construiremos o nosso projeto

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Auto Retoucher - Criando uma AI para fotógrafos (projeto)](../as28-auto-retoucher-criando-uma-ai-para.md) › [Projeto completo](as28-m01-projeto-completo.md)

← [Setup manual](../m01-projeto-completo/as28-m01-a03-setup-manual.md) · [Que modelos de IA serão utilizados](../m01-projeto-completo/as28-m01-a05-que-modelos-de-ia-serao-utilizados.md) →

Material: <https://drive.google.com/file/d/1Nw5y8a-OZzo1TLttWFN9RS6KBDofN1EO/view?usp=sharing>

## Transcrição

**[00:00]** Então, antes de a gente começar a escrever código, de fato, eu quero só pincelar, dar uma discutida por cima na arquitetura que eu vou utilizar desse projeto aqui e alguns aspectos de como a gente vai construir ele. Em primeiro lugar, gente, eu tentei trazer para vocês aqui a metodologia mais avançada que existe hoje para a construção de aplicativos, sejam aplicativos web, front-end, que nós conhecemos em 2026. E que metodologia é essa que pode deixar alguns de vocês tristes e outros de vocês muito felizes? É envolvendo o IA, tá? Hoje em dia existem ferramentas como o Cursor, como o Cloud Code, que inclusive nós já temos aqui na plataforma e vocês já têm acesso aqui na formação, na parte de cursos letivos, ensinando a utilizar essas ferramentas e elas são ferramentas focadas para programar utilizando inteligência artificial. Isso eu diria que é uma habilidade obrigatória para qualquer pessoa que está trabalhando um pouco mais sério com programação.

**[00:50]** Não dá para a gente fugir mais disso. Saber trabalhar com inteligência artificial quando vocês fazem da forma correta pode dar aí ganhos de 5, 10 vezes a produtividade que vocês teriam fazendo tudo na mão. Vocês vão perceber aqui que todo o front-end dessa aplicação foi feito com o IA, com uma técnica específica que eu vou ensinar para vocês aqui. E para quem é muito iniciante, isso aqui tem que ser visto com um pouco de atenção, porque vocês vão perceber que eu vou delegar muitas coisas para a IA e vou ficar como um gestor dela apenas. Eu vou ter um entendimento sobre como a arquitetura da aplicação deve se portar e cabe agora a nós, desenvolvedores, sabermos gerenciar a IA para que ela execute o código para a gente, porque ela faz isso 50 vezes mais rápido do que nós temos que fazer pela mão. Então, isso é um ponto de atenção. No caso da ferramenta para codar com o IA, eu vou utilizar o Cursor.

**[01:35]** Vocês podem utilizar qualquer uma, podem utilizar o AntiGravity, o próprio VS Code com extensões de programar com o IA, podem utilizar o Windsurf, podem utilizar o Cloud Code, agora que tem um curso novo do professor Daniel aqui na plataforma. Todas elas vão dar mais ou menos uma experiência semelhante e vão permitir que vocês atinjam o resultado que eu quero que vocês construam aqui. Então, eu vou tentar passar para vocês a metodologia ou o workflow que eu tenho utilizado para construir as minhas aplicações. É bem diferente do que talvez vocês tenham visto aqui na plataforma até então, mas eu tentei de novo. Eu julgo que é importante que vocês aprendam isso aqui, porque eu acredito que essa é a metodologia mais avançada que existe. Estou sendo bem repetitivo com isso, porque essa aqui é a nova realidade, tá bom, galera? Beleza, então tem a minha aplicação aqui, ela já tem muita coisa feita, não se assustem com nada disso aqui.

**[02:20]** A gente tem um API com muitas coisas aqui. Não se assustem com nada, porque a gente vai partir do zero, de um arquivinho zeradinho ali, em pouquíssimo tempo vocês vão ver como a gente vai chegar lá. E como que essa aplicação aqui funcionou? Por que eu decidi fazer com dois modelos? Deixa eu pegar essa imagem aqui em primeiro lugar. Qual vai ser a estratégia que a gente vai utilizar e como que eu gosto de trabalhar os meus projetos? Eu gosto de, em primeiro lugar, o back-end da aplicação, que é onde está a inteligência que vai de fato desempenhar todas essas coisas aqui, eu gosto de ter o máximo controle possível. Eu gosto de eu mesmo escrever as principais funções, como a coisa deveria se comportar, que modelos deveriam ser utilizados e de que forma. Então todo esse processo a gente ainda vai fazer ele bem na mão. Vocês vão ver que eu vou escrever com calma, linha após linha. A gente vai montar aqui uma espécie de núcleo, de como esse projeto aqui deveria se comportar, que tipo de coisas ele tem, quais modelos a gente tem que utilizar.

**[03:12]** Isso aqui ainda vai ser feito na mão. E uma vez que a gente tem a certeza do nosso núcleo, que no caso aqui é o agente que faz essa análise, é como ele coloca esses pontos aqui na imagem, que a gente tem certeza que isso aqui está rápido, está eficiente, está fazendo o que a gente quer que faça, a gente dá para a IA, e vocês vão ver tudo isso aqui na prática, a gente dá esse núcleo aqui e peça que ela expanda isso para a gente. O que seria esse processo de expansão? Ela vai construir para a gente um back-end que exponha esse nosso núcleo, e ao mesmo tempo eu quero que ela construa um front-end usando técnicas de design bem avançadas que a gente tem aqui na plataforma. Eu vou ensinar para vocês como fazer isso. Que consuma esse back-end aqui. Então reparem que a coisa mais importante do projeto, que é a inteligência em si, segue conosco.

**[03:59]** Mas o restante, o conhecimento que eu diria que é mais trivial, fazer um back-end, fazer um endpoint, uma API, é um conhecimento um pouco mais trivial. As IAs conseguem fazer isso facilmente. E a gente vai utilizar o máximo do poder delas aqui. E o próprio front-end, uma vez que a gente já tem esse back-end aqui desenhado, ela também vai conseguir consumir isso. Então nós ficamos com a parte mais central, mais importante do projeto, e a IA faz todo o resto. E vocês vão entender como eu faço isso nos meus projetos, porque praticamente tudo que eu faço hoje em dia segue essa mesma lógica, tá bom? Nesse projeto eu também vou mostrar para vocês como utilizar Design Systems para a gente poder construir esse front-end super bonito, performático. Reparem que ele não tem aquela cara cansada que a gente já está acostumado a ver no Streamlit ou outras aplicações. Não, ele é bem bonito, inclusive. E eu vou ensinar a vocês como construir outras variações disso aqui.

**[04:46]** Modal de carregamento, histórico, como que a gente prompta isso aqui para o modelo, como é que eu faço para ele colocar esses pontinhos aqui, tudo isso, tá bom? Então mais ou menos essa é a estrutura, é a mentalidade, são aspectos importantes que vocês vão ter que ter em mente, porque os projetos que eu for lançar a partir de agora, e eu vou pedir que os professores da Zemov também façam isso, envolve esse tipo de metodologia aqui, tá bom?

---

← [Setup manual](../m01-projeto-completo/as28-m01-a03-setup-manual.md) · [Que modelos de IA serão utilizados](../m01-projeto-completo/as28-m01-a05-que-modelos-de-ia-serao-utilizados.md) →
