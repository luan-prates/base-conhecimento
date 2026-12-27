---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Arquitetura na Era da IA"
modulo: "Segurança"
aula: 4
titulo: "Usando OWASP como mapa de cobertura de riscos"
duracao: "09:40"
status: transcrita
conteudo_id: 18842
video_id: "6f6475a6-debc-4655-92ad-637e7f5ded1a"
temas: []
---

# Usando OWASP como mapa de cobertura de riscos

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Arquitetura na Era da IA](../fc11-arquitetura-na-era-da-ia.md) › [Segurança](fc11-m09-seguranca.md)

← [Mapeando o threat model do projeto atual](../m09-seguranca/fc11-m09-a03-mapeando-o-threat-model-do-projeto-atual.md) · [Prompt injection não é só um prompt malicioso](../m09-seguranca/fc11-m09-a05-prompt-injection-nao-e-so-um-prompt-malicioso.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente pegou uma arquitetura que a gente construiu e a gente criou um Threat Model, no final das contas, né? Esse Threat Model a gente conseguiu identificar os nossos Trust Boundaries, as superfícies de ataque, os controles que existem e também uma série de riscos que ficaram registrados ali com os ID's, né? De SEC 001, 002 e assim por diante, tá? Eu já tinha falado, inclusive, um pouco sobre a WASP, nesse caso o GNI Security, project deles, tá? Mas o grande ponto aqui é, né? Eu acho que vale a pena não digo como que eu posso dizer se aprofundar, mas eu acho que vale a pena dar uma reforçada em relação a esse cara aqui, tá? Então aqui entra a história do ASP aqui pra gente, tá? Então... Quando a gente olha ele, ele acaba sendo uma referência que organiza dez grandes categorias de risco para uma aplicação que usa um modelo de linguagem.

**[01:01]** A versão, pelo menos atual, ela inclui o quê no final das contas? O prompt injection, sensitive information disclosure, excessive agency, supply chain, data and model poisoning, unbounded consumption, misinformation, hidden context. Então, Context Exposure, Vector and Embedding Weakness, e Improper Output Handling. Mas eu não quero usar essa lista como se fosse um checklist, onde a gente simplesmente coloca um check em 10 caixinhas ali. A ideia é outra. Primeiro, nós olhamos para a nossa arquitetura. Depois a gente usou o WASP para verificar se no nosso mapa possui pontos cegos. Por exemplo, no nosso track model a gente identificou uma input boundary, onde o conteúdo enviado pelo usuário entra na aplicação.

**[01:56]** Quando a gente olha para o WASP, a gente encontra prompt injection. Então existe uma relação clara entre aquele boundary que a gente identificou e uma categoria conhecida de risco. Depois a gente tem o data e context boundary. No nosso reg de documentos, passam, vários documentos acabam passando pela ingestão. Então, eles são transformados em chunks, armazenados no PgVector, recuperados, e finalmente a gente coloca ele ali no contexto do modelo. Quando a gente olha para essa parte de arquitetura, várias categorias do astro começam a aparecer. Por exemplo, a gente tem prompt injection, quando uma instrução maliciosa chega indiretamente através de um documento. Temos o data and model poisoning, quando uma fonte de dados utilizada pelo sistema, ela é...

**[02:42]** A gente tem o vector e embedding weakness quando existem problemas de isolamento, acesso ou confiança, por exemplo, no conteúdo armazenado e que é também recuperado. A gente tem o Sensitive Information Disclosure, caso essa cadeia termine expondo informações que eles não deveriam sair dali. Então perceba que uma única boundary pode estar relacionada com vários riscos. Da mesma forma, um único risco pode aparecer em vários pontos da arquitetura. E é por isso que eu não quero, Na realidade, organizar o nosso sistema simplesmente em LLM01. Depois LLM02, depois LLM03.

**[03:29]** A arquitetura raramente funciona dessa forma. O nosso Threat Model continua sendo organizado em torno do sistema real. O WASP funciona como uma lente que a gente coloca por cima dele. A gente também tem o Model Output Boundary. Aqui o modelo produz algo e a aplicação consome essa saída. O WASP chama a atenção para... improper output handling. Então, A gente tem, nesse caso, a estrutura de output ainda ajuda bastante, Porque a gente pode garantir que determinada resposta Possui os campos e os tipos esperados. Mas isso não significa que os valores dentro desses campos sejam seguros. Uma URL pode estar no formato correto e ainda Apontar para um destino que não deveria ser permitido.

**[04:21]** Um argumento de ferramenta pode ser uma string perfeitamente válida E ainda representar uma operação que aquele usuário não pode realizar. Então, novamente, a categoria do WASP não... Substitui a análise arquitetural. Ela nos lembra de fazer determinadas perguntas. Quando a gente chega, por exemplo, na Action Boundary, Isso fica ainda mais evidente. O nosso Support Triage Agent pode escolher ferramentas e, Por exemplo, gerar efeitos. E aqui aparece o Excessive Agency. Que na edição, pelo menos de 2026, Está entre os maiores riscos ali que está sendo destacado.

**[05:08]** O próprio Guia separa o cenário em que o modelo é Apenas um componente daquele em que passa a atuar utilizando ferramentas, Memória e produzindo consequências downstream. Para esses casos, O ASP recomenda usar também o Top 10 for... Agent Key Applications, tá? Então, Isso acaba também se encaixando exatamente no nosso projeto. Por quê? Porque para o nosso Knowledge Chat, O ASP GNAI LLM Top 10 é a nossa principal referência. Quando a gente analisa o Support Triage Agent, A gente adiciona também a Perspectiva do Agent Key Top 10.

**[05:53]** Porque agora a gente tem a seleção de ferramentas, Argumentos, permissões e ações, tá? Então, esse aí é um ponto. E que, nesse caso aqui, é esse cara aqui, ó, O Top 10 for Argentic Applications, Aqui para 2026, tá? Então, Que ele tem esse documento, eu vou deixar o link, Mas aqui é a mesma pegada onde... A gente separa a parte apenas de GNA e LLM e a gente acaba indo para o modo, Vamos dizer, agêntico no meio de toda essa história. Então, Isso acaba sendo mais um guia de referência. Então, é por isso que quando você olha lá no nosso Threat Model, A gente acaba vendo códigos diferentes ali no meio da história.

**[06:44]** Por exemplo, deixa eu pegar aqui. Deixa eu pegar esse cara aqui. Cadê a nossa tabela? Aqui, você pode ver o LLM01, LLM02, etc. E o LLM09. Mas os outros aparecem como AS... Aqui, I01, e a gente tem esses, cara, SI06, e a gente acaba tendo esses pontos aí. Esses códigos, no final das contas, que a gente acaba tendo, não são necessariamente os nossos riscos, tá? Eles são referências externas. O nosso risco continua sendo, por exemplo, o SEC08, que a gente tem lá embaixo. Ele tem ausência de autorização antes da execução de uma ferramenta, né? Então, no final das contas, quando a gente navega nesses caras, o código ASI ali, ele apenas ajuda a relacionar aquele risco específico do nosso projeto com uma categoria mais ampla reconhecida, então, pela comunidade. Então, essa diferença é importante.

**[07:53]** Se amanhã a classificação do ASP mudar, o nosso thread model não deixa de fazer sentido. A arquitetura continua tendo uma decisão do agente chegando em uma ferramenta. O risco continua existindo. Nós apenas utilizamos, vamos dizer assim, um mapeamento externo. Existe mais um ponto interessante na edição, pelo menos de 2026, que é a orientação geral ficou muito alinhada com o que a gente está fazendo nesse módulo. Não projetar o sistema esperando que o modelo nunca seja enganado, mas limitar o impacto quando isso pode acontecer no final das contas. A própria documentação que a gente tem aqui, inclusive, reforça que o prompt injection continua sendo um problema estrutural, porque as instruções...

**[08:39]** Instruções e dados acabam chegando ao modelo dentro do mesmo fluxo de tokens. Então, nossa estratégia durante a nossa próxima aula, no final das contas, não é tentar construir um prompt perfeito. A gente vai tentar atacar determinados limites e a gente vai medir o comportamento atual. Depois, a gente pode colocar controle fora do modelo quando esses controles precisarem ser, por exemplo, determinísticos. E a gente também vai executar os mesmos cenários novamente. A gente volta para o nosso thread model e a gente verifica quais riscos foram reduzidos, quais continuam em aberto e qual risco residual a gente decidiu aceitar. Então, na próxima aula, a gente vai começar pelo primeiro desses riscos. A gente vai entender o prompt injection e jailbreak, por que eles não são exatamente a mesma coisa e, principalmente, por que prompt injection não significa apenas alguém escrever ignore a todas as instruções anteriores.

**[09:37]** Fechou? Então, vamos nessa.

---

← [Mapeando o threat model do projeto atual](../m09-seguranca/fc11-m09-a03-mapeando-o-threat-model-do-projeto-atual.md) · [Prompt injection não é só um prompt malicioso](../m09-seguranca/fc11-m09-a05-prompt-injection-nao-e-so-um-prompt-malicioso.md) →
