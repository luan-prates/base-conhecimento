---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD em um projeto prático"
aula: 8
titulo: "Codex App - Avaliando critérios"
duracao: "07:27"
status: transcrita
conteudo_id: 17786
video_id: "bdab9450-dba1-4bb3-b4b2-501e97cb9c15"
temas: []
---

# Codex App - Avaliando critérios

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD em um projeto prático](fc09-m03-sdd-em-um-projeto-pratico.md)

← [Claude Desktop e Testes E2E com preview](../m03-sdd-em-um-projeto-pratico/fc09-m03-a07-claude-desktop-e-testes-e2e-com-preview.md) · [Agentes com Cursor](../m03-sdd-em-um-projeto-pratico/fc09-m03-a09-agentes-com-cursor.md) →

## Resumo da plataforma

### Classificação: mixed

### Codex App como ambiente alternativo de execução agentiva
O Codex App oferece um ambiente de trabalho semelhante ao de outras plataformas assistidas, como o Cloud Desktop, para operar sobre um projeto, uma branch e um conjunto de instruções. A diferença relevante não está apenas na interface, mas no comportamento emergente do agente ao interpretar o pedido. Mesmo quando duas ferramentas parecem equivalentes em capacidade, elas podem divergir na forma de explorar o código, validar critérios e consumir recursos.

### Avaliação de critérios sem guidance específico
Quando o pedido é apenas “verifique se os critérios de aceitação das features 01 e 02 estão sendo atendidos”, o agente precisa inferir sozinho o método de validação. Retomando o uso de PRD, docs e critérios já definidos anteriormente, o ponto novo aqui é que a ausência de guidance operacional abre espaço para interpretações diferentes do escopo. Em vez de apenas navegar e validar comportamento, o agente pode decidir auditar código, cruzar testes com especificação e expandir a investigação além do solicitado.

### Proatividade do agente versus custo de tokens
Proatividade nem sempre é desejável em fluxos agentivos. Se o agente começa a inspecionar rotas, módulos de autenticação e consistência entre testes e PRD sem que isso tenha sido pedido, ele amplia o custo computacional e consome tokens em tarefas de baixo valor para aquele objetivo imediato. O problema não é o agente encontrar mais coisas, e sim fazer trabalho extra quando o operador precisava de uma verificação mais restrita e previsível.

### Variação entre modelos e ferramentas
Agentes diferentes, ou o mesmo agente sobre modelos diferentes, tendem a enviesar a execução de maneiras distintas. Um ambiente pode privilegiar validação por navegação e outro pode aprofundar análise estrutural do código, mesmo com prompts muito parecidos. Por isso, harness e guidance não são acessórios: eles funcionam como mecanismos de contenção para reduzir variação comportamental entre ferramentas e versões de modelo.

### Harness como controle evolutivo do comportamento
O harness, já introduzido anteriormente como camada de automação e controle, precisa evoluir junto com o modelo usado pelo agente. A razão é simples: mudanças de modelo alteram heurísticas implícitas de execução, profundidade de análise e escolha de ferramentas. Sem esse ajuste contínuo, o mesmo prompt deixa de produzir resultados comparáveis ao longo do tempo.

### Limite da validação sem navegador
A resposta do agente deixa claro que a verificação foi feita via Shell, com análise estática de código, testes automatizados e build estático, mas sem Playwright. Isso significa que ele validou implementação e consistência estrutural, porém não executou uma confirmação comportamental no navegador. Para critérios de aceitação que dependem de fluxo real de interface, redirect e navegação, essa diferença metodológica afeta diretamente o grau de confiança do resultado.

### Critérios parcialmente atendidos por ausência da rota `/app`
Retomando a feature de autenticação, o critério “lands on app” depende da existência funcional da rota `/app`. Se há redirect após login ou registro, mas o destino ainda não foi implementado, o critério não pode ser marcado como totalmente atendido. Nesse caso, a avaliação correta é parcial, porque o fluxo aponta para um estado esperado cuja superfície final ainda não existe.

### Diferença entre capacidade da ferramenta e instrução dada
A ausência de Playwright na execução não significa incapacidade da ferramenta. Se o guidance especificar explicitamente “valide os critérios com Playwright”, o agente pode mudar a estratégia e incluir navegação automatizada. A lição prática é separar limitação real da plataforma de limitação induzida por instrução ambígua ou incompleta.

### Observabilidade do processo no Codex App
O painel do Codex App expõe diffs, arquivos staged, terminal, árvore de arquivos, skills carregadas e sumário da execução. Essa observabilidade permite auditar não apenas o resultado final, mas também o caminho escolhido pelo agente para chegar até ele. Em fluxos de SDD, isso é útil para revisar se o agente executou exatamente o tipo de validação solicitado ou se desviou para uma investigação mais ampla.

## Transcrição

**[00:01]** Bom, pessoal, só para vocês saberem, ele está nos critérios de aceitação, ele resolveu aquele bug, mas eu não estou preocupado com isso. Aqui ele está trazendo o resumo do status final, modificações do que ele resolveu em relação ao bug e etc. Aí, o que acontece aqui? Eu tenho aqui o Codex. O que é o Codex? É o Codex App da OpenAI que usa o modelo GPT. Então, o que eu estou fazendo? Aqui é uma outra forma, um outro ambiente, onde eu posso fazer, basicamente, coisas muito parecidas, por exemplo, como o Cloud Desktop está fazendo. O que eu acredito, sempre ao longo do tempo, empresas concorrentes tendem a criar produtos que acabam sendo muito parecidos em diversas funcionalidades.

