---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Agentes com IA"
modulo: "Final"
aula: 2
titulo: "Dicas de desenvolvimento de agentes usando IA"
duracao: "11:07"
status: transcrita
conteudo_id: 18580
video_id: "00bac81f-6612-4198-b9f7-f9216960ac32"
temas: []
---

# Dicas de desenvolvimento de agentes usando IA

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Agentes com IA](../fc10-desenvolvimento-de-agentes-com-ia.md) › [Final](fc10-m06-final.md)

← [LangChain e LangGraph](../m06-final/fc10-m06-a01-langchain-e-langgraph.md) · [Conclusão](../m06-final/fc10-m06-a03-conclusao.md) →

## Transcrição

**[00:00]** Nesta aula, eu quero falar sobre, agora, codificação com IA, porque agora que nós já aprendemos, nós já podemos usar um agente de IA de desenvolvimento para desenvolver os nossos agentes de IA, mas nós devemos tomar alguns cuidados. Quando nós estamos trabalhando com ADK, Lengraph, Lengchain ou N outros que já existem no mercado, nós temos que entender que os melhores modelos podem estar treinados ou não com as últimas versões. Nós não sabemos. E isso traz um risco, porque se você está utilizando uma última versão de um framework de agente de IA, você pede para o agente de IA de desenvolvimento criar as coisas para você, ele pode criar as coisas de forma incorreta, utilizando...

**[00:56]** coisas depreciadas. Então, vem todas aquelas dicas de você criar a sua fundação de IA, criar os Harners, para que você evite problemas. São os trade-offs que nós vamos ter que lidar. Ou a gente está treinado com versões mais antigas, ou às vezes nem está treinado. E nós vamos ter que contorná-lo, controlar a LLM para que ela crie as coisas de forma correta. Na documentação do ADK, nós temos essa parte de coding, o IFAI, que ele dá algumas dicas de como você pode melhorar a sua experiência com a sua ferramenta de desenvolvimento. Ele fala sobre o agent CLI, que é um CLI que te ajuda a fazer o scaffold de um projeto, fazer build, test, evaluate, nós não vimos no curso, mas também recomendo que você dê uma olhada nele.

**[01:45]** Tem a documentação acessível via MCP e um índice que nós podemos pegar aqui da própria documentação, que aí a... Qualquer LLM vai entender o que ela tem que pesquisar, aonde que ela tem que pesquisar. Mas o que eu recomendo a princípio é que você faça o uso dessa skill que está aqui no Skills.sh. Você pode simplesmente pesquisar ADK. O primeiro resultado é o mais conhecido. Rode esse comando aqui no terminal e escolha qual é a sua ferramenta. Como ele já identificou aqui que eu tenho o Cloud Code. Eu quero só no projeto, quero copiar todos os agentes.

**[02:36]** Então, temos aqui essa parte do código, que vai falar sobre essa estrutura do ADK, questão das pastas, como criar os agentes e, obviamente, a parte do workflow que nós vimos anteriormente. Então, essa skill aqui é a skill para codificação. Mas existem outras skills também para você poder criar scaffold e outras coisas que estão nesse Agents. CLI. Você pode ler um pouco mais sobre ele.

**[03:24]** Tem um comando inicial, você pode fazer que é esse aqui, que ele instala outras skills, cria um ambiente melhor. Aqui eu só dou um aviso para que você use a opção menos --workspace. para que ele coloque as coisas dentro do seu projeto e não faça global, porque se você rodar esse comando, ele vai instalar outras skills, vai ficar tudo global. Eu prefiro fazer sempre no meu projeto quando eu estou trabalhando com isso. Você coloca também sua Gemini API Key, aí tem como até você rodar os agentes sempre por essa opção. Vamos falar sobre... Cadê a minha documentação que eu perdi? Aqui. Na verdade, aqui.

**[04:15]** A outra opção que nós temos é trabalhar com o acesso à documentação através de um servidor MCP. Então ele mostra aqui como configurar com anti-graft, cloud code. Recomendo sempre que você faça configuração local, se você não trabalha só com ADK, esse MCP só fica disponível nos seus projetos, tem o cursor também e outras tools, você consegue configurar em qualquer lugar. Isso aqui é uma boa opção justamente para poder contornar essa situação que nós estamos falando, dos agentes de ar não estarem devidamente adaptados às últimas versões. Então você cria o seu arquivo de memória principal de qualquer ferramenta, por exemplo, o meu CloudMD, e aí você fala que não pesquise na internet sobre o ADK.

