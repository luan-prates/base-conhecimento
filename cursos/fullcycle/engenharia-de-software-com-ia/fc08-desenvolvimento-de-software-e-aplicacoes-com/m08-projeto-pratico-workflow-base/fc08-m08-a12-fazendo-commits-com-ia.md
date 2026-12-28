---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Implementação"
aula: 12
titulo: "Fazendo commits com IA"
duracao: "07:45"
status: transcrita
conteudo_id: 17715
video_id: "e75fed19-c312-4aaa-a071-5c82c6849223"
temas: []
---

# Fazendo commits com IA

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Implementação](fc08-m08-projeto-pratico-workflow-base.md)

← [Simplificando código implementado](../m08-projeto-pratico-workflow-base/fc08-m08-a11-simplificando-codigo-implementado.md) · [Criando planejamento de implementação da fase 02 - auth](../m08-projeto-pratico-workflow-base/fc08-m08-a13-criando-planejamento-de-implementacao-da-fase-02.md) →

## Resumo da plataforma

### Classificação da atividade
A atividade é prática. O foco está em aplicar IA ao fluxo de versionamento do projeto, especialmente na criação de branches, commits descritivos e pull requests com apoio de plugins e comandos integrados ao ambiente de desenvolvimento.

### Commit como parte da qualidade do workflow
Commit não é um detalhe operacional; ele registra a intenção da mudança e influencia rastreabilidade, revisão e manutenção. Commits pequenos e descritivos reduzem ambiguidade, facilitam auditoria e tornam o histórico útil para entender a evolução da fase implementada. Quando esse padrão é automatizado com IA, o ganho não é só velocidade, mas consistência na qualidade do histórico.

### Branches no fluxo baseado em GitFlow
Retomando a convenção já definida no projeto, a `main` permanece como branch principal e a `dev` concentra a integração das features antes do merge final. A aplicação nova aqui está em usar a IA para respeitar esse fluxo, em vez de apenas gerar um commit isolado. Isso evita mudanças feitas no lugar errado e mantém a estrutura de integração alinhada ao processo do time.

### Skills e commands para operações de Git
Commands ou skills encapsulam operações recorrentes de Git em ações mais guiadas e padronizadas. Em vez de escrever manualmente cada passo, a IA pode receber a intenção — como criar commit ou abrir pull request — e transformar isso em uma sequência consistente com as convenções do projeto. Esse padrão é especialmente útil quando a empresa já possui formato de título, descrição e critérios para PR.

### Plugin de Git no Cloud Code
O plugin `git commands` adiciona comandos prontos ao ambiente, reduzindo o atrito para executar operações comuns de versionamento. Após instalar e recarregar os plugins, comandos como `/commit` passam a gerar mensagens descritivas com base nos arquivos staged e nas convenções definidas. O valor aqui está em transformar boas práticas de Git em comportamento padrão, sem depender de disciplina manual a cada alteração.

### Comando `/commit`
O `/commit` lê os arquivos preparados para commit e produz uma mensagem descritiva alinhada às `git conventions` do projeto. Isso elimina a necessidade de redigir tudo manualmente e reduz mensagens vagas ou inconsistentes. Como a fase já foi implementada e revisada anteriormente, o comando atua como a etapa final de empacotamento sem exigir novo contexto de planejamento ou escolha de modelo.

### Limpeza de branches com `clean-gone`
O `clean-gone` remove branches locais que já foram apagadas no repositório remoto. Essa limpeza evita acúmulo de referências obsoletas e reduz confusão na navegação entre branches antigas e ativas. Em times que criam muitas branches de feature, automatizar essa manutenção preserva um ambiente local mais confiável.

### Automação completa com `commit-push-pr`
O `commit-push-pr` encadeia commit, push e abertura de pull request usando GitHub CLI. Isso concentra em um único comando uma sequência que normalmente exige várias etapas manuais e repetitivas. Quando combinado com IA, o fluxo passa a gerar também título e descrição da PR com base nas mudanças realizadas, mantendo padronização sem perder produtividade.

### Uso de `git stash` para corrigir o ponto de partida
Se alterações foram feitas antes da criação correta da branch, o ajuste seguro é guardar o estado atual com `git stash`, criar a branch a partir de `dev` e depois reaplicar as mudanças. O ponto importante não é o comando em si, mas preservar o fluxo correto de branching mesmo quando o trabalho começou no lugar errado. Se houver conflito ao reaplicar com `git stash apply`, a resolução precisa acontecer antes do commit final.

### Auditoria do histórico e autoria assistida por IA
O `git log` continua sendo a verificação final de que o commit realmente descreve o que foi entregue, como integração com `PORT`, infraestrutura de migration e documentação de networking no Docker Compose. Incluir metadados sobre o modelo usado, como Cloud Sonnet, melhora rastreabilidade e auditoria, principalmente quando se deseja distinguir contribuição humana de geração assistida. Esse registro não substitui revisão humana, mas torna a origem da mudança explicitamente documentada.

### Automação do Git como extensão do workflow com IA
Retomando o workflow assistido por IA já estabelecido, o versionamento também pode ser automatizado sem perder controle técnico. A meta não é terceirizar decisões importantes ao agente, e sim transformar tarefas repetitivas em operações consistentes, auditáveis e aderentes ao padrão do projeto. Quando commit, push e PR seguem convenções automatizadas, o fluxo inteiro ganha qualidade e reduz erro operacional.

## Transcrição

