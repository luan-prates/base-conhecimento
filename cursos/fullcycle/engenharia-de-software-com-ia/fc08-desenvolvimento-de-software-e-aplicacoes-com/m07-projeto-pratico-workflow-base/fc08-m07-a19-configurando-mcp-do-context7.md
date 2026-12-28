---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Fundamentos"
aula: 19
titulo: "Configurando MCP do Context7"
duracao: "12:57"
status: transcrita
conteudo_id: 17695
video_id: "f1479d82-53f9-497f-a3ac-3abee52a776f"
temas: []
---

# Configurando MCP do Context7

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Fundamentos](fc08-m07-projeto-pratico-workflow-base.md)

← [Workflow dos servidores MCP do projeto](../m07-projeto-pratico-workflow-base/fc08-m07-a18-workflow-dos-servidores-mcp-do-projeto.md) · [Configurando MCP do PostgreSQL](../m07-projeto-pratico-workflow-base/fc08-m07-a20-configurando-mcp-do-postgresql.md) →

## Resumo da plataforma

### Context7 como fonte textual versionada
O Context7 funciona como um repositório central de documentações já estruturadas em texto e com suporte a versionamento. Retomando o uso do servidor de documentação já estabelecido, o ganho novo aqui é consultar a versão exata da biblioteca ou framework em vez de depender de conhecimento treinado potencialmente desatualizado. Isso muda o planejamento e a implementação porque a IA passa a trabalhar com documentação assertiva para a versão instalada no projeto. A segmentação por biblioteca, tema e versão também reduz a necessidade de varrer páginas inteiras de documentação.

### Vantagem sobre scraping direto de HTML
Consultar a documentação pelo Context7 evita o custo de buscar HTML bruto e extrair apenas o conteúdo útil. Quando a IA acessa uma página comum, ela precisa ignorar tags, scripts e outros elementos irrelevantes antes de chegar ao texto que interessa, o que consome tempo e tokens. Com o Context7, a entrada já vem em formato textual mais limpo e mais próximo do que o modelo realmente precisa processar. O resultado é uma consulta mais eficiente e com menos desperdício de contexto.

### Autenticação e limites de uso
O serviço pode ser usado gratuitamente, com opção de plano pago para ampliar limites. O uso anônimo existe, mas impõe restrições maiores; por isso, gerar um API token tende a ser a configuração mais prática para uso recorrente. Esse token é informado no registro do servidor MCP na máquina local. Em ambientes de desenvolvimento, isso reduz atrito operacional e evita depender de sessões anônimas mais limitadas.

### Escopo de instalação: usuário versus projeto
A instalação do servidor MCP pode ser feita no escopo do usuário ou no escopo do projeto. No escopo do usuário, a configuração fica disponível para qualquer projeto da máquina, o que simplifica o reaproveitamento do mesmo token e da mesma integração. No escopo do projeto, a configuração fica local ao repositório, tipicamente em um arquivo como `.mcp`, o que favorece isolamento e portabilidade controlada. A escolha depende do equilíbrio desejado entre conveniência global e encapsulamento por projeto.

### Segurança da API key no terminal
Inserir a API key diretamente em comandos de terminal pode gravá-la no histórico do shell, como Fish, Bash ou Zsh. Isso cria um risco real de exposição local, especialmente em máquinas compartilhadas, backups automáticos ou inspeções futuras do histórico. A mitigação mínima é impedir o registro do comando no histórico ou remover a entrada logo depois; idealmente, o segredo deve ser passado por mecanismos mais seguros quando disponíveis. O ponto central é tratar a chave como credencial, não como texto descartável.

### Visualização e gestão do MCP no cliente
Depois de instalado, o servidor aparece na interface do cliente MCP e pode ser inspecionado, reconectado ou desabilitado. Retomando o mecanismo de descoberta de tools já visto antes, o cliente identifica quais operações o servidor expõe e as disponibiliza para uso do modelo. No caso do Context7, as tools são de leitura, então a integração serve para consulta de documentação sem alterar estado externo. A configuração global do usuário também pode ser ajustada diretamente no arquivo de configuração do cliente, como `.claude.json`.

