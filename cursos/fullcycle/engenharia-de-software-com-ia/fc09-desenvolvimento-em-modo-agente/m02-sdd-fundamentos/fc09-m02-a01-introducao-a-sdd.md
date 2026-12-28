---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD - Fundamentos"
aula: 1
titulo: "Introdução a SDD"
duracao: "03:38"
status: transcrita
conteudo_id: 17765
video_id: "9f65f062-7724-462c-866b-7afd4837163e"
temas: []
---

# Introdução a SDD

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD - Fundamentos](fc09-m02-sdd-fundamentos.md)

← [Código-fonte (Harness)](../m01-material-e-codigo-fonte/fc09-m01-a02-codigo-fonte-harness.md) · [3 níveis do SDD](../m02-sdd-fundamentos/fc09-m02-a02-3-niveis-do-sdd.md) →

## Resumo da plataforma

### Spec-Driven Development como geração de sistemas a partir de especificações
Spec-Driven Development (SDD) é uma abordagem em que especificações e documentações deixam de ser apenas artefatos de apoio e passam a orientar diretamente a geração do sistema. O foco central está em transformar intenção, regras e estrutura em insumos utilizáveis por um agente de desenvolvimento com IA. Isso importa porque desloca parte do esforço da implementação manual para a qualidade da definição do que deve ser construído. Quando a especificação é boa, ela reduz ambiguidade e melhora a previsibilidade do resultado gerado.

### A zona cinzenta entre especificar e controlar o processo
Existe uma separação conceitual entre escrever especificações e controlar o comportamento do agente que as executa. Boundaries e harness representam esse conjunto de restrições, proteções e mecanismos de contenção colocados em volta do agente e do ambiente para limitar escopo, risco e liberdade operacional. Essa distinção é importante porque SDD não se resume a governança do agente: primeiro é preciso entender como especificar bem, depois como cercar a execução com controles adequados. Sem essa separação, é fácil confundir qualidade de especificação com qualidade de contenção.

### Foco inicial nas especificações, não nas restrições
No início da adoção de SDD, faz sentido isolar o problema principal: como estruturar especificações capazes de produzir software de forma consistente. Por isso, boundaries e harness podem ser temporariamente deixados de lado para que a atenção fique concentrada no formato, no conteúdo e no racional dos documentos gerados. Essa escolha reduz interferências conceituais e permite avaliar o valor da especificação em si. Depois que esse núcleo estiver claro, os mecanismos de controle passam a fazer mais sentido como camada complementar.

### SDD é amplo e depende do contexto de trabalho
SDD não é um protocolo único nem um processo fechado; ele varia conforme o fluxo do desenvolvedor, da equipe e da empresa. O nível de detalhe da especificação, a forma de decompor requisitos e o papel da IA no ciclo de entrega podem mudar bastante entre contextos. Essa flexibilidade é útil porque permite adaptar a abordagem ao ambiente real de desenvolvimento, em vez de forçar um modelo rígido. A consequência é que boas práticas precisam ser entendidas como princípios operacionais, não como receita universal.

### Skills próprias evitam dependência de framework
Uma forma prática de explorar SDD sem ficar preso a um framework específico é encapsular o fluxo em skills próprias. Essas skills funcionam como mecanismos reutilizáveis para orientar a geração de documentos, padronizar interações com a IA e criar exemplos controlados do processo. Isso facilita replicação, adaptação e experimentação no fluxo de trabalho de cada equipe. Em vez de depender da convenção de uma ferramenta externa, o time passa a controlar explicitamente como quer especificar.

### O valor está na estrutura e no racional da especificação
Gerar documentação com IA pode ser demorado e até parecer repetitivo, mas o ganho real não está no ato mecânico de produzir texto. O ponto decisivo é compreender a estrutura da especificação e o racional que sustenta cada parte do documento. Uma especificação útil organiza intenção, escopo e critérios de forma que o agente consiga operar com menos ambiguidade. Sem esse entendimento estrutural, a documentação vira volume; com ele, vira instrumento de construção.

### Dores recorrentes no uso de SDD
As principais dificuldades em SDD costumam aparecer quando o desenvolvedor tenta converter conhecimento implícito em instruções explícitas e operáveis. Ambiguidade, excesso de liberdade na interpretação e falta de consistência entre documentos tendem a degradar a qualidade do sistema gerado. Entender essas dores conceitualmente ajuda a antecipar problemas antes da execução e melhora a capacidade de adaptar a abordagem ao ambiente de trabalho. O resultado é um processo menos dependente de tentativa e erro.

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora que você já tem a base com o desenvolvimento com a IA, ou seja, entende como fazer um planejamento, fazer uma implementação, utilizar skills, trabalhar com MCP e tudo mais, a gente vai entrar agora numa nova seara aqui, que é pra gente falar sobre Spec-Driven Development, tá? E o principal ponto que eu quero alinhar aqui com vocês é que... Existe uma zona cinzenta entre o spec -driven development e como você vai domar, como que você vai colocar boundaries, como a gente chama de harness, em volta de todo esse processo. Então, primeiramente, o que eu quero fazer aqui, inclusive para introduzir todos esses conceitos para você, é já alinhar as expectativas para que você entenda o objetivo nosso nesse capítulo.

**[01:00]** O nosso objetivo vai ser que, através de especificações e documentações que a gente vai gerar, nós vamos ser capazes de gerar um sistema. Agora, a grande questão em relação a tudo isso é que, inicialmente, nós não vamos colocar, vamos dizer assim, boundaries, essas restrições. trabalhar com harness em volta ali do nosso agente, do nosso ambiente. O ponto principal aqui é que a gente consiga focar nas especificações e nos conceitos de spec-driven development. Um outro aspecto aqui é que você vai perceber que spec-driven development é algo extremamente amplo e extremamente...

**[01:48]** customizável de acordo com o fluxo do desenvolvedor, da equipe, da empresa. Então, para que a gente não fique atrelado a um determinado framework, o que eu fiz? Eu criei algumas skills. para que a gente tenha aqui os nossos próprios exemplos de spec-driven development. E, obviamente, eu vou compartilhar com vocês essas skills para que você consiga olhar, replicar, mexer e, quem sabe, colocar ali no seu fluxo de trabalho. Então, esse aí é um ponto super importante. Mas, também, ao mesmo tempo... Trabalhar com especificação, ficar gerando especificação. Muitas vezes, principalmente num curso, pode parecer algo muito maçante.

**[02:37]** Às vezes você me vê ali, sei lá, meia hora conversando com a IA para ela gerar uma determinada documentação. Então, eu vou mostrar como funciona o fluxo, a gente vai gerar um documento utilizando toda essa parte de SDD, mas em muitas partes nessa documentação, obviamente que eu vou dar um pause no vídeo para que a gente já tenha... a documentação pronta, senão a gente ia ficar uma hora apenas para gerar um documento. Mas o importante é que a gente consiga entender a estrutura dessas especificações, o racional por trás dela, e trazer pontos que eu vi ao longo do tempo, que são as maiores dores dos desenvolvedores quando eles vão trabalhar com o spec-driven development.

**[03:23]** Algumas dessas dores você vai entender... aqui conceitualmente, e provavelmente você vai conseguir levar para onde você estiver trabalhando. Fechou? Então, vamos nessa para a gente começar com o Spec-Driven Development.

---

← [Código-fonte (Harness)](../m01-material-e-codigo-fonte/fc09-m01-a02-codigo-fonte-harness.md) · [3 níveis do SDD](../m02-sdd-fundamentos/fc09-m02-a02-3-niveis-do-sdd.md) →
