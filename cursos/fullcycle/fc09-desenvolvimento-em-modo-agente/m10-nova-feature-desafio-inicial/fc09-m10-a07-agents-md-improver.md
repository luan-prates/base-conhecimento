---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Nova feature - desafio inicial"
aula: 7
titulo: "AGENTS.md improver"
duracao: "10:19"
status: transcrita
conteudo_id: 17995
video_id: "47891028-1959-446a-8184-6db79616d3ac"
temas: []
---

# AGENTS.md improver

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Nova feature - desafio inicial](fc09-m10-nova-feature-desafio-inicial.md)

← [Executando simplify](../m10-nova-feature-desafio-inicial/fc09-m10-a06-executando-simplify.md) · [Skill para paralelização independente](../m11-paralelizacao-e-tmux/fc09-m11-a01-skill-para-paralelizacao-independente.md) →

## Resumo da plataforma

### Artefatos do processo de avaliação
O processo de EVOL pode produzir screenshots por critério de aceitação, relatório de execução, quality gates e referências ao persistent state usado durante a validação. Retomando o fluxo de upload já implementado, isso permite verificar que um teste rejeitado, como o de tamanho de arquivo, foi capturado também pela interface gráfica e não apenas pelo back-end. Esse tipo de evidência aumenta a confiança na avaliação porque conecta comportamento observado, critérios de aceitação e insumos usados pelo agente.

### Aprendizado operacional a partir da sessão
Uma sessão de desenvolvimento não serve apenas para gerar código; ela também revela onde o agente travou e quais instruções estavam ausentes ou ambíguas. Quando o agente “sofre”, a pergunta útil é qual informação faltou para ele prosseguir com segurança. A resposta pode ser consolidada no `AGENTS.md` para que a próxima iteração herde esse contexto e reduza repetição de erros.

### Plugin `Cloud MD Improver`
O `Cloud MD Improver` automatiza essa revisão ao inspecionar o código e o `Cloud MD` da sessão para sugerir melhorias que possam prevenir falhas futuras. Na prática, ele funciona como uma camada auxiliar sobre o processo manual de reflexão: identifica lacunas, propõe ajustes e apresenta um diagnóstico com score, problemas e diffs sugeridos. O valor do plugin não está em decidir por você, mas em acelerar a descoberta de pontos fracos na documentação operacional.

### Sugestões automáticas exigem curadoria humana
Sugestão automática não é instrução obrigatória. Esses revisores tendem a ser verbosos e podem empurrar o arquivo para um nível de detalhamento que não traz ganho proporcional, especialmente quando o projeto ainda não precisa daquela informação. O critério correto é simples: se a ausência da instrução não causou problema real na execução, adicionar mais texto pode só aumentar ruído e custo cognitivo.

### Score e diagnóstico não substituem julgamento
O score do plugin, como uma grade B, serve como sinalizador e não como verdade objetiva sobre a qualidade do `AGENTS.md`. Um item marcado como faltante — por exemplo `npm test`, health endpoint ou descrições detalhadas de portas dinâmicas — precisa ser avaliado no contexto do estágio atual do projeto. Documentação operacional boa não é a que maximiza checklist, e sim a que melhora a execução do agente com o menor excesso possível.

### Ajustes úteis: comandos, quality checks e logs
Algumas recomendações têm alto valor prático porque reduzem ambiguidade operacional. Incluir atalhos como `npm run gates`, corrigir typos, registrar checks como `tsc`, `eslint` e `depcruise`, e explicitar localização de logs ajuda o agente a validar o sistema com menos tentativa e erro. Diferentemente de detalhes que nunca foram necessários, esses ajustes melhoram discoverability e depuração sem inflar demais o arquivo.

### `AGENTS.md` como memória de trabalho do sistema
Retomando a documentação operacional já usada nas features anteriores, o `AGENTS.md` funciona aqui como o guia que treina o próximo agente e a próxima iteração. Cada revisão bem escolhida transforma dificuldade observada em instrução reutilizável, criando uma memória acumulativa do projeto. O efeito prático é reduzir dependência de contexto humano implícito e tornar o fluxo mais previsível quando múltiplos agentes entrarem em cena.

### Atualização incremental em vez de documentação total
Nem toda sugestão deve ser aceita imediatamente; a estratégia mais eficiente é revisar o arquivo a cada feature e incorporar apenas o que provou utilidade. Esse ciclo incremental evita tanto documentação insuficiente quanto documentação inchada. Quando o projeto avançar para orquestração paralela com subagentes, essa disciplina se torna ainda mais importante, porque instruções excessivas e pouco precisas escalam confusão em vez de coordenação.

## Transcrição