### Descoberta de tools e impacto na janela de contexto
A descoberta de tools não precisa mais despejar todas as ferramentas de todos os servidores na janela de contexto de uma vez. Em clientes mais otimizados, apenas o necessário é carregado ou exposto sob demanda, o que reduz pressão sobre contexto e custo. Mesmo assim, esse comportamento depende da ferramenta usada, então vale monitorar a barra de contexto e revisar integrações desnecessárias. Servidores ativos demais ou conectores irrelevantes continuam sendo fonte de ruído operacional.

### Invocação implícita do Context7 em planning e implementação
Depois de configurado, o Context7 pode ser chamado por intenção, sem exigir que o prompt mencione explicitamente “MCP”. Ao pedir algo como implementar autenticação usando Context7, o cliente já consegue resolver o servidor e iniciar as consultas adequadas. Isso vale tanto para planning quanto para implementação, desde que a integração esteja ativa. O fluxo prático é: o cliente invoca a tool, recebe a documentação relevante e repassa esse conteúdo ao modelo como contexto atualizado.

### Consulta seletiva de trechos da documentação
A consulta não precisa recuperar a documentação inteira de uma biblioteca. O modelo pode pedir apenas trechos relevantes, como autenticação JWT, Passport, Guards ou configuração de um módulo específico, o que melhora precisão e reduz descarte posterior. Esse recorte é importante porque documentações extensas misturam muitos assuntos irrelevantes para a tarefa atual. Quanto mais específica for a busca, maior a densidade informacional do contexto retornado.

### Instruções globais para forçar consulta por versão
Uma instrução global no projeto pode tornar obrigatória a consulta à documentação antes de implementar features relevantes. A regra útil aqui é exigir verificação da versão instalada, buscar a documentação correspondente, ignorar conteúdo deprecated ou incompatível quando o projeto permitir e avisar quando houver discrepância entre a documentação encontrada e a versão real. Também faz sentido liberar exceções para tarefas triviais, como declaração de variáveis, controle básico de fluxo ou CRUDs simples. Isso transforma o uso do Context7 de opcional em política operacional de engenharia de contexto.

## Transcrição

**[00:00]** Nesta aula, nós vamos instalar e configurar o servidor MCP do Context7, que é um GitHub das documentações. Ele é provido pela Upstash, que já é uma empresa muito conhecida por fornecer serviços na internet. E aqui nós podemos registrar qualquer tipo de documentação para qualquer coisa. Então temos aqui os mais populares, como o do próprio Next.js. Então a Vercel foi e registrou a documentação aqui. Nós podemos clicar e acessar toda a documentação. Nós temos também documentações mais específicas. O que você acessa na página da documentação da biblioteca, do seu framework, ela vai estar segmentada aqui também. Você pode fazer pesquisas. Ah, eu quero ver.

**[00:55]** o que tem aqui em relação ao Midori. Então, ele vai mostrar para mim. Imagina que a IA também vai fazer a mesma pesquisa. Eu consigo ter versionamento dessas documentações. Então, se você tiver uma versão mais antiga do Next.js, você vai pedir para a IA fazer a avaliação focando na sua versão específica. Então, ela vai pegar a versão 13, 14, 12, enfim. Então, isso aqui muda totalmente a dinâmica na hora de tanto planejar quanto implementar, porque nós temos os dados da documentação assertivos. Diferente de chegar no site, colocar aqui o NestJS, eu poderia pedir para a IA fazer a consulta diretamente na documentação? Sim, ela tem lá uma ferramenta dela, agora fica mais claro esse conceito de ferramenta, para ela puxar... o HTML, mas veja que ela vai ter que puxar esse HTML e tirar tudo que não é relevante, todas as tags, código JavaScript e pegar apenas o texto.

**[02:04]** Imagine o quanto de tempo a mais que ela vai fazer isso, mesmo que seja rápido, e o quanto de tokens, porque isso acaba consumindo tokens também. Então aqui nós já consumimos totalmente em texto, o que é muito bom. Esse serviço tem um uso gratuito, mas você pode adquirir o plano pago para ter mais limites. O plano free atende à maioria dos casos e é necessário você criar uma API token, porque na hora que você faz o registro do servidor MCP dentro da sua máquina, ele vai pedir, na verdade não é obrigatório, mas se você passar a sua API key você vai ter... uma limitação. Você pode usar o serviço de modo anônimo, mas aí ele é mais limitado ainda. Então, cria-se aqui o token, você vai copiar e colocar no comando que a gente vai fazer logo em seguida.

