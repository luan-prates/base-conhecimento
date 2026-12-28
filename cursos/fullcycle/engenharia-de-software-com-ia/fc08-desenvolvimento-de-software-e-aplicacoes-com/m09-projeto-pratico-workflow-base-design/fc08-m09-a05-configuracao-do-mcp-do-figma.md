---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Design system"
aula: 5
titulo: "Configuração do MCP do Figma"
duracao: "12:19"
status: transcrita
conteudo_id: 17923
video_id: "21893437-867e-4929-a3a3-5907eb2a97a0"
temas: []
---

# Configuração do MCP do Figma

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Design system](fc08-m09-projeto-pratico-workflow-base-design.md)

← [Plano do figma e limites do MCP](../m09-projeto-pratico-workflow-base-design/fc08-m09-a04-plano-do-figma-e-limites-do-mcp.md) · [Usando os servidores MCP do Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a06-usando-os-servidores-mcp-do-figma.md) →

## Resumo da plataforma

### Classificação da aula
Practical.

### MCP remoto e MCP local no Figma
Retomando a distinção entre agentes de primeira e segunda classe, o MCP remoto do Figma expõe leitura e escrita, enquanto o MCP local fica restrito principalmente à leitura. Essa diferença muda o papel do agente no fluxo de trabalho: no remoto ele consegue atuar sobre o design, e no local ele consulta o contexto disponível no Figma Desktop. A escolha entre os dois depende tanto da capacidade desejada quanto do sistema operacional em uso, já que o modo local exige o aplicativo desktop do Figma.

### Dependência do Figma Desktop no modo local
O servidor MCP local depende do Figma Desktop em execução na máquina, por isso o fluxo funciona em Mac e Windows, mas não em Linux. Nesse cenário, o remoto deixa de ser apenas uma alternativa e passa a ser o caminho viável para integração. O ponto central não é só instalar o cliente, mas manter o aplicativo ativo para que o servidor local fique disponível.

### Instalação via plugin no Claude Code
A integração por plugin entrega mais do que a definição do MCP: ela inclui também prompts, skills e configurações associadas. Isso evita uma instalação incompleta, porque o agente passa a ter o pacote operacional necessário para fazer tool calls relacionadas ao Figma. Quando a instalação é feita no escopo do projeto, o MCP fica restrito àquele workspace, o que reduz poluição em projetos que não usam design integrado.

### Escopo global versus escopo de projeto
Instalar o plugin globalmente torna o MCP do Figma disponível em qualquer projeto aberto no Claude Code. Essa abordagem é conveniente, mas aumenta acoplamento entre ambiente e ferramenta, além de ativar recursos desnecessários em contextos onde o Figma não será usado. O escopo de projeto é mais controlado porque registra a configuração no `settings.json` apenas onde ela faz sentido.

### Plugin não é apenas MCP
Um plugin pode encapsular o servidor MCP junto com assets operacionais que o agente precisa para trabalhar bem, como skills oficiais do fornecedor. Isso importa porque o comando isolado do servidor local não traz automaticamente esse conjunto complementar. Se a instalação for manual, as skills precisam ser adicionadas separadamente, inclusive a partir do repositório oficial ou do catálogo exposto em `skills.sh`.

### Autenticação e economia de contexto
Depois da instalação do plugin, o servidor do Figma aparece na listagem de MCPs e exige autenticação via navegador. O login vincula a conta ao ambiente de execução e habilita o uso efetivo das tools e skills. Quando o Figma não estiver em uso no projeto, desabilitar o MCP reduz consumo de janela de contexto e evita gasto desnecessário de tokens, o que é especialmente relevante em fluxos longos com múltiplas integrações.

### Skills do Figma e invocação direta
As skills do Figma podem ser acionadas implicitamente pelo prompt ou explicitamente pelo usuário. Essa diferença dá controle sobre o fluxo: em vez de esperar que o agente escolha a ação, você pode invocar uma operação como criação de arquivo de design de forma direta. O resultado é um comportamento mais previsível, útil em tarefas operacionais e em validação da integração.

### Ativação do servidor local no Figma Desktop
No Figma Desktop, o servidor local é habilitado a partir do Dev Mode pela opção `Enable Desktop Server`. Ao ativar esse recurso, o aplicativo expõe um endpoint local na porta `3845`, que passa a ser consumido pelo cliente MCP. Como o processo roda na própria máquina, não há necessidade de autenticação adicional no servidor local.

### Configuração manual do MCP local
A configuração do MCP local é feita adicionando uma entrada no arquivo JSON de configuração, ao lado de outros servidores já usados no ambiente, como Postgres. Nessa entrada, o tipo do servidor usa HTTP e aponta para o endpoint local exposto pelo Figma Desktop. O cuidado principal é evitar conflito com o plugin remoto, porque o cliente tende a priorizar a integração já instalada se ela continuar habilitada.

