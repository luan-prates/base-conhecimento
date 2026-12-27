---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - RPI & Frontend"
aula: 10
titulo: "Estratégias de testes no front-end que iremos usar"
duracao: "09:24"
status: transcrita
conteudo_id: 17948
video_id: "92982687-89b9-42b9-9ce8-e4a88d9ef517"
temas: []
---

# Estratégias de testes no front-end que iremos usar

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - RPI & Frontend](fc08-m10-projeto-pratico-workflow-base-rpi.md)

← [Criando fundação de IA para o Next.js e atualizado do Nest.js](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a09-criando-fundacao-de-ia-para-o-next-js-e.md) · [Defindo instrução de testes no CLAUDE.md](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a11-defindo-instrucao-de-testes-no-claude-md.md) →

## Resumo da plataforma

### Definição explícita da estratégia de testes
Uma fundação de IA para front-end precisa de uma estratégia de testes definida antes da implementação. Sem isso, a automação não consegue se autovalidar, não sabe se o front-end respeita o contrato do back-end e tende a gerar testes superficiais ou inconsistentes. O problema não é apenas escolher ferramentas, mas fixar a dinâmica: o que testar, em que camada testar e contra qual tipo de backend testar.

### Impacto da arquitetura do Next.js nos testes
No Next.js, a estratégia muda porque a aplicação pode operar apenas como front-end no browser ou também expor backend próprio. Retomando o BFF já contextualizado no capítulo, o front-end pode chamar rotas internas do Next, e essas rotas chamam o Nest.js. Isso cria uma decisão importante: testar a borda HTTP dessas rotas ou testar diretamente as funções que implementam esse comportamento.

### Separação por tipo de teste
Componentes e páginas continuam com testes de unidade e integração no front-end. A diferença aparece no BFF: em vez de tratar tudo como teste HTTP, a escolha aqui é invocar diretamente as funções que expõem as rotas internas. Essa abordagem reduz complexidade operacional e evita transformar testes de comportamento local em testes de infraestrutura.

### API real versus API fake
Testar contra a API real exige subir aplicação, containers, dados de teste e sincronizar dependências externas. Quando isso não está claramente definido, parte dos testes faz mock, parte tenta chamar serviços reais, e o resultado é lentidão, ambiguidade e baixa confiabilidade. A opção adotada aqui é usar uma API fake, justamente para estabilizar o fluxo de testes e reduzir custo de execução.

### OpenAPI como fonte de verdade do contrato
Retomando o OpenAPI JSON já estabelecido anteriormente, ele passa a ser a base tanto para consumo do front-end quanto para os testes. A definição `openapi.definition.test` dentro do Next permite que chamadas usem tipagem forte, com interfaces e tipos coerentes com o contrato real. Isso reduz divergência entre implementação, mock e validação, porque campos, formatos e estruturas deixam de ser inferidos manualmente.

### Vitest para unidade e integração
Vitest é a ferramenta escolhida para os testes de unidade e integração do front-end. A padronização importa porque evita misturar frameworks sem necessidade e dá previsibilidade ao workflow automatizado. No caso do BFF, o mesmo Vitest cobre os testes chamando a função diretamente, sem passar por HTTP.

### Playwright para E2E
Playwright cobre os testes end-to-end, validando o comportamento da aplicação em execução. A escolha aqui é usar a ferramenta instalada diretamente na máquina, o que simplifica o uso e traz benefícios operacionais no fluxo local. Ainda assim, existe a possibilidade de executar em container, especialmente quando o ambiente exigir maior padronização.

### API fake sincronizada com o contrato
A API fake não pode ser um mock arbitrário; ela precisa permanecer sincronizada com o OpenAPI. Ferramentas como MSW permitem criar handlers que replicam o comportamento esperado de endpoints como autenticação e login sem depender da API real. O ganho está em velocidade com fidelidade: os testes ficam baratos de rodar, mas continuam ancorados no contrato oficial.

