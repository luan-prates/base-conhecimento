---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Introdução"
aula: 1
titulo: "Introdução e overview do módulo"
duracao: "08:19"
status: transcrita
conteudo_id: 10858
video_id: "9ee7c0a2-d0d5-4863-b84a-8dfcded6c23e"
temas: []
---

# Introdução e overview do módulo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Introdução](f328-m01-introducao.md)

[O que é OAuth 2.0](../m01-introducao/f328-m01-a02-o-que-e-oauth-2-0.md) →

## Transcrição

**[00:00]** Salve, Deus. Beleza? Continuando essa saga, aqui no Full Cycle, nós vamos iniciar uma nova jornada juntos. Esse módulo vai ser muito legal, porque nós vamos tratar desse assunto que é indispensável para qualquer tipo de aplicação, ainda mais no ambiente de micro-serviços, que é o de autenticação e também autorização. Então, o Kiklow que é a ferramenta que nós escolhemos aqui no Full Cycle para mostrar como que a gente trabalha no ambiente que nós vamos ter aplicações, micro-serviços, se autenticando, se autorizando, se comunicando sempre com segurança. Daqui a pouco a gente vai falar mais dessa ferramenta, por que a gente escolheu ela, que no final das contas não é a única ferramenta que a gente tem no mercado, nós temos várias soluções.

**[00:50]** Mas esse módulo aqui vai ser muito bom, porque ele vai fundamentar tecnologias que são utilizadas por grandes empresas no mercado de modo geral para trabalhar com autenticação e autorização. Nós temos que ter uma pequena base teórica, mas tudo que a gente for fazendo aqui no curso vai ser muito prático. Então, vai ser muito legal, porque você vai sair desse curso aqui com essa base, com vários exemplos, com vários insights. Isso aqui vai responder várias das suas dúvidas em relação a como você faz autenticação e, com certeza, você vai pegar esse conhecimento e implementar aí dentro da sua empresa. Então, nessa nossa jornada aqui do curso de Key Cloaking, eu criei aqui um overview do que nós vamos ver aqui.

**[01:42]** Durante as aulas não significa que as aulas vão ser exatamente nessa sequência, ou que vão ter exatamente esse nome, mas eu coloquei aqui os assuntos que a gente vai abordar durante todo o curso. Então, a gente vai começar falando sobre o que é o Auth2, porque, no final das contas, o Key Cloaking não seria nada, não conseguiria fazer nada sem esse padrão, porque o Auth2 trabalha conjuntamente com o Open Ended Connect, que é outro assunto que a gente vai falar também. Nós vamos estabelecer o que é esse framework. A gente pode chamar de framework ou protocolo de comunicação. Então, esses dois carinhas aqui que vão ser a base para que a nossa autenticação aconteça. Então, nós precisamos saber como que funciona por debaixo dos panos.

**[02:29]** E aí vem a parte do Key Cloaking. Aqui a gente vai ver muita coisa durante o curso. A gente vai entender o que é essa ferramenta, quem criou, os principais benefícios, as tecnologias utilizadas, características, casos de uso. E aí a gente vai começar a meter a mão na massa, instalando, configurando. Tudo aqui vai ser com Docker. A gente vai pegar uma imagemzinha que já está pronta, ver ali os insides, o que é necessário fazer para poder montar o nosso Key Cloaking. E aí depois a gente vai abordando todos os pilares por trás dessa ferramenta. No final das contas, a gente vai ter um painel administrativo para poder gerenciar toda a nossa autenticação. A gente consegue fazer basicamente tudo nesse painel administrativo. Então, a gente vai ver usuários.

**[03:15]** Eu queria colocar aqui clientes, já que eu estou colocando em português, mas eu coloquei clientes, porque não confundam... Usuários e clientes são duas coisas muito diferentes, principalmente quando a gente fala em autenticação, esses dois conceitos são totalmente distintos. Então, os clients vão ser os cadastros que vão permitir que aplicações de terceiros ou as aplicações de dentro da sua empresa consigam se comunicar com o Key Cloaking ou consigam utilizar o Key Cloaking para se autenticar e para se autorizar. Nós vamos ver também os fluxos de autenticação. Nós temos vários. Como o Open Edge Connect vai ser o padrão básico. Então, eu tenho várias formas de autenticar as aplicações e usuários.