**[02:58]** Na parte de instalação, mostra uma forma de instalação através do NPX, mas nós temos uma ferramenta específica. Então, aqui ele vai mostrar como instalar no Cloud Code, no curso Open Code. enfim, outras ferramentas. Então, com o Cloud Code, vai ser exatamente este comando aqui, que nós vamos colocar no terminal. Este comando, que é focado no Cloud, ele está adicionando esse servidor MCP nas configurações do Cloud no escopo do usuário. Nós poderíamos adicionar no escopo do projeto, então ele criaria essa configuração. Aqui na raiz, num arquivo .mcp. Quando fica no escopo do usuário, ela Já fica a mesma configuração para qualquer projeto poder utilizar.

**[03:50]** Então você escolhe como fazer. A minha configuração é a do escopo do usuário, porque imagina o que você vai fazer para cada projeto, você vai ter que guardar a sua API Key ou ficar gerando uma toda hora. Agora, aqui tome cuidado, porque se você coloca a sua API Key aqui, e você está... com um terminal como esse, como o Fish, até mesmo o Bash, o Zsh, isso acaba ficando no histórico do seu terminal. Então você pode colocar um comando antes para que ele não guarde esse histórico, você digita o comando pronto, fecha o terminal e abre de novo e continua trabalhando, porque aí nada ficou armazenado, ou depois você vai lá no arquivo de histórico e remove essa entrada. Tome cuidado, porque isso fica registrado lá. Tem outras maneiras também de fazer, é só uma questão porque isso aqui pode ser ingênuo de você colocar dessa forma, e aí essa API Key sua pode ser utilizada.

**[04:51]** Depois de fazer essa instalação, que no caso eu já fiz, como que isso vai ficar na ferramenta? Até um detalhe que você pode fazer isso no próprio VS Code, quando você faz aqui a parte de MCP. Você vai encontrar aqui o MCP do Context7. Você pode instalá-lo, eu tenho ele também adicionado aqui, e ele vai te pedir essa API Key. Então, ele fica de forma global também no projeto. Ele tem suporte a várias ferramentas. Digitando barra MCP, nós temos todos os servidores MCPs que estão adicionados.

**[05:38]** Tem os do projeto, que eu não tenho nenhum ainda. O do Postgres vai ser um específico do projeto e esse que são dos usuários. Então, essa configuração fica na sua pasta de usuários. Está aqui na minha pasta de usuários .cloud .json. Posso chegar lá e fazer alguma modificação que eu queira. Então, ele está conectado. Isso significa que o cloud já vai descobrir aquelas duas tools. Lembrando o conceito que a gente está falando, ele precisa descobrir o que está no servidor MCP para saber o que usar. Quando você dá um Enter nele, você pode ver as duas tools que são apenas de leitura, elas não fazem nenhuma mudança.

**[06:23]** Você pode reconectar no seu servidor, porque é um servidor que você precisa acessá-lo, ou desabilitá-lo se você não quer usar esse servidor MCP. Esse caso aqui seria para usar em todo projeto, mas você... Pode ter servidores MCPs que você quer desabilitar por qualquer motivo. Às vezes tem muitas tools que não são necessárias, apesar que, como a gente falou, essas tools são hoje otimizadas. Eu não lembro se eu falei isso na última aula, mas esse descobrimento das tools, como eu tenho duas aqui, eles não vão totalmente como iam antes. Eu pego todas as tools dos servidores e coloco... Lá na LLM para ela saber para encher a janela de contexto.

**[07:09]** As ferramentas hoje colocam somente o que é necessário, mas na verdade isso depende da ferramenta também. Então a gente tem que tomar cuidado. É bom que você rode em barra de contexto, ou você veja como está a janela de contexto do que você está fazendo, porque por exemplo aqui eu não tenho nada. Então essas três primeiras partes aqui são do system prompt, aí eu vou ter custo e... Custom Agent, que é alguma coisa que eu tenho habilitada, que não está consumindo muito, arquivo de memória 1%, então eu tenho aqui um espaço enorme. Aí ele está mostrando aqui o que ele está habilitado. Esses dois aqui de Gmail e Google Calendar, não têm necessidade nenhuma, eu poderia desabilitar.