**[00:55]** Então, somente para você saber, eu adicionei aqui o projeto. Falei que ele vai rodar local e escolhi o branch que ele vai trabalhar, tá? E o que eu vou fazer aqui é o seguinte, né? Eu vou chegar e vou falar, baseado nos critérios de aceitação das features 01 e 02, tá? Ou posso até colocar... as features, vou colocar aqui, 01 e 02, né? Cada um, ele está provavelmente colocando as features 01 e 02 em docs e seu prd .md, verifique se eles estão sendo atendidos.

**[02:02]** Estou dando um enter agora aqui e permissões padrão, se ele pedir alguma coisa, beleza. Então, eu vou dar um send agora aqui para ele, e o que vai começar agora a acontecer é que eu vou rodar basicamente a mesma coisa que eu estava fazendo ali no Cloud Desktop, tá? No Cloud, no Codex, aqui para a gente. E você vai ver, ó, Skill Next.js já foi carregado, vou mapear os documentos de critério, os docs, ele está lendo, né? Já extraiu as especificações. o que atende parcialmente ou não, e agora ele vai verificar provavelmente se o ambiente está no ar ou alguma coisa desse tipo, ele vai seguir. No final das contas, como a gente não trouxe nenhuma, vamos dizer, nenhum guidance, o que ele tem que fazer especificamente, ele vai fazer da forma como ele está trabalhando. Agora, olha só que interessante. Ele falou, eu estou começando a auditoria do código das rotas e nos módulos de autenticação para verificar cada critério de implementação, não só o teste.

**[03:04]** Eu vou buscar também consistência entre os testes que cobrem e que estão no PRD. Ou seja, se você olhar aqui, ele está fazendo mais do que eu pedi. Entendeu? E isso é ruim, na minha opinião. Ele está sendo proativo porque ele está buscando outros problemas. O grande ponto daqui é que ele está queimando um monte de tokens de algo que eu não queria que ele fizesse. Isso provavelmente só está acontecendo por alguns motivos. Falta de guidance e harness, de forma geral, e mudança de modelo. Cada modelo acaba trabalhando ali de uma forma diferente. Então as coisas acabam sendo mudadas ali. Então, a gente consegue ver ele rodando os comandos, a gente consegue ver ele fazendo as coisas, mas a grande questão que está por trás de tudo isso é como cada agente acaba.

**[04:01]** Cada agente e cada modelo, ele tende a enviesar e fazer as coisas de uma outra forma de como o outro está fazendo. O Cloud, ele não fez. Eu pedi para ele validar os critérios de aceitação para navegar ali. E o que esse cara fez? Ele está indo de uma forma muito mais profunda. Eventualmente, eu não gostaria que ele fizesse isso ali para mim. Então, esse aí é um outro ponto que a gente sempre tem que se ligar. E por isso que Harness evolui junto com o modelo. A gente vai falar isso daqui a um tempo, nos próximos capítulos. Mas é interessante a gente ver como é diferente. a forma de trabalho de cada um dos caras.

**[04:51]** Ele está muito mais ali mexendo em arquivo necessariamente do que tentando fazer esses testes da forma como eu tinha pedido ali. Ok, Wesley, eu posso ter pedido um prompt bem sem vergonha. O ponto é que eu botei meio que o mesmo prompt nos dois e ele está indo bem a fundo nessa parada. Pronto, aqui ele diz que ele terminou. Por que o F02 impede de ser totalmente testado? Porque não existe a rota /app, implementada no app, e nesse estado os critérios lands on app, né? Ficam parciais, porque há um redirect e não tem. Mas basicamente ele falou que ele testou tudo, tá? Batendo com o PRD.

**[05:38]** Mas eu vou perguntar assim, como você testou? Usando Playwright? ou alguma outra ferramenta, ou foi apenas de forma estática e interativa via Shell. Vamos lá, vou colocar aqui como que ele fez, somente para você saber, tá? Aqui você tem um painel onde eu consigo ver também os diffs de tudo que, basicamente, para eu fazer o review, ou seja, do que está on stage no meu Git. tem um sumário do que está colocando, quais as skills que estão trabalhando e tudo mais. Se eu quiser, eu consigo ver o terminal e consigo ver a minha tri de arquivos ali para mim.

**[06:36]** Daí ele falou, foi via Shell, sem Playwright. Usei três frentes, análise estática de código, testes automatizados e build estático. Eu não fiz nada, nenhuma validação com o navegador, com o Playwright. Então, eu não quero ficar aqui falando e discutindo, então faz com Playwright ou qualquer coisa desse tipo. Só estou querendo dizer como que muda o comportamento de um agente para o outro, uma ferramenta de uma para a outra. Nesse momento, pelo menos na hora que eu estou gravando, o Cloud Desktop tem aquele preview onde ele cria aquele arquivo, o Codex não tem, mas de forma geral... Cada uma tem uma forma. Obviamente, se eu falasse desse guidance, faça todos esses testes, esses critérios com Playwright, ele poderia ter feito sem nenhum problema. Meu maior ponto aqui é mostrar que ferramentas diferentes fazem coisas diferentes também.

---

← [Claude Desktop e Testes E2E com preview](../m03-sdd-em-um-projeto-pratico/fc09-m03-a07-claude-desktop-e-testes-e2e-com-preview.md) · [Agentes com Cursor](../m03-sdd-em-um-projeto-pratico/fc09-m03-a09-agentes-com-cursor.md) →
