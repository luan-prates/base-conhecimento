---
tipo: aula
curso: "Engenheiro de Agentes de IA"
disciplina: "Seu Agente no WhatsApp Hoje"
modulo: "Curso Completo"
aula: 4
titulo: "O esqueleto do projeto e o PydanticAI"
duracao: "09:20"
status: transcrita
conteudo_id: 91919
video_id: "1ab5b549-a91c-4323-924d-dca5ea87426f"
temas: []
---

# O esqueleto do projeto e o PydanticAI

[Engenheiro de Agentes de IA](../../00-engenheiro-de-agentes-de-ia.md) › [Seu Agente no WhatsApp Hoje](../as09-seu-agente-no-whatsapp-hoje.md) › [Curso Completo](as09-m01-curso-completo.md)

← [As três peças de um agente de atendimento](../m01-curso-completo/as09-m01-a03-as-tres-pecas-de-um-agente-de-atendimento.md) · [A memória do agente](../m01-curso-completo/as09-m01-a05-a-memoria-do-agente.md) →

Material: <https://drive.google.com/file/d/1qsXBNCRZ8S8O9101OFvLf-2tkBkkPg9J/view?usp=sharing>

## Transcrição

**[00:00]** Fala pessoal, bem-vindos então a aula 4, e na aula passada tu já viu que todo agente de atendimento ele tem ali um canal, código e LLM, correto? E agora, antes da gente começar, eu não vou começar escrevendo essa lógica do zero. Primeiro a gente monta o esqueleto do projeto, com cada peça no lugar, assim quando tu bater o olho tu já vai entender como que funciona esse nosso agente. Depois tu vai conhecer a PydanticAI, a biblioteca que a gente vai utilizar de LLMs, e no fim da aula o agente já vai estar respondendo no terminal com uma resposta de mentira, mas respondendo. Então, o que eu preciso de ti pessoal? Que vocês já tenham o Claude Code instalado, e pra isso, provavelmente vocês já passaram pelos cursos anteriores que é de Claude Code aqui na Asimov Academy.

**[00:53]** E basicamente é só como instalar e tu já saber ali como funciona algumas funçõezinhas dele. A gente vai utilizar o Claude Code, mas fiquem a vontade também se quiserem usar o Codex, ou por exemplo o próprio antigravity. Mas basicamente o jeito que a gente vai trabalhar aqui vai ser totalmente em linguagem natural, utilizando as inteligências artificiais. Tu vai fazer, tu vai pedir uma coisa por vez, tu vai ler o que a LLM propôs alterar no teu projeto, conferir, e tu não vai precisar escrever uma linha de código. Então, primeira coisa que a gente vai fazer, a gente vai criar a pasta do nosso projeto. E aí se tu tá aí no Windows, ou enfim, independente do sistema operacional que tu estiver usando, tu vai criar uma pasta com um nome. E aí eu vou criar aqui, nova pasta, botar aqui, agente-whatsapp.

**[01:40]** Perfeito, criei essa pasta, e aí agora o que a gente quer fazer? A gente quer abrir o Claude Code dentro dela, porque ela vai ser o nosso projeto. E aí eu vou abrir ele aqui. E aí, beleza, Claude Code aberto, o que que a gente vai fazer? A gente vai selecionar um repositório, porém, não vai ser um repositório, vai ser um local. Então eu vou botar aqui, abrir uma pasta, eu vou selecionar a agente de atendimento. Vou confiar, e aqui tu pode ver, eu tô com o meu Claude Code aberto na pasta. E aí, eu vou deixar pra vocês um prompt, na qual vocês vão colar ele aqui, e ele vai ser esse prompt. Crie a estrutura de um projeto Python nesta pasta, é um agente de atendimento no WhatsApp, feito com o Pydentic AI. Por enquanto é só a estrutura, não escreva lógica nenhuma.

