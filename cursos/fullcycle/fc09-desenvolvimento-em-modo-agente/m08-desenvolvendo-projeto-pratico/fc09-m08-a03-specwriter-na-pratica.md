---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Desenvolvendo projeto prático"
aula: 3
titulo: "SpecWriter na prática"
duracao: "03:19"
status: transcrita
conteudo_id: 17978
video_id: "ed3791cf-85ad-44f6-86fe-8603b75d6f3c"
temas: []
---

# SpecWriter na prática

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Desenvolvendo projeto prático](fc09-m08-desenvolvendo-projeto-pratico.md)

← [Gerando arquivo de tracking](../m08-desenvolvendo-projeto-pratico/fc09-m08-a02-gerando-arquivo-de-tracking.md) · [Avaliando arquivos gerados e contract.md](../m08-desenvolvendo-projeto-pratico/fc09-m08-a04-avaliando-arquivos-gerados-e-contract-md.md) →

## Resumo da plataforma

### Contract.md como camada executável dos critérios de aceitação
O `contract.md` transforma os critérios de aceitação do `PRD.md` em um formato mais legível e operacional para implementação. Em vez de ficar apenas na descrição do requisito, ele organiza o comportamento esperado em GWT (`Given`, `When`, `Then`), o que facilita validar se a feature realmente atende ao que foi definido no produto. Retomando o PRD e seus critérios de aceitação, a novidade aqui é a derivação desses critérios para um artefato intermediário voltado à execução da feature.

### Formato GWT para descrever comportamento
GWT expressa um contrato funcional em três partes: contexto inicial, ação executada e resultado esperado. Um exemplo direto é o fluxo de login: dado que existe uma tela de login, quando os dados do formulário são preenchidos e o botão é acionado, então o usuário deve estar autenticado. Esse formato reduz ambiguidade porque obriga a explicitar pré-condição, interação e efeito observável.

### Continuidade dos artefatos `spec.md` e `plan.md`
A skill modificada não substitui os artefatos anteriores; ela os complementa. O `spec.md` continua sendo a especificação técnica da feature, enquanto o `plan.md` mantém o passo a passo de implementação. O ganho está em adicionar o `contract.md` entre a intenção do produto e a execução técnica, criando uma ponte mais clara entre requisito e desenvolvimento.

### Entrevista técnica e confirmação automática
O Spec Writer pode conduzir uma entrevista técnica para esclarecer detalhes antes de gerar a feature. Quando o objetivo é acelerar a execução, o comando `auto accept` elimina a necessidade de responder cada confirmação manualmente e assume aceite automático das perguntas e decisões propostas. Isso é útil para demonstração, prototipação rápida ou geração inicial de artefatos, mas pressupõe confiança no fluxo definido.

### Automação opcional com criação de issue
A instrução `create issue` adiciona uma integração prática ao processo: além de gerar os arquivos da feature, o fluxo pode abrir uma issue no GitHub. Isso aproxima especificação e rastreamento operacional, reduzindo trabalho manual na passagem do planejamento para a execução. Em times que organizam trabalho por backlog, essa automação ajuda a manter consistência entre o que foi especificado e o que entrou no fluxo de desenvolvimento.

### Geração de feature a partir do PRD
Ao informar que a geração deve usar o PRD e apontar uma feature específica, como a feature 01, o Spec Writer lê o contexto existente e produz os artefatos correspondentes. O ponto central não é apenas “gerar arquivos”, mas reaproveitar a definição já consolidada no `PRD.md` para produzir especificação técnica, plano e contrato comportamental de forma alinhada. Isso evita reescrever requisitos e reduz divergência entre intenção de produto e implementação.

### Classificação
Practical.

## Transcrição

**[00:00]** Bom, pessoal, no vídeo anterior a gente falou ali sobre o spec writer, né? E aqui é a skill de spec writer modificada, né? E o ponto principal é a parte do contract.md, tá? Obviamente que eu não vou ler esse skill inteiro aqui com você, mas é importante que você consiga se ligar aqui. O ponto importante é, ele vai continuar gerando aquele spec.md, que é a especificação mais técnica. Ele vai continuar gerando aquele plan.md, que é o planejamento passo a passo do que ele vai fazer, mas aqui também, tá? Ele vai usar o contracts.md ali no formato GWT. Eu não sei se você já viu, né? Given, When e Then. Então, é uma forma fácil de você conseguir pensar de como que alguém vai ler e entender.

**[00:51]** Dado que eu tenho uma tela de login, quando eu preencher os dados do formulário e clicar em tal botão... então eu devo estar autenticado. Coisas desse tipo, tá? Então, essa que é a ideia principal. Então, aqui estão os steps que ele deve seguir. Basicamente, eu coloquei algumas coisas interessantes que se eu colocar create issue no meio da história, ele pode criar já uma issue no GitHub pra facilitar a vida. Então, tem algumas coisas que são interessantes ali no meio da história, tá? Uma outra coisa que tem aqui é, ele vai fazer uma entrevista técnica também com a gente. E eu sempre vou, pelo menos nessas partes agora, eu sempre vou falar, parta do princípio que eu concordo com tudo que você tá me entrevistando, senão a gente vai ficar 10 horas aqui gerando as features e tudo mais, tá? Mas basicamente, a ideia é a gente conseguir utilizar...

**[01:43]** esse cara pra gerar features. Você vai ter acesso a tudo isso, você vai conseguir olhar com calma, tá? Mas é importante que você saiba que esse spec writer, ele vai funcionar dessa forma aqui, tá? Baseado, inclusive, numa coisa. O contract.md, ele é gerado e derivado dos critérios de aceitação que o próprio PRD.md gerou, tá, galera? Então, isso aí é algo importante. Todos esses critérios de aceitação aqui do PRD, né? São usados como base para o contract.md acabar gerando ali para a gente. Então, isso aí é um aspecto ali super importante. O que eu vou fazer agora aqui, né? Para deixar esse cara gerando aqui para a gente poupar tempo, vai ser o seguinte. Eu vou colocar aqui spec writer, tá?

**[02:35]** E eu vou falar agora que eu vou utilizar o PRD. E vou querer gerar a feature 01 aqui para mim. E eu vou escrever assim, auto accept aqui para mim, para ele auto aceitar qualquer coisa. Ou seja, parta do princípio que eu estou aceitando tudo que você está me falando para gerar aqui essa minha feature. Então é basicamente isso que vai acontecer. Ele vai ler e vai gerar aqui a minha feature 01 aqui para eu trabalhar. E aí ele vai demorar um pouquinho pra gerar tudo isso. Mas daí, no próximo vídeo, a gente volta com tudo isso. Gerado para que você não tenha que ficar esperando.

---

← [Gerando arquivo de tracking](../m08-desenvolvendo-projeto-pratico/fc09-m08-a02-gerando-arquivo-de-tracking.md) · [Avaliando arquivos gerados e contract.md](../m08-desenvolvendo-projeto-pratico/fc09-m08-a04-avaliando-arquivos-gerados-e-contract-md.md) →