### Comparação de tools entre local e remoto
O MCP local expõe um conjunto reduzido de tools, essencialmente voltado à leitura do contexto de design. Já o remoto, fornecido pelo plugin, apresenta um conjunto muito maior, incluindo tools de escrita; no exemplo mostrado, o total chega a 19 tools. Essa diferença operacional confirma a distinção já estabelecida entre acesso consultivo no local e atuação completa no remoto.

### Instalação manual de skills oficiais
As skills oficiais do Figma também podem ser instaladas manualmente a partir do repositório correspondente. Esse caminho é útil quando você quer inspecionar, adaptar ou corrigir uma skill dentro do projeto, em vez de consumir o pacote fechado do plugin. A contrapartida é assumir mais responsabilidade de manutenção, porque o modelo pronto do plugin deixa de centralizar essa gestão.

## Transcrição

**[00:00]** Nesta aula, nós vamos fazer a configuração do MCP do Figma para que nós possamos implementar o design no código e também fazer modificações no design ali no palco do Figma. Nós vimos que existem duas opções de servidor MCP, o remoto e o local. A diferença entre elas é justamente que o remoto permite leitura e escrita, ou seja, o agente de IA... É um agente de primeira classe, um cidadão de primeira classe, enquanto no MCP local ele vai ser um cidadão de segunda classe, apenas para leitura. Nós vamos fazer as duas configurações nesta aula, começando pelo MCP local. Para que ele funcione, é necessário que você baixe o Figma para a sua máquina.

**[00:46]** Baixe o aplicativo desktop. Nós temos Figma para o Mac e para o Windows. Para o Linux ainda não temos essa disponibilidade. Por isso que, se caso você estiver no Linux, você pode usar o remoto. Então, na verdade, ele se adapta a qualquer tipo de sistema operacional. Mas, uma vez que foi baixado, nós vamos fazer a instalação desse servidor MCP. Tem um artigo dentro do Figma Learn, que eu não vou colocar o link aqui no histórico, é só você pesquisar. no Google Figma MCP Install, e é justamente esse artigo aqui. Então, ele tem toda a explicação do que é necessário fazer, mas ele mostra a tabela de compatibilidade com as ferramentas de inteligência artificial.

**[01:43]** Então, temos aqui o Cloud Code suportado, o Cloud Desktop, o Codex. Copilot CLI, no caso não use o Copilot, aquele padrão ali do VS Code, faça adaptação para o Copilot CLI, tem também para o Cursor. Todas essas ferramentas aqui vão permitir que você faça via plugin, que já faz totalmente a configuração necessária. Outras, você vai precisar instalar uma extensão ou fazer outras configurações. Então, você pode clicar. exatamente na ferramenta que você quer, e aí ele vai mostrar dois modos, justamente o servidor remoto e o servidor local.

**[02:29]** Vindo aqui para o servidor local, ele vai orientar que eu rode esse comando do Cloud para poder adicionar o servidor MCP. Isso aqui está certo, porém, tem uma cilada em relação a essa configuração, porque o servidor MCP do Figma... vai funcionar muito bem contendo as skills também que foram criadas pela empresa. Porque essas skills vão ser carregadas para que o agente de IA saiba como fazer as tool calls, principalmente quando ele está implementando o design e também fazendo as mudanças lá no palco do Figma. Então, esse comando aqui não seria suficiente.

**[03:17]** Nós vamos para o remoto. Aí tem aqui este comando, que eu vou rodar no meu terminal. Então, vamos abrir o Cloud Code. E aí existem duas formas de você instalar isso. Na verdade, deixa eu tirar essa parte aqui. Existem duas formas de instalar. Essa aqui vai ser uma instalação global, se eu colocar exatamente dessa forma. Então, eu vou ter esse MCP disponível para... qualquer projeto que eu abrir com o Cloud Code. Não é isso que eu quero, porque às vezes tem projetos que eu não vou usar o Figma, então eu quero habilitar somente no escopo do projeto. Por isso que está com esse alias aqui de scope project, porque ele só vai adicionar aqui.

**[04:04]** Pronto. Isso vai fazer com que no settings.json seja adicionada essa linha do plugin. Qual a diferença do plugin para o MCP? Pode vir prompts, skills, configurações de MCP. Então, nós já instalamos o pacote completo, principalmente a questão das skills e do MCP. Porque se a gente fizesse aquele comando da forma que ele está ali para o servidor local, eu teria que instalar, essas skills estão disponíveis ali no skills.sh, que nós já usamos aqui nas aulas, teria que instalar todas de forma manual.

**[04:52]** Então vamos abrir o Cloud Code novamente para ver se isso está configurado. Então eu digito aqui /MCP, então temos aqui o do Postgres que já estava funcionando, do Context7 e aqui o do Figma, que ele já veio por conta do plugin, então ele é marcado com essa tag. Como você vai fazer a primeira autenticação, então... Dê um enter, vai vir nessa tela e selecione esse authenticate, que no caso para mim é reauthenticate porque eu já estou autenticado. E aí vem uma dica importante, no momento que você não estiver utilizando o Figma ali no seu projeto, nós economizamos janela de contexto fazendo um disable. Então, desabilite quando você não estiver utilizando essas coisas, até mesmo ele vai acabar desabilitando outras configurações.