**[02:27]** E aí tá aqui, a estrutura, tu vai ter um arquivo .env, o que que é um arquivo .env, pessoal? É o arquivo onde vai as chaves de API das LLMs que vocês vão utilizar. O que que é uma chave de API? Basicamente é um código que tu vai pegar lá no site da Open Router, ou do próprio OpenAI, pra essa IA utilizar na hora de responder ali nos três pilares que a gente precisa de uma LLM. Então essa API é que vai liberar o acesso a LLM pra ler esse código que a gente vai fazer. Aqui eu vou ter o git ignore, que é justamente pra ignorar isso aqui. O requirements vai ter ali alguns arquivos, e aí aqui vai ter a pasta de prompts, por exemplo. Regras, cada arquivo tem só um comentário curto em português, dizendo o que ele vai fazer em cada peça do agente.

**[03:18]** Git ignore, por exemplo, depois criar os arquivos, env de Python, vou botar aqui, ah já tem aqui, Python. Enfim, mostra a árvore explicada de cada arquivo. E aí pra isso, vou botar aqui uma LLM mais barata, por exemplo, e vou botar aqui no médio, pra vocês verem como a gente consegue fazer com uma LLM. E aí o que que eu vou fazer? Vou botar no modo manual, até pra gente ver o que que a LLM vai nos trazer antes de criar alguma coisa. E aí aqui ele tá pedindo permissão. Aqui ele vai, o que que ele vai fazer? Ele vai ver qual é a versão de Python que eu tenho instalada no meu computador. Olha, ele já vai criar o .env, eu vou botar aqui no automático, sempre permitir. E aí, perfeito!

**[04:03]** Então, ela já criou aqui, vamos lá na nossa página, vamos ver o que que aconteceu. Se ela de fato... Vou trazer pra cá, e aí eu vou abrir aqui, onde que é a gente? WhatsApp, né? Então repara aqui, já tenho as minhas pastas criadas aqui. Então ele criou aqui, prontes, criou o chat, que é o que a gente vai utilizar. Criou o app em si, ele criou toda a estrutura base que a gente vai utilizar. E aí aqui a gente consegue já entender o que que é cada coisa aqui. Então vamos analisar. O chat.py, ele vai ser um chatzinho no terminal, na qual a gente vai executar pra fazer alguns testes ainda nessa aula. O .env ali, ele guarda as chaves, como eu já expliquei. O agente.py é a biblioteca que a gente vai utilizar.

**[04:50]** E aí, eu vou explicar pra vocês. Abrir aqui uma nova janela. E aí a gente tem aqui a PidentKAI, que o que que é? Ela nada mais é do que um concorrente, tá? Do LengChain. Pode ver aqui, ele tem mais de 20 mil estrelas aqui, e ele é justamente feito pra construir sistemas de agentes de ar. Então dentro, por exemplo, do N8n, tu tem o LengChain. E aqui a gente vai utilizar, vai ser o PidentKAI. Por que? Porque ele é todo em Python. Então pra nós é muito mais fácil trabalhar com Python quando a gente tá usando LLMs. E ele já deixa pronta toda a estrutura. E aí agora o que que a gente vai fazer, tá? A gente vai pegar um outro prompt pra rodar ali dentro do nosso Cloud Code.

**[05:35]** Então voltando aqui, vamos colocar aqui no maior. E aí eu já vou botar aqui assim, ó. Agora só preenche o app agent e o chat. No agent.py cria um agente do Python usando o modelo de teste com a instrução. Então é um atendente da barbearia navalha. Ainda não usa o system.underline.prompt. O chat.py vai ser um loop no terminal, eu digito uma mensagem, ele chama e imprime a resposta. E aí aqui, ó, no canto a gente pode abrir o terminal, por exemplo. E aí, beleza. Ele criou aqui e eu vou rodar. Vou dar um Olá. Repara que, como vocês podem ver, o agente ele me respondeu, ó. No to calls. Por quê? O nosso agente ele tá sem cérebro. Ele, infelizmente, ele tá sem a nossa LLM que a gente não colocou lá dentro do nosso env.