**[00:00]** Nesta aula, nós vamos fazer o commit da implementação da fase 1. E muitas vezes nós podemos menosprezar essa situação, mas ela também é muito importante. Essa parte que está aqui no nosso workflow de fazer o commit faz com que eu tenha commits descritivos, que se tenham branches que sejam adequadas, e isso são detalhes que fazem toda a diferença. Eu posso chegar para a IA e pedir para ela fazer o commit? Sim. Mas eu nem abri aqui uma branch nova. Mas pelo menos algumas coisas nós já fizemos no projeto.

**[00:46]** Falamos que a branch main é a principal. Nós vamos trabalhar aqui com as branches no estilo de GitFlow. Os commits precisam ser pequenos e descritivos. Tem aqui a forma de trabalhar que o dev... onde nós vamos fazer a integração das features e depois fazer o merge, isso que está sendo dito aqui. Então, quando o dev está estável, ele vai fazer o merge para o main. Ok. Mas nós podemos organizar esse fluxo tendo comandos, pode ser, agora tudo se fala em skill, porque command acaba ficando obsoleto, mas em outras plataformas ainda temos commands. Podemos ter command para fazer commit.

**[01:33]** para poder criar uma pull request, isso aqui não é difícil de contar, você pode pedir para a sua IA criar essas skills. Ah, eu quero criar a pull request que tenha um título que descreva, baseado nos arquivos que foram modificados, essa funcionalidade, ou abra para que eu determine esse título, e aí ela vai colocar uma descrição seguindo tal padrão que eu uso aqui na minha empresa. Mas eu quero mostrar que na parte de plugins do Cloud Code, Nós podemos digitar git e tem esse git commands aqui que ele vai fazer a instalação dele aqui. Vamos fazer um reload plugins. E agora, ao digitar barra commit, nós temos acesso, na verdade, aos três. São três comandos.

**[02:26]** Esse barra commit vai pegar os arquivos que estão para serem comitados, vai fazer um commit descritivo. Ele já é preparado para criar... O commit ainda vai seguir aquelas boas práticas que está descrita aqui. Onde está a parte do git conventions. Então, ótimo. Temos o clean -gone, que é para poder fazer aquela limpeza que você fica com um monte de branches locais que já não estão sendo nem utilizados. Ele vai buscar branches que na verdade já foram excluídas no seu repositório principal, e que ainda estão locais na sua máquina. Então, ele exclui. E um commit push PR. Ele já faz o commit, o push e abre uma pull request usando o GitHub CLI.

**[03:23]** Você pode fazer tudo com ele. Você cria repositórios, Cria pull requests, issues e etc. Então, isso aqui já dá uma outra dinâmica para a produtividade. Eu posso simplesmente fazer um `git commit`, mas, na verdade, eu quero... Eu poderia fazer um comando para isso. Quero criar uma branch de implementação desta fase. A que ponto chegamos? A gente não faz mais um `git checkout`. A dev já existe. Eu vou criar a partir dela. Há mudanças que não foram feitas no commit. Eu não abri isso ainda. Então, ele está... O que eu prefiro fazer? Comitar as mudanças na main.

**[04:18]** Fazer um `git stash` criar a partir do dev, que seria o correto a se fazer, então vou colocar um 2 para ele fazer esse git stash, isso se não tiver conflito com alguma coisa. Ah, eu tenho conflito com o que está no dev. Pronto, então ele resolveu já. Você já fez o `git stash apply`? É importante perguntar. Sim, então pronto. Então, agora, vamos só para desencargo de consciência, depois nós voltamos aqui para verificar os arquivos que estão modificados.

**[05:10]** Tem o arquivo da fase, que tem as modificações, tem as quatro fases, ok. Aí temos a decisão técnica 1, que a outra já estava, já fazia parte. Eu tenho que depois fazer um merge, porque da forma que eu fiz aqui o commit, a decisão técnica 2 não veio para cá. Mas não tem problema. Então agora nós fazemos um `git commit` apenas, e ele vai fazer o commit.

**[06:00]** Não precisa colocar um modelo como o Opus, com o `iforthide`, não precisa de nada disso. Aí fase 1, vamos fazer aqui um `git log`, então fase 1 ele vai integrar com o port, adicionar a infraestrutura de migração, documentar. Networking no Docker Compose. Tem esses diagramas que eu tinha, que eram questões aqui que eu estava trabalhando com o Scaled Draw. Qual autor? Cloud Sonnet. Tem pessoas que gostam de usar esse padrão, de colocar QA, que fez... Eu gosto disso porque... Deixa claro o que a IA fez e qual modelo que fez, porque depois se precisar ser auditado, verificar várias outras questões, não sabemos de onde que isso veio.

**[06:53]** Pode-se colocar até mais detalhes aqui. Então pronto, fizemos esse commit, fechamos esse cenário. Então nós podemos ainda melhorar muito mais esse ponto. Então procure com a sua ferramenta se ela não tem isso. E na verdade você consegue encontrar esse plugin nas... dependências ali da Anthropic e jogar para a sua ferramenta também. Mas normalmente, como o GitHub Copilot já tem isso, mas não fique fazendo as coisas manuais, nem aquela questão que o commit tem... Porque aqui também nós podemos automatizar o nosso trabalho e faz com que seja produzido com muito mais qualidade. Mais riqueza. Evitando quaisquer erros que estejam acontecendo.

**[07:39]** A questão é que o nosso fluxo está indo totalmente para IA, Até mesmo o commit do Git.

---

← [Simplificando código implementado](../m08-projeto-pratico-workflow-base/fc08-m08-a11-simplificando-codigo-implementado.md) · [Criando planejamento de implementação da fase 02 - auth](../m08-projeto-pratico-workflow-base/fc08-m08-a13-criando-planejamento-de-implementacao-da-fase-02.md) →
