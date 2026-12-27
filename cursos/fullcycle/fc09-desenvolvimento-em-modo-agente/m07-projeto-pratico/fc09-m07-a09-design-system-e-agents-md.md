---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Projeto prático"
aula: 9
titulo: "Design System e AGENTS.md"
duracao: "02:33"
status: transcrita
conteudo_id: 17974
video_id: "8a2282cd-acc8-44c4-8bd9-06ef1b385aa6"
temas: []
---

# Design System e AGENTS.md

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Projeto prático](fc09-m07-projeto-pratico.md)

← [Tokens e Design System](../m07-projeto-pratico/fc09-m07-a08-tokens-e-design-system.md) · [PDR Writer e Tracking](../m08-desenvolvendo-projeto-pratico/fc09-m08-a01-pdr-writer-e-tracking.md) →

## Resumo da plataforma

### Artefatos exportados como referência operacional
Tokens exportados do Cloud Design funcionam como uma fonte objetiva de verdade visual. Um HTML autocontido com cores, documentos e demais definições reduz a necessidade de o agente inferir estilos a partir de descrições vagas. Em vez de pedir “use algo parecido”, você aponta para um artefato concreto que concentra os valores do design system. Isso aumenta a consistência entre componentes novos e a base visual já definida.

### Páginas desenhadas como guia para novas telas
O arquivo com as páginas já desenhadas complementa os tokens porque mostra composição, hierarquia e padrões de layout. Retomando a ideia de artefatos visuais já estabelecida, a novidade aqui é usar essas páginas como referência direta para gerar as próximas telas, não apenas como documentação passiva. O agente passa a trabalhar com exemplos reais do produto, o que reduz desvios de estrutura e estilo. Quanto mais próximas essas referências estiverem do resultado esperado, menor a margem de interpretação.

### Instruções de UI no `AGENTS.md`
O `AGENTS.md`, já definido anteriormente como camada operacional de orientação, passa a explicitar onde estão os tokens e onde estão as páginas de referência. Essa instrução transforma arquivos soltos em contexto acionável: o agente sabe quais fontes consultar antes de criar qualquer página, componente ou elemento visual. O valor não está em descrever princípios abstratos de design, mas em amarrar caminhos, arquivos e regras de uso. Assim, a geração de UI deixa de depender apenas de bom senso implícito.

### Reuso de skill de Tailwind CSS
Uma skill dedicada a Tailwind CSS especializa o comportamento do agente para o stack visual adotado no projeto. Em vez de deixar a escolha de abordagem em aberto, você direciona a implementação para classes utilitárias e convenções já esperadas. Isso é especialmente útil quando o projeto quer consistência de composição e evitar soluções ad hoc. Quem domina Tailwind ainda pode refinar essas instruções, mas a base já fica operacional para execução assistida.

### Preferência por classes utilitárias e primitivos
A orientação para usar sempre classes de Tailwind e tipos primitivos restringe a liberdade de implementação em favor de previsibilidade. Essa restrição evita que cada tela introduza padrões próprios de estilização, o que fragmentaria o front-end ao longo do tempo. Na prática, o agente tende a montar interfaces combinando utilitários existentes em vez de criar exceções locais. O resultado esperado é uma UI mais uniforme e mais fácil de manter.

### Evitar `raw CSS` e acúmulo em `global.css`
Proibir `raw CSS` como caminho padrão impede que estilos fiquem espalhados ou concentrados em arquivos genéricos sem controle fino. A referência ao `global.css` mostra um risco comum: transformar um arquivo global em depósito de correções pontuais, o que enfraquece o design system. Quando a estilização fica nas classes utilitárias, a relação entre estrutura e aparência permanece mais local e auditável. Exceções podem existir, mas deixam de ser o fluxo principal.

### Cercar a produção do design com restrições explícitas
Guiar a geração de UI não significa garantir acerto total; significa aumentar a probabilidade de um resultado aceitável. As instruções, os tokens, as páginas exportadas e a skill de Tailwind formam um conjunto de barreiras que limita decisões ruins e favorece decisões alinhadas ao projeto. Esse é um uso prático de harness engineering no front-end: reduzir inferência livre e substituir ambiguidade por contexto verificável. O agente continua exigindo ajuste, mas agora erra dentro de um espaço mais controlado.

### Ajuste iterativo das instruções
Regras de UI para agentes não são definitivas na primeira versão. Quando o resultado não segue bem os tokens, não respeita as páginas de referência ou degrada a organização do CSS, o caminho correto é revisar o `AGENTS.md` e apertar as restrições. Esse processo é incremental: você observa o comportamento produzido, identifica onde a instrução foi permissiva demais e corrige a origem do desvio. O objetivo não é prever tudo, mas construir um sistema de orientação que melhore com o uso.

## Transcrição

**[00:00]** Bom, pessoal, continuando essa parte de UI, se você percebeu o que eu fiz. Eu fui lá no Cloud Design e exportei dois arquivos, no caso. Um arquivo foi os meus arquivos de token, onde eu consigo ver, de fato, todos aqueles... documentos, as cores, etc. É um arquivo HTML autocontido, né? Então, com um único arquivo você consegue pegar tudo. E também um arquivo de páginas, onde tem todas aquelas páginas lá que eu mostrei pra você. Então, essa aqui é a... Deixa eu ver se eu consigo colocar aqui o... abrir open browser aqui pra gente. Ah, ele não tá conseguindo pegar aqui. Deixa eu pegar o caminho correto desse cara. Bom, independente disso, é aquela página que eu acabei mostrando para vocês. Então, isso aqui ele vai usar como guia para criar as próximas páginas ali para a gente.

**[00:56]** No agents.umd, o que eu fiz é, ainda mais se você é uma pessoa que entende mais ainda de Tailwind, CSS, etc., você pode melhorar bastante. Mas o que acontece? Eu estou usando uma skill chamada Tailwind CSS, você pode ir lá no skills.sh. fazendo que ele utilize essa skill como guidance. Falei que os tokens estão naquela pasta que eu passei para você, para ele desenvolver qualquer página, componente, visual ou elemento. Coloquei também que as páginas já estão desenhadas e estilizadas aqui nesse endereço, onde tem todas as páginas desenhadas, e que a estilização do Tailwind usa sempre as classes e os tipos primitivos. A não escrever raw CSS, para não ter um monte de CSS num arquivo só, e evitar colocar um monte de coisa lá naquele global.css, e aí você pode ir melhorando conforme você vai tendo o resultado ali do front-end.

**[01:53]** Mas o ponto principal aqui é, eu agora, eu tentei cercar um pouco mais a forma de como que ele vai produzir toda essa parte de design, e a gente vai vendo ao longo do tempo. Como é que isso vai ficando, se a gente vê que não tá legal, que ele não tá conseguindo seguir, a gente vai modificar. O interessante de A é que eu tô gravando esse curso, né, esses vídeos pra você, mas nem eu mesmo sei qual que vai ser a saída disso do que eu tô colocando. O que eu sei é que eu tô criando algumas barreiras que vão maximizar a chance dessas coisas darem certo. Mas nem sempre elas vão dar 100%, e a gente vai ajustando conforme as coisas vão andando. Fechou? Então, vamos nessa.

---

← [Tokens e Design System](../m07-projeto-pratico/fc09-m07-a08-tokens-e-design-system.md) · [PDR Writer e Tracking](../m08-desenvolvendo-projeto-pratico/fc09-m08-a01-pdr-writer-e-tracking.md) →
