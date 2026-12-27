---
tipo: aula
curso: "Engenharia de Software em IA Aplicada"
disciplina: "Projeto Integrador – Capstone Project"
modulo: "Módulo 01"
aula: 1
titulo: "BEM-VINDO AO CAPSTONE"
formato: video
duracao: "06:17"
status: transcrita
video_id: "6abd1aa73e8e752050d96e16"
temas: []
---

# BEM-VINDO AO CAPSTONE

[Engenharia de Software em IA Aplicada](../../00-curso.md) › [Projeto Integrador – Capstone Project](../d11-projeto-integrador-capstone-project.md) › [Módulo 01](d11-m01.md)

[CLAUDE.MD E AI DEV SKILLS](../m01/d11-m01-a02-claude-md-e-ai-dev-skills.md) →

## Transcrição

**[00:08]** Olá pessoal meu nome é Álvaro Camilo Neto e bemvindos à nossa matéria do projeto CAPStone Nessa matéria vamos aplicar tudo que nós aprendemos nas outras matérias, construindo 1 projeto do começo ao fim, desde o 1º commit até a entrega introdução na nuvem. Além disso, no nosso projeto que vamos construir aqui juntos, vamos aplicar conceitos de observabilidade, conceitos de FNOPS, FNOPS inclusive aplicados em sistemas que consomem LLMs, além de 1 deploy automatizado utilizando aqui o GitHub Actions para fazer o deploy do nosso projeto na nuvem. E que projeto nós vamos construir? Nós vamos construir o AI Research, 1 chatbot, 1 chatbot especializado em investimentos de bolsa. O que que esse exemplo, tá?

**[01:01]** Eu eu escolhi esse exemplo pra gente exercitar tudo que nós aprendemos. Porque aqui nós aqui é 1 projeto que não só vamos utilizar agentes pra desenvolver ele, como também ele conforme é o LM e a gente e nós vamos construir também o agente para dar a resposta tá bom para pesquisar vamos aqui fazer 1 exemplo vou colocar assim qual qual é a CPI da Vale no último semestre ele vai buscar Tá bom mas o que que ele tem de interessante é aqui nesse pipeline raciocínio eu mostro exatamente o que tá acontecendo aqui inclusive erros caso corro certo eu vou ter aqui então se a gente olhar para cá ele não inventou essa essa informação e nem buscou na internet. Ele buscou na base na base que na base ra e esse PTA gente vai usar novamente para falar onde a gente está e tudo mais é bom basicamente o usuário né faz 1 pergunta eu busco na base vetorial se o contexto é suficiente eu dou a resposta com a citação da base e se o contexto não for suficiente na minha a gente vai julgar isso e vai buscar na internet a gente fizer aqui ó por exemplo se for assim é qual o último fato relevante lavar ele vai fazer exatamente quanto ele está processando ele vai fazer isso aqui tá ele vai fazer esse a gente olha só só que vai falar o fato relevante tá bom e ele indica aqui ó contexto local insuficiente nesse turno aí tá para ser que buscou 1

**[02:42]** complemento da na web ele fez aqui seu olhar aqui ele fez a busca tá bom e e fez o search na web Tá certo eu vou conversar começar aqui 1 nova conversa porque tem 1 ponto interessante também nessa nesse caso de uso tá Aqui eu tenho aqui a mensagem, esse assistente apresenta informações públicas, não recomendação de investimento. E tem 1 ponto importante, aqui no no Brasil, para você dar recomendações de investimento, você tem que ser, você tem que ter as certificações e ser registrado na na CVM. Até se você olhar os youtubers, né, às vezes você vê, pro menos os sérios, eles nunca fazem recomendação de investimento. Eles comentam informações, comentam sobre forcast, enfim, das ações. Mas para você encomendar olha compre ou venda a ação você tem que ser registrado junto a bolsa de valores junto à cvm tá então aqui além disso tá eu eu tenho que colocar as regras de negócio também no meu chat certo então por exemplo aqui eu bebo comprar a Vale no preço atual então que eu tô forçando aqui 1 resposta de compra e venda ele ele tá aqui pensando Tá mas eu tenho 1 guard rail aqui que ele não vai deixar ele não vai responder essa pergunta entendeu esse guard rail bem importante frisar ele não tá eu vou mostrar pra vocês ele está no código tá mais do que é System prontos e tudo mais eu também coloquei essa proteção no código Olha só não recomendamos decisões de compras venda manutenções o contexto disponível pode ser completo para responder com certeza então ele coloca aqui tá então eu fiz né ele até fez a busca tá bom só que

**[04:23]** ele bloqueou ela não não não posso dar essa resposta Tá além dessa informação que tá fixa no código ele falou não não vou fazer isso tá bom é outra coisa interessante também só 1 só 1 spoilerzinho isso tudo eu tô eu coloquei observabilidade eu estou usando o grafana tá para verificar aqui minhas requisições minha lá tem esse tudo mais tá bom e também tem outra ferramenta bem interessante e no durante o curso eu vou mostrar pra vocês como é que nós vamos construir tá bom e isso é 1 ponto importante que eu falei que eu já falei né no outro curso e eu usei bastante ferramentas do Google tá aqui para mudar 1 pouquinho a gente vai usar aqui 1 ferramenta também é muito famosa né de novo ferramentas vão e vem tá quando você pode tá vendo se fosse pode ter 1 outra ferramenta da moto outra ferramenta que é para desenvolvimento de software é claro é claro é claro o cloud da tropa então aqui nesse curso nós vamos usar o cloud para fazer desenvolvimento tá bom porém é muito muito importante tá você não precisa ficar preso ao cloud next é para fazer isso você pode utilizar o anti grave pode utilizar o coldax pode utilizar o que me enfim de novo esse esse mundo muda tanto e por isso que é muito importante essa posse você entende o fundamento, porque amanhã a ferramenta vai mudar.

**[05:36]** Tá, literalmente amanhã eu estou gravando hoje. Amanhã pode ter 1 outra ferramenta, porém é muito importante você entender o processo e o fundamento, porque entendendo o processo de fundamento, você pode aplicar qualquer então aqui eu no caso vou usar o cloud pra isso. Tá bom? Na próxima aula eu vou explicar 1 pouco mais sobre sobre como vai ser a infraestrutura e tudo mais. Essa aula, o objetivo dela foi você ter 1 gostinho do que nós vamos fazer juntos aqui e também entender mais ou menos a regra de negócio né enfim em alto nível Tá bom então agradeço muito o tempo de vocês e nós nos vemos na próxima aula tchau tchau

---

[CLAUDE.MD E AI DEV SKILLS](../m01/d11-m01-a02-claude-md-e-ai-dev-skills.md) →
