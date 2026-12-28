---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Testes automatizados vs IA"
aula: 4
titulo: "Cobertura de código pode ser um vilão"
duracao: "02:51"
status: transcrita
conteudo_id: 17590
video_id: "48ef3891-8aea-4ce6-a733-120c683ff0f6"
temas: []
---

# Cobertura de código pode ser um vilão

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Testes automatizados vs IA](fc08-m06-testes-automatizados-vs-ia.md)

← [Definição e categorização de testes](../m06-testes-automatizados-vs-ia/fc08-m06-a03-definicao-e-categorizacao-de-testes.md) · [Testes desnecessários](../m06-testes-automatizados-vs-ia/fc08-m06-a05-testes-desnecessarios.md) →

## Resumo da plataforma

### Cobertura de código não mede proteção real
Cobertura de código indica quais trechos foram executados durante os testes, mas isso não equivale a proteger os comportamentos mais importantes do sistema. Um projeto pode exibir 80% ou 90% de cobertura e ainda deixar sem validação justamente os cenários em que uma regressão causaria mais dano. Retomando o risco de falsa sensação de segurança já discutido, a métrica vira um problema quando passa a ser tratada como prova de qualidade, e não como sinal auxiliar.

### Quando cobertura vira vilã
Cobertura se torna vilã quando deixa de ser observação e vira meta cega. Nesse cenário, a equipe passa a otimizar o número, e a IA responde exatamente a esse incentivo: ela produz testes suficientes para executar linhas e elevar a porcentagem, mesmo que o valor desses testes seja baixo. O resultado é uma suíte que parece saudável no relatório, mas continua fraca onde o sistema realmente é vulnerável.

### O efeito das porcentagens ao instruir a IA
Dizer para a IA “quero 80% de cobertura” é uma instrução quantitativa, não qualitativa. Como a IA tende a satisfazer o critério explícito que recebeu, ela prioriza caminhos fáceis de cobrir em vez de cenários arriscados, ambíguos ou menos óbvios. Por isso, trabalhar com porcentagens como comando principal costuma deslocar o esforço para o que é mensurável, não para o que é crítico.

### Testes bobos e validações sem valor
Testes bobos são testes que exercitam comportamentos triviais, previsíveis ou já garantidos pelo próprio framework, sem aumentar de forma relevante a confiança no sistema. Eles ajudam a inflar cobertura, mas não reduzem risco proporcionalmente ao custo que introduzem. Em front-end, isso aparece com frequência quando a IA gera testes unitários para partes que dificilmente seriam testadas isoladamente por terem baixa relevância prática.

### Edge cases e caminhos tristes
Os cenários que mais importam nem sempre são os fluxos felizes, e sim os edge cases e os caminhos tristes: entradas inesperadas, combinações raras, estados inválidos e falhas de integração. São esses pontos que costumam diferenciar uma suíte que apenas executa código de uma suíte que realmente encontra regressões. Se a cobertura alta não inclui esses comportamentos, o número comunica robustez sem entregar proteção equivalente.

### Custo operacional em CI/CD
Uma suíte cheia de testes de baixo valor não é neutra: ela consome tempo de processamento, aumenta a duração da pipeline e encarece a manutenção. O problema não é apenas ter muitos testes, mas pagar continuamente por execuções que pouco contribuem para detectar falhas relevantes. Quando a IA é orientada por metas ruins, ela pode ampliar esse desperdício em escala.

### Definir o significado de cobertura
Cobertura só é útil quando a equipe explicita o que considera coberto. Em vez de pedir uma porcentagem isolada, a orientação para a IA deve declarar quais comportamentos, riscos, fronteiras e exceções precisam ser protegidos. Lembra da categorização já estabelecida anteriormente: aqui ela serve como base para dizer não apenas quanto testar, mas o que precisa estar sob teste e por quê.

### Próximo passo: auditar valor, não volume
Depois de reconhecer que cobertura alta pode esconder lacunas importantes, o passo seguinte é verificar se os testes existentes fazem sentido e se as implementações realmente protegem o sistema. A análise deixa de ser “quantas linhas foram executadas” e passa a ser “quais riscos foram cobertos e quais continuam expostos”. É essa mudança de foco que prepara a auditoria prática de testes inúteis versus testes faltantes.

## Transcrição

**[00:01]** Bom, pessoal, voltando ainda então em relação a essa parte de testes. Acredite que isso é uma das coisas mais importantes, porque baseado nesses guias, nesses guidelines, você vai ter, como se diz, um framework completo de como que você consegue trabalhar com o IA orientado a testes também. Não tem como criar software sem testes, então vamos ver como que a IA consegue nos ajudar nesse processo. Então, a primeira coisa que a gente tem que tomar cuidado em relação a tudo isso é a parte de cobertura de código. Eu sei que cada empresa trabalha de uma forma diferente, tá? Tem muitas empresas que trabalham. Ah, eu quero 80% de cobertura de código. Ah, eu quero 50% de cobertura de código. O que eu tenho visto no mercado ultimamente é que essa porcentagem acaba não representando mais tanto a realidade do que realmente está sendo testado e com a qualidade que está sendo testado. Às vezes eu posso ter 80, 90% de cobertura de testes, mas coberturas muito bobas, fazendo validações que um próprio framework já faria.

**[01:05]** E agora, o ponto principal aqui é que a IA sempre tende a querer garantir aquela porcentagem de cobertura de código, principalmente os de unidade, em que algumas vezes eles jamais seriam testados individualmente por conta de relevância, principalmente quando a gente está falando ainda de front-end. Então, toma muito cuidado em relação à parte de cobertura de código. Tome cuidado em relação a números que você vai passar. Eu quero 80% de cobertura de código. Acredite, ele vai fazer 80% de cobertura de código, mas muitas vezes ele vai deixar um monte de código e um monte de situações, caminhos tristes não sendo pegos. Ou seja, aqueles edkeys, aqueles pontos que realmente os testes acabam fazendo a diferença. Então, a dica que eu dou aqui pra você daqui pra frente é Toda vez que você pensar em cobertura de código, quando você está falando com o IA, tente definir exatamente o que você representa em relação à cobertura. Eu evitaria trabalhar com porcentagens, mas, novamente, depende de cada empresa. Então, está aí apenas o meu alerta, porque a IA vai tender a cumprir essa porcentagem que era...

**[02:18]** ela vai cumprir de uma forma ou de outra, e daí você vai começar a ver que existem testes muito bobos que só vão fazer gastar mais tempo o processamento, a sua esteira, a iniciar e cedir, tá? Agora, um ponto importante é, entendido isso, como que eu consigo fazer uma verificação e implementações de testes de uma forma interessante e que faça sentido na hora que eu vou trabalhar com testes automatizados trabalhando com o IA? Então, no próximo vídeo, a gente vai falar especificamente sobre isso e tem bastante coisa que a gente vai ver de testes ainda nesse capítulo, então fica ligado!

---

← [Definição e categorização de testes](../m06-testes-automatizados-vs-ia/fc08-m06-a03-definicao-e-categorizacao-de-testes.md) · [Testes desnecessários](../m06-testes-automatizados-vs-ia/fc08-m06-a05-testes-desnecessarios.md) →