**[07:58]** Ele está mostrando... do que eu ativei, e esse outro aqui de IDE que precisa, então poderia desabilitar esses dois aqui de cima. Isso, como ele carrega sob demanda agora, pode até não fazer diferença, então até que não tem problema deixar isso aqui, mas nós devemos ficar atentos a isso. A questão agora é que quando eu faço isso, eu posso chegar e falar assim, quero implementar a autenticação do projeto, use o context -7. Eu não preciso falar MCP ou algo do tipo, ele já vai entender o que é.

**[08:45]** Independente se seja o modo planning ou implementação, por termos colocado isso, ele já vai lá no serviço. Então nós vamos ver ele realizando isso. Eu vou cortar o vídeo porque ele vai começar a explorar o projeto antes, mas daqui a pouco ele vai começar a chamar as tools. Pronto, então aqui ele mostra... o servidor MCP e a tool que ele está querendo invocar. Então significa que ele vai, imagina como se fosse uma função, vai passar o nome da biblioteca e autenticação JWT. A questão é que eu não preciso acessar tudo, eu só quero esse trecho. Então isso também é otimizado, porque numa documentação, às vezes, tem um monte de coisas e isso teria que ser descartado.

**[09:34]** Então eu quero resolver isso aqui, ele está me pedindo permissão, porque eu não coloquei. Nada automático. Pronto, ele fez a execução, então imagina que o servidor MCP executou, voltou para o Cloud Code, o Cloud Code passou essa informação lá para o modelo, e aí agora ele vai fazer o Carry Docs, ele pode fazer vários. Então ele vai acessar a documentação oficial, autenticação JWT, Passport, Guards e etc. E depois vai fazer uma outra para a questão de configuração de um módulo. do JWT, que é algo do próprio Nest, ele tem um módulo dele lá, que a informação que foi retornada já retornou alguns insights, e aí a LLM resolveu pesquisar dessa forma. Então, ele está me pedindo autorização para executar as duas tools que vão ser de consulta. Então, ela vai retornar todos esses dados para o Cloud Code, o Cloud Code envia para a LLM, então a LLM tem todo esse contexto agora, esse contexto atualizado, então ele tem toda a documentação necessária.

**[10:37]** Mas nós podemos adicionar uma instrução global, isso aqui também vou deixar referenciado no projeto, porque a LLM vai fazer inferências, vai buscar essas documentações, mas eu vou deixar bem claro para ela que antes de implementar qualquer feature, ela precisa usar o serviço para olhar documentações relevantes. E aí eu coloquei um passo a passo do que ela deve fazer. Verifique a versão instalada, porque às vezes ela não verifica. Busque a documentação correspondente. Nós devemos desconsiderar questões que estão depreciadas ou incompatíveis. E isso aqui é uma referência. Dependendo do projeto que você está, você vai trabalhar com questões depreciadas ou incompatíveis.

**[11:25]** Então isso precisa ser ajustado. Mas a gente tem um projeto Greenfield, nós temos essa liberdade. E aí é para seguir a documentação oficial, ao invés... dos dados treinados, justamente porque os dados treinados podem estar desatualizados. E é para fazer um skip de verificar a documentação para situações triviais, como declaração de variáveis, controle básico do fluxo, CRUDs, poderíamos adicionar outras coisas também. Então, a ideia é que sempre a documentação seja mandatória. Se, por acaso, a documentação retornada não bate com a versão instalada, então você precisa colocar um aviso dessa discrepância antes de proceder.

**[12:22]** Isso aqui muda totalmente a dinâmica, porque ele não vai apenas pesquisar, ele vai sempre olhar pela versão, vai desconsiderar em outros momentos, então nós otimizamos esse uso e deixamos ainda mais assertivo. Então você pode controlar como ele vai, você pode ensinar para ele, como você quer que ele consulte esses dados. Para cada projeto nós podemos ter N situações. Mas o ponto é que agora, planejando e implementando, nós vamos ter essas informações atualizadas segundo o escopo do nosso projeto.

---

← [Workflow dos servidores MCP do projeto](../m07-projeto-pratico-workflow-base/fc08-m07-a18-workflow-dos-servidores-mcp-do-projeto.md) · [Configurando MCP do PostgreSQL](../m07-projeto-pratico-workflow-base/fc08-m07-a20-configurando-mcp-do-postgresql.md) →