**[06:22]** E aí o que que a gente vai fazer? Vamos usar uma LLM gratuita lá na Grok. E aí eu vou disponibilizar pra vocês. A gente vai lá na Grok. Vou apagar essas minhas keys aqui. E vou criar uma key. E vou botar aqui, agente.underline.whatsapp. Vou botar aqui, ó, sete dias. E vou criar. Perfeito. Criei uma chave de API. Agora eu vou voltar e vou pedir o seguinte. Troca o modelo do agente. The test. Para algum modelo da Grok. E eu vou colocar lá no env. A chave da Grok já cria o env. O que que é o env, tá, pessoal? Ele vai criar o que precisa pra poder rodar o nosso agente aqui no terminal. Aí a gente espera um pouquinho. E o Grok, pessoal, ele é gratuito. Então vocês vão conseguir utilizar. Aí aqui, pessoal.

**[07:08]** Dentro da nossa pasta, né, que a gente criou. Vai ter um arquivo .env. Se ele não tiver aparecendo pra vocês. Eu preciso que vocês habilitem no sistema operacional de vocês. Pra visualizarem arquivos ocultos. E aí, no Windows é diferente. E no Mac é outro. E aí, aqui, ó. Eu tenho o meu env, ó. E aí ele pede o API. Eu só coloco aqui. Dou um CTRL S. E, ok. Eu já tenho a minha API conectada no meu agente. E aí a gente vai voltar aqui pro Cloud Code. A gente vai colocar aqui, né. A gente vai encerrar esse terminal. Vai abrir outro. Vamos dar um CTRL C aqui no terminal. E vamos rodar de novo, ó. Vamos ver aqui. Olá. E ele me trouxe um erro. Repara que ele tem aqui um monte de erro, ó. E todo o erro que der aqui no terminal.

**[07:54]** A gente pode muito bem aqui, ó. Copiar ao selecionado, por exemplo. Daí o que que a gente vai fazer? A gente pega o erro que der aqui, ó. Copiando. E agora a gente manda aqui. E ele já vai corrigir esse erro pra nós. Que provavelmente é relacionada a Lib, ó. Que talvez não esteja instalada. E aí a gente vai ver. Achar que funciona. Era só o modelo. Tava errado o modelo. Então, beleza. O que que a gente vai fazer? Vai desfazer. E vai pegar esse comando aqui de novo, ó. Que é pra rodar. Vamos fazer o seguinte, ó. Vamos limpar. Vamos fechar aqui. Vamos abrir um novo terminal. Vamos fechar esse aqui. Vamos abrir um outro, ó. Olá. Seja bem-vindo a Barbearia na Valha. Como posso ajudar você? Precisa marcar um horário. Para saber mais em nosso serviço. Se tem alguma dúvida. Então, repare. O nosso agente aqui. Ele já funcionou.

**[08:39]** De forma totalmente gratuita. E essa, pessoal. É a estrutura base que a gente vai utilizar. Então, repare. Que a gente já tem um agente totalmente funcional. Aqui. Nos respondendo. E utilizando um serviço de LLM gratuito. Então, recapitulando, pessoal. A gente já conseguiu aqui. Dar os primeiros passos. Tu já conheceu o que é um PIDenteKI. Basicamente, é o código. A biblioteca por trás. Que a gente vai utilizar aqui. Para construir. A gente usou o Cloud Code aqui. Para executar essa construção. Os prompts vão estar em teu material didático. E agora, na próxima aula. A gente já começa a modificar aqui o agente. Então, eu te espero na próxima aula. E até lá.

---

← [As três peças de um agente de atendimento](../m01-curso-completo/as09-m01-a03-as-tres-pecas-de-um-agente-de-atendimento.md) · [A memória do agente](../m01-curso-completo/as09-m01-a05-a-memoria-do-agente.md) →