**[05:45]** Sempre trabalhe economizando tokens. Quando você clicar aqui em Authenticate, ele vai abrir o browser, vai pedir para que você faça o login com a sua conta e tudo mais. Voltando aqui, nós temos também as Skills. Então, se eu digitar Figma, eu tenho várias Skills que podem ou ser acionadas sob demanda, dependendo do prompt, ou podem ser acionadas diretamente, como eu estou fazendo aqui. Ah, eu quero criar um novo arquivo. Então, eu já posso fazer essa invocação, ele vai chamar o plugin do Figma e aí vai fazendo a interação para que eu possa desempenhar o trabalho que eu quero.

**[06:33]** Então, olha só, ele criou um novo arquivo de design para que eu possa trabalhar. Então, já funciona de forma totalmente automática. Aqui nesse caso, nós já estamos trabalhando com o MCP remoto. Eu queria começar pelo local, mas essa instalação já facilitou a vida. Então, o ponto agora para a gente poder trabalhar com o local é abrir o Figma Desktop. Então, aqui, eu vou até colocar um zoom na tela, onde eu estou aqui com o mouse, existe Essa parte do design, que é a parte padrão para poder fazer as modificações, A parte de desenho, se eu quiser fazer...

**[07:25]** Desenhos livres, e a parte do Dev Mode. Então, eu ativo essa parte do Dev Mode. Aqui no painel direito, tem O Enable Desktop Server. Então, eu habilito. Aí, ele Vai falar que eu posso adicionar com um clique para o VS Code, Não é isso que eu quero. A questão é estar com esse Enable aqui. Então, ele vai rodar um servidor local na porta 3845, e Aí nós vamos fazer a nossa configuração. Então, eu vou pegar aqui um objeto que eu já tenho, e Vou colocar exatamente aqui no meu arquivo JSON que eu já tinha antes.

**[08:18]** Então, eu tenho o do Postgres, agora eu tenho o do Figma. E aí o tipo do servidor, Ele vai usar o protocolo HTTP. Local não precisa de autenticação. Porque você já está com o aplicativo desktop rodando na sua máquina. Então, fazendo dessa forma, nós temos que tomar cuidado, porque ao abrir Cloud Code, Uma vez que você fez aquela instalação do plugin, Ele vai usar o servidor MCP remoto. Então, nós temos que chegar aqui No plugin e fazer um disable nele. E deixar somente esse que está aqui em cima, que tem as tools.

**[09:08]** Vou até habilitar de volta para a gente poder ver a comparação. Vou fazer o enable aqui. Vamos colocar as tools disponíveis. Nós temos as tools apenas de leitura. Apesar de que esse create design system rules parece que ele vai criar alguma coisa lá, Mas é uma tool para que ele faça... A criação das regras de design dentro da fundação de IA. Agora, quando nós olhamos para o Do plugin, que vai ser o remoto, olha a quantidade de tools que nós temos. Vão ser todas aquelas tools existentes, mais Uma série de outras tools, que quando ela está com esse vazio, É uma tool de escrita.

**[10:06]** Então, são no total... 19 tools. Então, é muita coisa. Então, vamos deixar aqui Desabilitado. Então, OK. Por padrão, sempre eu gosto de iniciar o Cloud Code novamente. Então, fazendo aqui o MCP, Vai estar o nosso conectado. Então, Se está conectado, ele conseguiu ver tudo bonitinho. Então, agora nós conseguimos... Trabalhar aqui. No skills.sh, ao digitar Figma, Nós temos todas as skills que podem ser instaladas.

**[10:56]** Veja que todas aqui estão marcadas com esse Figma MCP Server Guide. São essas. Podem ser, na verdade, essa aqui de cima. Na verdade, todas essas aqui, né? Todas que estão com Figma barra. São as que são mais instaladas e são oficiais. Ao clicar nesse repositório, Nós vamos ver aqui o repositório totalmente do servidor e aqui na parte de Skills, as Skills disponíveis. Só quero mostrar isso aqui para demonstrar que pode ser instalado de forma manual. Você pode rodar aqui o comando. E instalar diretamente ali dentro do seu projeto, se caso você quiser fazer algo mais manual, quer pegar a skill e fazer alguma correção, alguma mudança.

**[11:46]** Então, é possível. Aí é diferente trabalhar com o plugin. A questão do plugin é que você está trabalhando com todo o modelo que está sendo proposto pelo próprio Figma. Ok, então fizemos aqui as duas configurações. A do remoto já estava... Implícita com aquela instalação, Na próxima aula nós vamos brincar com os dois servidores MCPs para a gente verificar que está tudo ok e entender como que as coisas acontecem.

---

← [Plano do figma e limites do MCP](../m09-projeto-pratico-workflow-base-design/fc08-m09-a04-plano-do-figma-e-limites-do-mcp.md) · [Usando os servidores MCP do Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a06-usando-os-servidores-mcp-do-figma.md) →