**[00:00]** Bom, pessoal, uma outra coisa aqui interessante, somente para a gente lembrar, ele implementou a feature número 3, e aqui nessa feature número 3, ele tem aqui o EVOL, o processo de EVOL, e aqui ele tem basicamente os screenshots. Então, se eu clicar aqui, ele tem cada screenshot de cada parte dos testes e dos itens, dos critérios de aceitação que ele precisava cumprir. Então, é interessante porque ele gera esses artefatos, obviamente, caso você queira. E aqui ele tem o relatório dele de como que foi feito e etc. O que foi feito, avaliado e etc. Os quality gates, o que passou, persistent state e etc. Com certeza foi importante aquele state que a gente passou dos arquivos, como se diz, daquele script para ele conseguir passar. Porque se você olhar aqui, ele conseguiu passar no teste...

**[00:57]** De... deixa eu ver, tem um teste rejeitado. Cadê? Aqui, ó. Aqui, ó. O tamanho do arquivo. Então ele conseguiu pegar esse teste aqui na interface gráfica. Então não foi só no back-end. Então pra gente isso é importante, tá? Agora, tem alguns pontos interessantes no meio dessa história, galera, que é o seguinte. Deixa eu... eu tô fechando um monte de arquivo aqui que ficou aberto. Mas eu acho que o ponto mais importante de toda essa história aqui é o seguinte, o que a gente pôde aprender com o que aconteceu? Então, uma dica que eu dou, que você pode fazer de uma forma mais simples é, acabou qual da sessão que você acha que é importante, ou quando você está ali e você está vendo a Iá apanhar, ou você para a sessão e pergunta, por que você está sofrendo nesse momento?

**[01:52]** E ela pode falar o problema e você ajuda e depois pede para ela colocar no Cloud MD. No nosso caso aqui, existe um plugin da Anthropic nesse caso, quem está usando o Cloud Code, mas é um plugin auxiliar, tá? Isso que eu estou dizendo. O importante é você entender o que você tem que fazer. Por isso que eu estou dizendo, eu não quero ficar aqui só preso à ferramenta, que eu estou usando uma ferramenta, eu vou usar os recursos que ela tem. Mas se eu for aqui em plugins, existe um plugin aqui, se você olhar aqui que está instalado, que é, deixa eu achar aqui, tem o Superpowers, que é interessante, mas eu queria achar o do nosso camarada, o do aqui, Cloud MD Management. Então você pode instalar esse plugin aqui, ele é interessante e eu queria mostrar.

**[02:47]** Aqui nesse caso, o que pode acontecer no nosso caso Cloud MD Management? Vou colocar Cloud MD Improver, ele tem aqui, e ele tem uma revisão aqui nesse cara, tá? Então esse cara, ele atualiza o seu Cloud MD, aprendendo a partir dessa sessão, tá? Então nesse nosso caso, essa nossa sessão está vazia, então ele não vai aprender nada, tá? Mas eu vou colocar nesse caso aqui o Improver, somente para ver o que ele traz aqui para a gente. Então lembra que eu falei, pergunta pra ele o que ele aprendeu nessa sessão? Nesse caso aqui, a Anthropic ela fez um basicamente, é um prompt provavelmente, que ela roda e na hora que ela roda ela tenta entender o que ela aprendeu que poderia...

**[03:33]** ser utilizado para bugs futuros. Mas você pode fazer isso de forma manual ou criar uma skill para fazer isso. Existem diversas skills. Então, o grande ponto que eu quero que você entenda são os conceitos. Nesse momento, o que ela está fazendo aqui? Ela está analisando o meu código, analisando o CloudMD, né? E aí, baseado nisso, ela vai ver o que tem de erro ou melhoria que eu poderia colocar. Agora tem um ponto importante que eu quero dizer aqui para vocês. Eu já testei bastante esses caras, diversos na realidade, e você não tem que fazer isso de forma cega, tá? Não é porque ela está sugerindo aquilo que você tem que necessariamente concordar com aquilo que ela está falando, tá? Então, seja muito criterioso, porque esses caras, às vezes, eles tendem a ser muito verbosos.

**[04:23]** e deixar o arquivo muito grande. O nosso arquivo já está meio que grande, entendeu? Então, nesse aspecto, a gente tem que tomar ali cuidado. Então, ela trouxe aqui, ela gerou um score, está falando que o nosso código aqui está com grade B agora, com vários problemas, provavelmente scores e etc. Então, aqui ela gerou critérios e o score do que está ruim e o que está bom. Primeira coisa que ela falou que está ruim, os comandos workflow. O init stop gates está documentado. Está missing o run gates shortcut, que é npm run gates, ok. E o npm test não está colocado. E aí eu já tenho, como que eu posso dizer? Eu já tenho ali a minha questão.

