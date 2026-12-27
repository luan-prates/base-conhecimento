---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Criando primeiro agente de IA"
aula: 1
titulo: "O Que É Um Agente de IA"
duracao: "09:45"
status: transcrita
conteudo_id: 18092
video_id: "5d58bf63-2689-4a30-80e1-bcfe4d315f85"
temas: []
---

# O Que É Um Agente de IA

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Criando primeiro agente de IA](fc10-m02-criando-primeiro-agente-de-ia.md)

← [Preparação do Ambiente de Desenvolvimento](../m01-introducao-ao-desenvolvimento-de/fc10-m01-a04-preparacao-do-ambiente-de-desenvolvimento.md) · [Criando Ambiente do Projeto](../m02-criando-primeiro-agente-de-ia/fc10-m02-a02-criando-ambiente-do-projeto.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar o que é um agente de IA. É muito importante ter essa definição na sua cabeça. Você não vai decorar isso agora, vai ficar muito mais claro uma vez que esse processo de aprendizado vai sendo construído, você vai vendo as coisas acontecendo, mas é um novo tipo de software que nós vamos construir, é uma nova competência nossa. Entender o que ele é porque acaba se gerando muita confusão com outras coisas, com outros padrões já existentes. Então eu coloquei aqui uma definição do Google que simboliza exatamente o que é um agente de IA.

**[00:49]** O agente de IA é um sistema de software, um software que usa IA para alcançar objetivos e concluir tarefas em nome dos usuários. Ou seja... É um software em que a IA é o coração. Se você tira a IA, acabou o software. Então, por conta disso, esses sistemas vão demonstrar raciocínio, planejamento e memória, com autonomia para tomada de decisões, usando aprendizado e adaptação. Isso é um agente de IA. Ele vai ter essas quatro características.

**[01:35]** como autonomia, porque ele não precisa de nenhuma intervenção humana, a princípio, ele não precisa de nenhuma intervenção constante, ele pode tomar decisões, executar ações por conta própria. E é por isso que nós estamos querendo criar um agente de IA, por conta dessa habilidade que ele tem que um software tradicional não vai ter. Ele tem raciocínio, porque ele processa informações... E analisa situações e tomadas de decisão com base nos dados e regras. Ele tem também o sistema de aprendizado, que ele aprende com as experiências passadas, porque ele tem um sistema de memória. Nós podemos colocar dentro do contexto da IA tudo que é necessário com base em execuções passadas ao longo do tempo.

**[02:28]** Isso faz a tal diferença. E também tem interação. Ele interage com os usuários e outros sistemas, não somente os usuários. Ele pode interagir, o agente de IA pode acessar um banco de dados, acessar o sistema de arquivos, ele compreende linguagem natural e vai responder de forma adequada conforme um sistema ou um usuário requisitou. E aí nós temos que deixar uma definição muito clara. Eu posso construir uma aplicação com IA em um agente de IA. São duas coisas totalmente diferentes. Uma aplicação com IA é uma aplicação tradicional que nós desenvolvemos, mas vamos fazer uma chamada para a LLM para atender alguma necessidade.

**[03:18]** Então o que muda é que eu tenho uma entrada de dados, vou validar essa entrada, imagine que você tem uma API REST, validou os dados, em algum momento vai cair na LLM que você vai fazer a chamada utilizando um token de API. E ela vai devolver alguma coisa que você pediu, uma classificação, um resumo, algum cálculo. Você vai usar o seu software para gravar a resposta e responder para o usuário. Então, esse fluxo é determinístico. Foi você que definiu, e não a IA. Se acontecer qualquer coisa fora da caixa, o seu software vai acabar devolvendo um erro. Ele não vai processar aquilo que aconteceu. Ao contrário de um agente de IA, o caminho é decidido em runtime.

**[04:11]** Ele vai ter um objetivo e, para que ele atinja aquele objetivo, uma vez que o usuário ou algum sistema fez alguma chamada para esse agente de IA, ele pode decidir pedir mais informações para o usuário. E quando o usuário dá mais informações, ele decide chamar uma ferramenta que vai invocar uma consulta no banco de dados. Depois dessa consulta, ele decide novamente que precisa de mais informações do usuário. E aí ele faz mais três chamadas, uma para o banco de dados novamente, uma para buscar na web alguma coisa e outra para ler o sistema de arquivos. Ele pode ficar aqui nesse loop, muito tempo até tomar a decisão de terminar e responder. Então, é o modelo de inteligência artificial que está definindo a próxima lacuna.

**[05:09]** Isso aqui é muito importante. Não é você. Você vai criar o agente, dar as capacidades, falar o que ele deve fazer, mas vai ser ele que vai tomar essas decisões. Os agentes de IA têm o que a gente chama de... Agent Loop, ou loop agêntico. Você já viu isso acontecer usando qualquer ferramenta de agente de IA, como o Cloud Code, o Copilot, o OpenCode, qualquer uma. Coloque uma mensagem, mande um prompt, para que ele deixe os testes verdes.

**[05:56]** Dependendo do seu projeto, ele vai criar um plano totalmente inovador. Para deixar esses testes verdes. Talvez ele precise invocar uma ferramenta, editar arquivos, mas, de alguma forma, a gente sabe que ele vai rodar os testes. Então, ele planeja o que ele vai fazer, dado o objetivo que foi dado, ele toma uma atitude, depois disso tem o resultado e vem a adaptação. Então, os testes podem ter tido erro. Ele vai ver o erro, então vai tentar de novo. Então vai ter um novo objetivo, vai criar um novo plano, que agora, com esse erro, eu preciso apagar o banco de dados para depois executar o teste novamente.

**[06:51]** Até que esse loop se resolva nos testes verdes, ou seja, no objetivo final do usuário. Então, a questão é que ninguém programou essa sequência. O agente que escolheu. Quando você pede algo, ele tem total liberdade para poder fazer essas escolhas. Quando falamos de agente de IA, estamos falando desse DNA não determinístico. Se eu passar um JSON inválido para um software tradicional, Ele vai devolver logo de cara uma exceção, um Bad Request. Ele não vai conseguir processar aquilo, porque está tudo programado. Agora, se eu passo para um agente de IA um JSON inválido, ele pode tentar corrigir se caso tiver alguma questão, pedir mais informações para o usuário.

**[07:45]** E aí depois de analisar todo esse processo, não, não dá para processar isso aqui, não vai rolar. Então ele vai lá e falha, não significa que sempre ele vai consertar e tentar fazer as coisas. Mas vê a diferença? Mas no caso, se eu passar uma informação incorreta ou faltando alguma coisa, ele pode subentender. Ele pode conseguir processar de forma correta aquela informação. Então é o não determinismo. Nós não temos algo batido em pedra. O agente de IA vai ter uma liberdade de pensamento, ele vai ter um cérebro para poder executar aquela tarefa. E é esse não determinismo que torna algo tão poderoso.

**[08:33]** E, obviamente, isso é uma faca de dois gumes, porque, como eu estou amplificando o poder... eu tenho uma amplitude de possibilidades, nós vamos ter também vários problemas, como problemas de segurança, prompt injection, vamos ter que fazer guardrails, os agentes podem alucinar, vou ter que escolher os modelos, a temperatura dele, como o prompt vai ter que ser feito, entender também os custos disso, porque nós já sabemos que o gasto de token é alto, mas enfim. Um agente de app muito bem construído, encaixado muito bem dentro do ambiente corporativo, é algo muito valioso e algo que provavelmente você já deve ter usado fora do agente de IA, ter usado algum agente de IA em alguma outra situação e você tem uma experiência totalmente distinta.

**[09:28]** Então nós vamos criar esse agente, ver vários exemplos e com certeza vai te abrir... uma série de ideias e possibilidades para que você possa criar os seus agentes e fazer coisas dentro da sua empresa.

---

← [Preparação do Ambiente de Desenvolvimento](../m01-introducao-ao-desenvolvimento-de/fc10-m01-a04-preparacao-do-ambiente-de-desenvolvimento.md) · [Criando Ambiente do Projeto](../m02-criando-primeiro-agente-de-ia/fc10-m02-a02-criando-ambiente-do-projeto.md) →
