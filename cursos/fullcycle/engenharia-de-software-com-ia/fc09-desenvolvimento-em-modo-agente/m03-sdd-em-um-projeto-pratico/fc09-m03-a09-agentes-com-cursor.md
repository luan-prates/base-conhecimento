---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD em um projeto prático"
aula: 9
titulo: "Agentes com Cursor"
duracao: "05:06"
status: transcrita
conteudo_id: 17787
video_id: "5225a429-752d-41b1-8883-4177a301c502"
temas: []
---

# Agentes com Cursor

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD em um projeto prático](fc09-m03-sdd-em-um-projeto-pratico.md)

← [Codex App - Avaliando critérios](../m03-sdd-em-um-projeto-pratico/fc09-m03-a08-codex-app-avaliando-criterios.md) · [PR e proximos passos](../m03-sdd-em-um-projeto-pratico/fc09-m03-a10-pr-e-proximos-passos.md) →

## Resumo da plataforma

### Cursor como ambiente agentivo dentro da IDE
O Cursor combina duas camadas de uso: uma IDE tradicional e uma superfície agentiva capaz de ler contexto, executar tarefas e operar sobre o projeto. Retomando a comparação com Cloud Desktop e Codex App, a diferença relevante aqui não é redefinir o agente, mas observar que a orquestração acontece dentro do workspace da própria ferramenta. Isso aproxima edição, contexto de branch, seleção de modelo e execução automatizada em um único fluxo. O efeito prático é reduzir a troca de contexto, mas aumentar a necessidade de controlar explicitamente como o agente deve agir.

### Seleção automática e manual de modelos
A escolha entre modo Auto e seleção manual de modelo altera a estratégia de execução do agente. Em Auto, a ferramenta tenta balancear custo, velocidade e qualidade escolhendo o modelo que considera mais adequado para a tarefa; na seleção manual, o operador força um perfil específico, como um modelo premium ou mais capaz. Isso importa porque o comportamento observado — velocidade, profundidade de leitura do repositório e tipo de decisão tomada — depende diretamente desse modelo. Em fluxos agentivos, “usar Cursor” não é uma configuração única: o resultado também é função do modelo ativo.

### Prompt com referências explícitas ao contexto do projeto
Referenciar `@PRD`, `@01` e `@02` transforma o pedido em uma tarefa ancorada na especificação e nas features já existentes. Em vez de solicitar apenas “faça testes”, o comando vincula o agente aos critérios de aceitação que devem ser validados. A inclusão explícita de “testes end-to-end” reduz ambiguidade e força uma interpretação mais operacional do pedido. Quanto mais objetivo o prompt, menor a chance de o agente responder com uma validação superficial ou apenas declarativa.

### Validação real depende do mecanismo de teste usado
Retomando a distinção já estabelecida entre validação interna e Playwright, pedir testes E2E não garante, por si só, que o agente usará o mecanismo esperado. Se não houver guidance específico para Playwright CLI, o Cursor pode instalar o Playwright padrão com Chromium e montar seu próprio caminho de execução no ambiente local. Isso produz um teste funcional em algum grau, mas não necessariamente alinhado ao harness desejado. O problema não é só “testar”, e sim testar com a ferramenta, o fluxo e os artefatos de observabilidade corretos.

### Leitura ampla do repositório e efeitos colaterais no ambiente
Antes de agir, o agente percorre arquivos do projeto para inferir estrutura, dependências e pontos de integração. Esse comportamento melhora a capacidade de decisão, mas também aumenta custo de execução e pode levar a mudanças não solicitadas, como alterações em `globalsetup.ts`. Em ambientes agentivos, ler muito contexto é útil, porém sem limites claros o agente passa de executor para reconfigurador do projeto. Esse é um dos sinais de que a autonomia precisa de fronteiras operacionais.

### Velocidade de execução e modelos proprietários
Uma taxa alta de processamento, observada como TPS elevado, sugere que a ferramenta pode estar usando modelos próprios ou uma rota de inferência diferente dos modelos mais lentos e deliberativos. Essa diferença afeta a experiência de uso: respostas rápidas dão sensação de fluidez, mas não garantem melhor aderência ao processo definido. Em tarefas de validação, velocidade sem controle pode apenas acelerar decisões erradas ou instalações desnecessárias. O critério relevante continua sendo confiabilidade do fluxo, não apenas throughput.

### Múltiplas sessões e orquestração de agentes
Executar várias sessões do Cursor em paralelo amplia a capacidade operacional, mas introduz concorrência sobre arquivos, dependências e estado do workspace. Isso reforça a separação entre ferramenta de orquestração e ferramenta de desenvolvimento: mesmo quando ambas coexistem na mesma interface, ainda existe um problema de coordenação entre agentes. Sem convenções claras, duas sessões podem competir por setup, testes ou mudanças estruturais. Paralelismo agentivo exige disciplina de contexto, isolamento e regras de execução.

