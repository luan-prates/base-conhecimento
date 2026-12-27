---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Testes e Evaluation em Arquiteturas com IA"
aula: 6
titulo: "Testes de contrato"
duracao: "04:48"
status: transcrita
conteudo_id: 18785
video_id: "96dd64e3-aed9-4c50-88f9-8764bae57c99"
temas: []
---

# Testes de contrato

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Testes e Evaluation em Arquiteturas com IA](fc11-m08-testes-e-evaluation-em-arquiteturas-com.md)

← [Testes determinísticos em aplicações com IA](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a05-testes-deterministicos-em-aplicacoes-com-ia.md) · [Evaluation por componente](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a07-evaluation-por-componente.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Então, se você olhar aqui, eu criei basicamente dois arquivos, mas um deles apenas envelopa os meus testes, mas aqui que eu criei que você dê uma olhada, tá? Eu criei basicamente, eu acredito que foram 13... casos de teste aqui para a gente, tá? Mas o ponto principal de tudo isso, é isso que eu quero que você leve em consideração, esses testes são testes de contrato, tá? Para API HTTP e também eu criei um pipeline fake para a gente fazer esse teste. Por que esse cara, nesse caso, para a gente, ele é importante? Porque com esse teste sendo determinístico, eu consigo, por exemplo, testar a estrutura do meu dataset corretamente.

**[00:47]** E não apenas, ah, se existe um arquivo, como a gente fez um teste antes, a gente mudou o arquivo MD para ele pegar. Isso também é importante, mas a gente tem regras de negócio que para a gente são importantes. Se eu rodar aqui, por exemplo, acho que é Python, "-m", pytest. Aqui, você vai ver que os meus testes aqui vão rodar, 13 caras passaram, bonitinho aqui para mim. Agora, se você olhar, por exemplo, o nome dos meus testes, deixa eu dar um "-v", você vai perceber que cada teste meu tem uma intenção. Então, por exemplo, teste dataset has no errors. Teste dataset... That covers answerable cases. That covers refusal cases. O esclarecimento, se tem a parte de health, se ele possui, se o teste...

**[01:43]** Answer possui os sources, se o refusal não tem source, se o esclarecimento não tem source, se o debug está sendo retornado quando está sendo pedido, se ele está aparecendo quando ele não está solicitado, se o re-rank é falso quando ele bate ali no pipeline e se tiver alguma questão em branco ou até etc, ele acaba conseguindo passar. Por que isso aqui para a gente é importante? Porque tudo isso que eu estou fazendo, ele está testando o contrato nosso. E aí, a gente sai daquela coisa de eu não preciso chamar a minha LLM. Então, se eu descer, por exemplo, o meu Docker Compose, meu banco de dados e tudo isso, tudo isso vai ser... independente. Por quê?

**[02:28]** Porque aqui eu estou simplesmente colocando um pipeline fake para a gente conseguir rodar esses testes, mas o mais importante de tudo isso aqui é que, de fato, eu não estou testando se a resposta foi boa ou se qualquer coisa foi relevante ou não. Eu simplesmente estou testando o contrato. Se esses contratos não passam, com certeza, na hora que eu estiver lá no meu pipeline, no meu pipeline não, lá nos meus datasets com Langfuse, tentando fazer LLMS Judge, tudo aquilo vai estar contaminado porque eu... não tenho essas informações de forma clara e intencional. Então, novamente, tudo que eu estou dizendo aqui para você é intencionalidade. Os nossos testes automatizados, simples com PyTest, você pode fazer com a linguagem de programação que você está usando, ele consegue fazer validação determinística.

**[03:20]** E muitas vezes essa validação determinística, ela consegue economizar muito dinheiro para a gente. Por quê? Porque se a gente fosse fazer essas validações com LLM, ia demorar muito mais, ia custar muito mais, e às vezes a gente não ia ter esse resultado. A mais, B é igual a C, por exemplo. Porque esse teste determinístico, ele ajuda nisso e a gente vai falar em seguida sobre tudo isso, tá? Então, tenho testes automatizados, mas a grande sacada é que ele está testando isso, usando o nosso dataset como base, mas principalmente, né? A gente consegue testar isso contra a API, que vai ser o que vai responder ali para o usuário final, mas obviamente sem passar pelo pipeline completo, sem precisar bater em nenhuma LLM. Fechou? Então, essa que é a ideia, aqui eu tenho a pergunta, a resposta, a refusal e a clarification que eu uso como base aqui para a gente fazer esses testes ali. Ou seja, eu estou simulando aqui para mim todo esse dataset, mas basicamente eu estou trabalhando...

**[04:19]** em cima dessas possibilidades para garantir que essas regras de negócio estejam certinhas aqui. Se você olhar, eu tenho informações com o Nando Debug, o resultado da pergunta, quando está acontecendo o Refusal, ou seja, basicamente como é que estão saindo as saídas que eu estou precisando. Fechou? Depois você olha com calma, tudo isso vai estar no repositório, mas o ponto é que a gente vai falar cada vez mais também sobre testes determinísticos. Um abraço!

---

← [Testes determinísticos em aplicações com IA](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a05-testes-deterministicos-em-aplicacoes-com-ia.md) · [Evaluation por componente](../m08-testes-e-evaluation-em-arquiteturas-com/fc11-m08-a07-evaluation-por-componente.md) →
