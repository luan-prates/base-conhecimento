---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Desenvolvendo projeto prático"
aula: 2
titulo: "Gerando arquivo de tracking"
duracao: "03:05"
status: transcrita
conteudo_id: 17976
video_id: "11bb837e-f0d5-455d-b154-e7c8ef14cdc7"
temas: []
---

# Gerando arquivo de tracking

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Desenvolvendo projeto prático](fc09-m08-desenvolvendo-projeto-pratico.md)

← [PDR Writer e Tracking](../m08-desenvolvendo-projeto-pratico/fc09-m08-a01-pdr-writer-e-tracking.md) · [SpecWriter na prática](../m08-desenvolvendo-projeto-pratico/fc09-m08-a03-specwriter-na-pratica.md) →

## Resumo da plataforma

### Geração do arquivo de tracking a partir do PRD
O `PRDProgress.json` é gerado a partir do PRD existente, sem necessidade de recriar o documento inteiro. Essa separação permite reaproveitar a especificação já pronta e produzir apenas o artefato operacional que organiza a execução do projeto. Em vez de repetir o fluxo completo, o comando pede explicitamente a leitura do PRD e a geração somente do JSON de tracking. Isso reduz retrabalho e mantém consistência entre planejamento e acompanhamento.

### Papel específico do PRD Writer neste fluxo
Retomando o PRD Writer já apresentado, a mudança relevante aqui é que a skill passa a gerar `PRDProgress.json` por padrão. O valor dessa alteração não está em redefinir o PRD, mas em transformar as features já descritas em uma estrutura rastreável para execução. A skill continua próxima da versão anterior, porém agora produz um artefato intermediário que conecta especificação e controle operacional. Esse detalhe muda o fluxo prático de uso, porque o acompanhamento deixa de depender de texto livre.

### Prompt para gerar apenas o tracking
O comando `/prd writer` pode receber o PRD e uma instrução direta como: gerar o arquivo JSON de tracking do projeto com base nas features. A exigência central é que a skill interprete o PRD existente e devolva apenas o arquivo de progresso, sem regenerar o PRD completo. Essa abordagem é útil quando o planejamento já está estabilizado e o objetivo passa a ser controlar implementação. O ganho está em especializar a saída para a etapa atual do processo.

### Estrutura produzida no `PRDProgress.json`
O arquivo resultante organiza as features com status inicial `pending`, nomes, dependências e agrupamentos como tags de domínio ou áreas funcionais. No exemplo, aparecem categorias como `background processing`, `pipeline` e `video player`, além da organização em waves e do total de 12 features. Essa estrutura transforma o conteúdo narrativo do PRD em itens discretos e acompanháveis. Com isso, o projeto passa a ter uma representação mais adequada para coordenação entre etapas e agentes.

### Controle de fluxo no Harness
Lembra do tracking já usado para acompanhar progresso? Aqui ele ganha uma função mais operacional dentro do Harness: restringir o agente ao escopo da feature correta. Quando o progresso está explicitado em JSON, fica mais fácil evitar que o agente avance para outra frente antes da hora ou misture responsabilidades. O arquivo funciona como um mecanismo simples de contenção e direcionamento. Esse controle é especialmente útil quando vários agentes passam a interagir com o mesmo projeto.

## Transcrição

**[00:01]** Bom, pessoal, seguinte, na tela aqui do meu computador, se você olhar, eu tenho exatamente o PRD que a gente utilizou da última vez. Por que eu estou dizendo isso? Para que a gente consiga, inclusive, comparar um projeto com outro e também para não sair criando nada do zero, porque não faz sentido. Então, o que acontece aqui? Eu tenho aquele PRD que a gente criou, mas se você olhar agora aqui, você vai ver que eu tenho diversas skills e a gente vai falar de cada uma delas depois. Mas a gente vai focar nessa aqui, que é o PRD Writer, que é aquela skill que eu acabei falando para vocês. Ela não muda absurdamente, mas você vai perceber que, por padrão, ela vai gerar um PRD Progress .json aqui. Então, isso aí é um ponto importante.

**[00:48]** São algumas fases que ela tem. Não mudou muito, mas a principal alteração... É para essa mudança. Obviamente que eu não vou ficar lendo. Palavra por palavra aqui na skill. Mas é importante que você saiba. Que a gente tem essa diferença. Então aqui na frente. De todo mundo, vamos dizer assim. O que eu vou pedir aqui para ela fazer. Eu vou fazer o seguinte. Eu vou colocar /prd writer. E eu vou colocar assim. Eu vou colocar o meu PRD. E eu vou colocar assim. Baseado no PRD. Gere. O arquivo JSON. de tracking do projeto baseado nas features. E aqui, ele tem que ser esperto o suficiente para ler o meu PRD e gerar somente o arquivo de tracking, para que eu não precise gerar o PRD todo novamente para ele gerar o arquivo de tracking.

**[01:43]** Então, isso é importante para que a gente consiga trabalhar nesse nosso caso. De qualquer forma, esse PRD, ele... já gera por padrão, se você for fazer qualquer coisa do zero, esse arquivo de tracking é uma forma extremamente simples de trackear, e a gente vai ver o porquê, inclusive, porque a gente vai ter mais caras interagindo com esse arquivo daqui pra frente, tá? Então, ele tá gerando aqui, ó, meu PRDProgress .json com todas as features e organizações, as waves, tudo aquilo que a gente tava querendo, tá? Então, se eu olhar agora aqui, eu tenho PRDProgress .json. E agora aqui, o que ele acaba fazendo? Olha só. Ele mostra aqui tudo como pending, o nome de cada feature, as dependências de cada uma dessas features, a organização aqui de tags, background processing, pipeline, video player. Então, ele traz todas as features aqui, que são 12 features, que elas podem ser desenvolvidas aqui para a gente.

**[02:43]** Então, isso aqui é um aspecto importante. O PRD Writer vai ajudar bastante a gente nesse próximo... passo que a gente tem em relação à parte de harness. É mais uma forma de eu conseguir segurar o agente pra que ele não vá pra outra feature, pra que a gente consiga manter um pouco mais De controle durante todo o nosso processo.

---

← [PDR Writer e Tracking](../m08-desenvolvendo-projeto-pratico/fc09-m08-a01-pdr-writer-e-tracking.md) · [SpecWriter na prática](../m08-desenvolvendo-projeto-pratico/fc09-m08-a03-specwriter-na-pratica.md) →