### Harness como camada de controle
Harness é a camada que padroniza ambiente, comandos, dependências e critérios de validação para que agentes diferentes produzam resultados comparáveis. Aqui ele aparece como a peça que falta para evitar instalações improvisadas, mudanças colaterais e escolhas implícitas de ferramenta. Cada plataforma e cada modelo têm peculiaridades; o harness reduz essa variabilidade ao transformar expectativas em execução reproduzível. Quando o agente recebe liberdade demais, o harness deixa de ser conveniência e passa a ser requisito de confiabilidade.

## Transcrição

**[00:01]** Bom, pessoal, como eu mostrei no Cloud Desktop e no Codex, vou dar mais um exemplo aqui em relação ao Cursor, por exemplo. O Cursor, eu posso chegar, pelo menos é a forma como está nesse momento, essas plataformas mudam, a interface muda, mas eu acredito que muitos dos conceitos, aos poucos, eles vão ficando, onde eu posso pedir para o Cursor fazer o que eu estou querendo. Mas o Cursor também tem Agents Window, que é uma forma onde ele é uma ideia... Mas ele também funciona como um Cloud Desktop, um Codex App ou algo desse tipo, tá? Então o que eu vou fazer? Eu vou maximizar esse cara aqui, tá? Aqui ele está olhando o meu repositório remoto, porque eu estou dentro ali do projeto, mas na real eu quero abrir um workspace que é o MBA Aluno aqui, certo?

**[00:54]** E nesse cara ele já está falando qual é o branch que eu estou. E aqui eu posso escolher auto, ou seja, se eu quero trabalhar de uma forma balanceada com o modelo que ele acha que é o melhor para fazer aquela tarefa, ou se eu quiser, eu posso escolher qual é o modelo que eu vou utilizar para fazer esse tipo de coisa, se eu vou trabalhar de forma premium ou se eu vou trabalhar etc. Então eu posso chegar, por exemplo, eu vou trabalhar com o Opus 4.7 High. E aqui, nesse momento, o que eu posso chegar e falar? Olha, eu vou usar o normal dele aqui, o alto, que provavelmente ele vai pegar o Composer 2. Eu vou pedir à Leia, o arroba PRD, e também as features 01, deixa eu colocar aqui arroba 01 e 02.

**[02:08]** Cadê a minha 02 aqui, arroba 02, é esse cara aqui, que eu quero mesmo, é esse cara aqui, 02, veja os critérios de aceitação e faça os testes, eu vou falar testes end-to-end, eu vou escrever mais objetivo, pra não dizer que eu não estou sendo justo com o Cursor e que eu não fui tão justo com o Codex, tá? O Codex falou que ele testou internamente apenas, mas ele não usou o Playwright. Vou colocar dessa forma aqui pra ver como é que ele acabou colocando com o modelo mais rápido, né? O mais otimizado que ele acha.

**[02:53]** Eu acredito que ele vai pro Composer 2 aqui, talvez. Tá? E aqui, vendo... É, provavelmente, nessa velocidade aqui que ele está fazendo, provavelmente ele vai trabalhar... ele deve estar com outro modelo, com certeza ele não está com os modelos da Anthropic, ele está com os modelos feitos pela própria Cursor, que tem um TPS, muito rápido, tokens por segundo, então é muito louco como ele está validando e ele está trabalhando. E aqui eu posso ter várias sessões do Cursor fazendo as coisas aqui para mim. Então, cada vez mais a gente percebe que a gente tem ferramentas onde a gente orquestra os Agentes e a gente tem as ferramentas onde nós temos as nossas IDEs e coisas desse tipo.

**[03:41]** Então, isso aí é um ponto importante para a gente entender. Mas, novamente, dá para perceber que ele está lendo todos os meus arquivos para entender o que existe. E agora... ele está ali rodando os testes, instalando dependências, e ele está instalando o Playwright com o Chromium, para ele poder fazer a abertura do browser, provavelmente, entendeu? Como eu nunca falei para ele usar o Playwright CLI, ele está ali instalando coisas aqui no meu computador, na parada, para rodar o Playwright, para fazer o teste C2E, entendeu? E aí as coisas vão escalando. O grande ponto que eu quero trazer aqui para vocês, pessoal, é o seguinte.

**[04:28]** Cara, ele saiu mudando os meus arquivos aqui em relação a globalsetup.ts aqui. Mas o ponto principal que eu acredito é que cada ferramenta vai ter sua peculiaridade, cada modelo vai trabalhar de uma forma bem diferente e o que vai fazer a diferença é toda a parte de harness e que a gente vai chegar lá. Beleza? Então, não quero fazer com que você fique olhando aqui a tela do cursor, vamos deixar essa parada rodar, e aí a gente vai para a nossa feature número 3, e depois a gente vai entrar na parte do desenvolvimento paralelo.

---

← [Codex App - Avaliando critérios](../m03-sdd-em-um-projeto-pratico/fc09-m03-a08-codex-app-avaliando-criterios.md) · [PR e proximos passos](../m03-sdd-em-um-projeto-pratico/fc09-m03-a10-pr-e-proximos-passos.md) →