### E2E também usando API fake
Mesmo nos testes E2E, a escolha é manter a API fake. Isso acelera a suíte e evita que a validação da interface dependa da disponibilidade do backend real ou de dados externos instáveis. A condição para isso funcionar é a mesma das demais camadas: a API fake precisa espelhar o contrato com rigor suficiente para que o teste continue significativo.

### Automação adicional com Playwright MCP
Depois da suíte principal estar estruturada, o Playwright MCP pode atuar como etapa adicional de exploração automatizada. Ele navega pela aplicação, exercita fluxos e pode sugerir ou criar novas variações de teste além das previstas inicialmente. Esse uso não substitui a estratégia principal; ele amplia a cobertura sobre uma base já padronizada por contrato, ferramentas e camadas de teste.

## Transcrição

**[00:00]** Nesta aula, nós vamos cuidar da parte de testes da nossa fundação de A para o front -end. E também aqui é uma preocupação importantíssima, porque se nós não dermos o guia de como que ela vai criar os testes, qual vai ser a dinâmica, os tipos de testes a serem criados, ela não vai conseguir se auto -validar. ela não vai conseguir saber se o que está sendo feito no front -end está seguindo o contrato do back, e ainda pode criar um monte de testes que não vão testar nada. E ainda mais no caso do Next .js, que nós temos uma peculiaridade nele.

**[00:48]** Nós temos a parte do front -end, que obviamente nós estamos usando ele por conta disso. Mas nós temos o back -end dele. E existem muitas formas de trabalhar com ele. Eu posso trabalhar apenas usando a parte front -end dele, aí ele se tornaria um single page application. Então, as chamadas que iriam acontecer para o back -end iriam aqui do browser. Agora, se eu trabalho com o back -end, às vezes eu posso trabalhar misto também, diante do que eu vou falar agora. Mas considerando que nós temos aqui o backend mesmo, temos aqui o nest .js. O frontend pode chamar o próprio back e aí o back chamar o nest .js. Então aqui nós temos um backend for frontend, o nosso tão famoso BFF.

**[02:01]** Então, dessa forma, aqui no front -end eu poderia ter testes de unidade, testes de integração para os componentes e páginas. Mas, e aqui? Eu vou fazer testes de HTTP ou vou fazer a invocação das funções que vão expor essas rotas? Porque aqui nós vamos ter também uma API REST. Então, vamos usar HTTP ou função. Vamos usar vtest. supertest, playwright.

**[02:47]** Existem várias formas. E na hora que eu criar esses testes, eu estou fazendo uma chamada que vai fazer... Eu tenho aqui um barra login. Tenho aqui um barra. Vai ser assim, barra API, barra login. Então, esse API, barra login, vai fazer a chamada prologin do Nest. Quando eu for criar o meu teste, eu vou ter que levantar a aplicação do Nest. ou eu vou usar uma API fake. Então vai ser app real ou API fake. Tudo isso muda a forma de trabalhar. Se você não define isso, pode ser que em alguns momentos ele moque o seu teste, outros ele tente fazer a chamada, aí ele vai ter que levantar o container, o container não está pronto, não tem dados de teste, ele vai fazer isso a cada teste, você vai perder um monte de tokens, e aí alguns testes não passam, alguns testes não vão ser criados.

**[03:48]** como deviam, porque ele está preocupado apenas em fazer o comportamento básico. Então, o que nós vamos fazer aqui vai ser o comportamento de uma API fake. Dado que nós temos o OpenAPI JSON, nós vamos criar dentro do Next uma API, OpenAPI.definition.test. Então, todas as chamadas vão usar uma tipagem forte. Então, quando ele fizer uma chamada, sempre aqui usando as informações, ele vai ter todas as interfaces e tipos, saber se o campo é inteiro, etc, etc, etc.