**[05:08]** Sempre use o MCP do ADK. Então ele sempre vai fazer essa pesquisa dessa forma. Pode ser que em algum momento você queira pesquisar, você poderia até deixar só pesquisar se eu autorizar ou se eu falar sobre isso. Então isso é interessante. Nós vemos aqui que ele vai apontar para esse índice, que é a outra opção que ele está dizendo, se eu quisesse até, sem usar o MCP e pedir para ele pesquisar alguma coisa na documentação, Seria interessante pegar esse link e falar assim, olha, eu quero pesquisar aqui sobre o workflow, então esse aqui é o índice da documentação, me fale mais sobre ele. Então seria interessante passar isso aqui para que você não precisasse passar o ADK Web e ele descobrisse, ou ficasse navegando desnecessariamente pelo HTML até que ele encontre alguma coisa.

**[06:03]** Então essa opção, ela seria uma opção oficial para a história do ADK. Mas nós temos também a outra opção, que é o Contact7, que é um serviço de documentação que nós conectamos via MCP. Então, por exemplo, tem o ADK aqui? Tem, ele está atualizado faz um mês. Tinha uma época que ele não estava sendo tão atualizado assim, então você pode configurar o Contact7 e colocar ali nos seus arquivos de instrução para ele sempre se basear e pesquisar. Focado na versão que você está, muito importante, se você está na 2.0 alguma coisa, sempre pesquisando, ainda mais, colocar somente 2.0 não é legal.

**[06:50]** porque se você estiver na versão 2 .0 alguma coisa, e tem muitas correções, muitas diferenças, então frisar ali a versão é essencial. Então, eu não tenho trabalhado ultimamente com o Contact 7, nem mesmo com o MCP para poder fazer essa consulta, porque como eu já tinha falado durante a disciplina, às vezes a documentação não é atualizada com tanta frequência. E aí você está pegando uma versão muito nova, uma release, um patch que foi lançado, e você precisa que o seu agente de IA leia o código -fonte, esteja ali com o código -fonte debaixo do braço. Então, o que eu tenho preferido fazer, essa é a outra dica, então eu vou até falar para...

**[07:38]** o lane chain e o lane graph também, é colocar a documentação na sua pasta docs. Sempre você vai conseguir pegar essas documentações que vão estar no GitHub. E a documentação aliada ainda com o código -fonte, porque aqui eu tenho o código -fonte do Python, apesar que do ADK do Python, você tem ali o venv, na verdade eu acho que eu até tinha excluído o venv daqui, eu acabo tendo isso no venv. Mas, enfim, se você quiser colocar o código -fonte aqui também como referência, a questão é você colocar como referência tudo isso e colocar nas suas instruções. Olha, então, no ADK Docs, documentação, no ADK VM, mais o caminho até o ADK, o Google ADK, código -fonte, sempre consulte aqui.

**[08:54]** para você poder saber tudo o que você precisa. Então, evite a internet, etc. Então, essas dicas são cruciais para que você tenha um bom resultado com o seu agente de desenvolvimento. E acredite, eu já experimentei muitas alternativas e essa aqui, para mim, é a melhor. E acaba sendo mais benéfico que o MCP no sentido de você ter a confiabilidade local com o MCP. Ele sempre vai fazer a chamada, pode demorar um pouco mais, apesar que pode gastar menos tokens, porque ele acaba fazendo pesquisas mais diretas, mas às vezes essa pesquisa mais direta pode não ter todo o contexto que você precisa para a IA poder te dar a melhor resposta para que você faça o seu desenvolvimento. Então, recomendado, você pode fazer da maneira que você quiser, mas...

**[09:54]** Quero informar que esse é o melhor resultado que eu tenho no momento. Então, dessa forma, você vai ter uma boa experiência. Sempre também busque skills ou crie skills para que você reforce boas práticas ou determinados comportamentos. Não se limite apenas às skills da sua ferramenta. Buscou, viu lá que o LinkedIn tem skill. Mas eu sei que eu tenho aqui o comportamento... Vamos pegar o caso do ADK. Nós sabemos que tool confirmation com workflow, nesse momento, não é suportado. Então, Isso aqui poderia virar instrução no Cloud MD? Sim, mas dependendo da situação, nós podemos criar skills para ter ali uma base e não carregar muita coisa.

**[10:48]** Se você começa a ter muitas informações... O seu arquivo de memória, porque a ideia é que esse arquivo aqui, um CloudMD como esse, seja pequeno. Então, essas são as dicas para que a gente consiga desenvolver bem com IA os nossos agentes de IA.

---

← [LangChain e LangGraph](../m06-final/fc10-m06-a01-langchain-e-langgraph.md) · [Conclusão](../m06-final/fc10-m06-a03-conclusao.md) →