**[04:05]** A gente tem um fluxo mais adequado para o web público, que é o seu site que está disponível para todo mundo acessar. Se eu tiver uma aplicação back-end comunicando com Key Cloaking, tem outro fluxo de autenticação. Se eu tiver uma aplicação CLI, tem outro fluxo de autenticação. Se eu tiver uma aplicação mobile, tem outro fluxo de autenticação. Então, esses fluxos são adequados a vários tipos de aplicações diferentes e você tem que saber, não precisa exatamente ter isso como uma bíblia, você só precisa saber da existência para que no momento que chegar uma necessidade, você saiba, poxa, deixa eu dar uma olhada aqui, que eu sei que tem vários fluxos de autenticação diferentes, deixa eu ver qual vai atender a minha situação no momento.

**[04:55]** Muitos desses fluxos de autenticação, eles vêm lá do Auth2, e a gente vai acabar vendo aqui no curso também. Como Key Cloaking trabalha com a parte da autorização, então a gente vai entender o que são as roles, o que são os grupos e a parte de autenticação toda ali, o RBAC, enfim, tem várias formas de você trabalhar com essa autorização, de forma até mais simples ou de forma mais complexa, nós vamos ver isso no curso. Tem a parte de gerência também do perfil de usuário, o usuário consegue acessá-lo e mudar o nome dele, fazer uma configuração de 12-factor e coisas do tipo, então nós vamos abordar também. E um assunto que não podia faltar, esse assunto aqui, em outras aulas até que a gente já fez do Key Cloaking, muitos alunos perguntam como a gente faz para poder configurar os temas, porque uma vez que o Key Cloaking é uma ferramenta que já tem ali um HTML, um CSS predefinido, você vai agregar na sua empresa, obviamente você vai querer mudar ali toda a digitalização, colocar o logo da sua empresa, mudar toda a digitalização de páginas, então é um assunto também que a gente vai abordar, a gente vai entender como funcionam esses temas, como que faz personalização, como que se cria um tema novo.

**[06:12]** E um assunto que eu quero abordar aqui também é como que a gente cria temas mais avançados, quem sabe até utilizando ali um React da vida. O Key Cloaking tem uma API REST que a gente consegue se comunicar com ele também, então nós vamos ver isso aqui na prática, e também nós vamos integrar o Key Cloaking, ver como que funciona com as linguagens que a gente está utilizando aqui no curso. Então, nós temos ali a parte de front-end no curso, a gente vai aprender também como fazer a integração. A gente vai integrar com Node, com Java, com Python, com, na verdade, aqui eu esqueci do C Sharp, C Sharp .NET, vou colocar .NET. E você já vai sair desse curso com exemplos, com uma base de como que você usa o Key Cloaking com todas as suas linguagens de programação e com front-end também.

**[07:05]** É possível trabalhar com a arquitetura multi-tenancy em cima do Key Cloaking, então vou mostrar também boas práticas de como se gerenciar multi-tenancy, é uma ferramenta já pensada faz anos para poder trabalhar dessa forma, e também métodos de deploy, como que eu conseguiria subir isso no meu servidor, com o Kubernetes da vida, com o container gerenciado. Então, olha, é um curso que é um novo desafio que a gente tem aqui no Full Cycle, uma nova jornada que nós vamos trilhar juntos. Você vai sair desse curso sabendo autenticar aplicações, microserviços de várias formas e os fundamentos base para que você consiga deslanchar com essa ferramenta, porque a gente já tem alunos, inclusive, nas suas empresas que utilizam Key Cloaking e grandes empresas também utilizam Key Cloaking.

**[07:58]** Então, se você sabe essa ferramenta aqui, você tem uma baita ferramenta para poder resolver problemas e você consegue trabalhar nessas grandes empresas, uma vez que você conhece uma ferramenta que é utilizada por grandes empresas, pessoal. Então, preparados? Se segurem na cadeira, apesar que eu não estou na minha cadeira aqui, e vamos embora nessa nova jornada. É isso aí, até a próxima.

---

[O que é OAuth 2.0](../m01-introducao/f328-m01-a02-o-que-e-oauth-2-0.md) →