**[04:37]** Na hora dos testes, nós vamos trabalhar no front-end com o Test de uma forma geral. Então, aqui vai ser um Test tanto para integração quanto para teste de unidade. Para testes E2E... que até nós não falamos aqui. Vamos usar o Playwright que nós vimos falando muito aqui nessa disciplina. Vamos usá-la de uma forma direta, utilizando a própria ferramenta instalada na máquina, porque nós vamos ter certos benefícios, mas daria também para poder fazer uma escolha de rodar dentro de um container. E até no caso de você ir pronunciar, seria recomendado trabalhar dessa forma. Então, aqui nós fechamos.

**[05:28]** Agora, quando eu for fazer os testes, eu não vou fazer teste de HTTP, porque como eu vou ter uma API fake, eu vou chamar a função direto, e aí a função chama a API fake. Então, no teste, vai ser com o Test também, apenas, como nós já vamos ter ele. Mas, e a API fake, como que nós vamos fazer? A API fake tem que estar sincronizada. Então, ela vai também usar as definições do OpenAPI. E nós vamos pedir para a IA criar isso. Existem algumas alternativas, como o MSW, dentre outras, que vão permitir que a gente crie ali os handlers. Eu tenho lá o ALF, aí eu tenho o login, e o login faz tais coisas.

**[06:25]** Nós vamos replicar esse comportamento e vai ser muito barato de fazer os testes. Essa aqui é uma escolha de arquitetura. Você vai querer fazer os seus testes batendo na API real ou não. Isso depende do projeto. A vantagem de você ter uma API fake é justamente a velocidade. Se você consegue manter um contrato, ter uma forma de espelhar a API real, mantendo fidelidade, dando realmente uma ênfase para que essa API fake seja fidedigna mesmo, aí os seus testes vão valer a pena. Então, até mesmo aqui no Playwright... Quando nós estivermos utilizando aqui o E2E, nós vamos também utilizar essa API fake.

**[07:17]** E depois também nós podemos usar, nós já mostramos isso aqui na disciplina, como uma ferramenta, como uma etapa adicional, podemos usar o Playwright MCP, ele vai navegando, e aí eu rodaria os dois projetos, ele poderia até criar mais testes. Inventar mais outras variações que nós não testamos. Aí o céu é o limite do que poderia ser feito. Mas o que eu quero deixar como lição aqui nessa aula é justamente que nós Temos que testar o nosso front-end. E são várias perguntas que estão no ar. Se nós não tivermos uma definição e amarrarmos todo esse processo de testes, para que ele fique bem feito e de fato consiga ver se o front-end está funcionando, nós teríamos aqui possibilidades infinitas para devagar, para gerar ambiguidade, para não testar nada e para criar um monte de coisas que na verdade não conferem se a aplicação está funcionando ou não.

**[08:28]** Veja, eu tenho dois lados, como que eu vou testar um, como que eu vou testar o outro, se vai ser API real, quais as ferramentas que vão estar envolvidas, como que eu vou fazer um mock. Então, eu estou indo para o caminho do contrato, que é um caminho muito usado por muitas empresas. Então, na próxima aula, nós vamos fazer algumas atualizações no CloudMD para deixar claro essas definições. Isso faz parte da fundação de A. Olha aí, A. Nós vamos utilizar uma API fake construída como MSW, para testes E2E vai ser Playwright, para os outros vai ser VTest. Para o BFF nós vamos fazer a chamada da função direto, não vai ser um HTTP. Então, na hora que ela vai testar, na hora que ela vai criar diante de todo o nosso workflow, ela já tem todo o direcionamento que nós definimos.

---

← [Criando fundação de IA para o Next.js e atualizado do Nest.js](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a09-criando-fundacao-de-ia-para-o-next-js-e.md) · [Defindo instrução de testes no CLAUDE.md](../m10-projeto-pratico-workflow-base-rpi/fc08-m10-a11-defindo-instrucao-de-testes-no-claude-md.md) →