**[05:11]** Cara, será que eu preciso colocar um npm test no meio da história? O log file locations é interessante. E o health endpoint. Eu não acho interessante a gente ter no cloud, no momento que a gente está do nosso projeto, inclusive. Entendeu? Então, isso aí, para mim, não é importante. Então, esse cara. Arquitetura. Mono repo, back-end, etc. Deixa eu ver aqui, então, o que ela trouxe e as recomendações. Tem erro de typo aqui, provavelmente. ESLint, na realidade. Opcional, colocar o run gates para conveniência. E aqui ela traz meio que como se fosse um diff, né? Então, você pode usar o Run Gates para rodar todos de uma vez.

**[05:57]** E ela fez o ajuste aqui do ESLint, beleza? E também adicionou um cara que eu tinha esquecido em relação ao Quality Check aqui. Ela botou o TSC, o ESLint, o Deep Cruise aqui para a gente. Beleza, isso aqui é um ajuste. Edit B. Aqui ó, make the full part discoverable after login online. Então ela coloca assim ó, ports allocated dynamically, web from 3000, backend from 4000, find a new live URLs com init.sh, ready, output. Então, aí que é o grande ponto, galera, Tá vendo? Ele deixou realmente o mais descritivo isso aqui, se você perceber. Mas, eu não acho, honestamente, que eu preciso colocar tudo isso. Se você perceber, a gente não teve esse problema. Então, se eu não tive esse problema, somente com os dados que eu coloquei foram suficientes, então eu estou feliz, eu não vou colocar.

**[06:54]** Sobre os logs, eu acho interessante colocar. Eu acabei não colocando. Isso aqui é algo interessante. Então, eu vou aqui no meu agents.md e aqui a gente tem a parte dos logs que ele tinha falado aqui, né? Então, em relação à parte de logs. Logs nesse cara aqui. Outra coisa, o nosso erro de typo, né? Tava R list, né? E é o seguinte, o must use wrapper, etc. Esse cara aqui e o must use esse cara aqui pra gente, tá?

**[07:45]** Wesley, por que você não tá fazendo isso junto com o IA? Eu poderia estar fazendo, tá? É que eu tô querendo explicar e a gente ler e fazer isso junto aqui. Então, ele trouxe essas recomendações. E aqui tem outras melhorias que ele está trazendo. O wrong gate. Vamos olhar aqui. Aqui, recomendações. É isso aqui. Não teve muita recomendação forte. Se você olhar bem aqui, grande parte do GIF dele que ele colocou, a parte do log, a parte das portas, a parte do gate que eu ajustei.

**[08:33]** Foi mais nesse foco aqui que ele acabou colocando. Então, assim, eu tô contente por enquanto com o nosso camarada. Ele tá dando uma nota razoável. Eu não concordo com tudo que ele colocou e por isso que eu vou seguir. Provavelmente eu vou manter uma nota mais baixa ali com ele. Mas ali tem, basicamente, pra gente ter uma noção de como que isso funciona. Mas eu acho que o ponto principal aqui, galera, é eu trazer sempre pra você. A cada iteração, a cada feature, a cada coisa que acontecer, revisa esse cara. Esse cara, ele é o guia, ele, vamos dizer, é o treinador do próximo funcionário que vai entrar em relação à parte de IA ali na sua empresa. Ou seja, o próximo agente, a próxima iteração que a gente acontecer, esse cara, ele vai aprendendo. Então, esses tipos de plugin ajudam bastante, tá? Mas lembre-se, né? Toda vez que você estiver desenvolvendo...

**[09:27]** Dá para aprender no meio de todas essas sessões e tudo mais. Beleza? Então, somente para lembrar, fazendo atualizações aí do nosso cloud. E como eu sou uma pessoa extremamente, extremamente, como que eu posso dizer, by the book, eu estou fazendo o commit direto na main aqui. Olha que maravilha. Sem pull request. Mas... Dá para você entender, né, galera? Colocando aqui mesmo, não tem problema. Nossos próximos passos daí seriam a gente ir para as outras features, para a gente fazer ali e começar a rodar isso em paralelo. Mas daí é uma próxima etapa, porque a gente vai falar de um outro processo de orquestração de features sendo desenvolvidas simultaneamente ali por subagentes.

**[10:14]** Fechou? Então é isso por esse capítulo, galera. Um abraço.

---

← [Executando simplify](../m10-nova-feature-desafio-inicial/fc09-m10-a06-executando-simplify.md) · [Skill para paralelização independente](../m11-paralelizacao-e-tmux/fc09-m11-a01-skill-para-paralelizacao-independente.md) →
