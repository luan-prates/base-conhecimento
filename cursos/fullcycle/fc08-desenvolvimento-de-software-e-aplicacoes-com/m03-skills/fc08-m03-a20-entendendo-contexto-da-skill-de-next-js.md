---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Skills"
aula: 20
titulo: "Entendendo contexto da Skill de Next.js"
duracao: "06:53"
status: transcrita
conteudo_id: 17548
video_id: "4ff50645-9d5a-4f6d-985d-d3a56a0618e8"
temas: []
---

# Entendendo contexto da Skill de Next.js

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Skills](fc08-m03-skills.md)

← [Skill como comando e formatos de invocação](../m03-skills/fc08-m03-a19-skill-como-comando-e-formatos-de-invocacao.md) · [Colocando Skill em Pratica usando tmux](../m03-skills/fc08-m03-a21-colocando-skill-em-pratica-usando-tmux.md) →

## Resumo da plataforma

### O problema de contexto em projetos Next.js com IA
Uma aplicação Next.js deixa de ser apenas um projeto front-end quando passa a ser usada por múltiplos agentes executando tarefas em paralelo. Nesse cenário, o ambiente local vira parte da arquitetura operacional: portas, variáveis de ambiente, banco de dados, processos de teste e scripts de inicialização precisam ser previsíveis. Se essa previsibilidade não existe, os agentes passam a interferir uns nos outros e o resultado deixa de ser determinístico. A skill surge como encapsulamento desse contexto operacional, não apenas como conveniência de setup.

### `.env.example` como ponto de partida insuficiente
O `.env.example` funciona como base para inicialização, porque concentra porta, chaves e parâmetros necessários para subir a aplicação. O problema aparece quando vários ambientes derivados reutilizam a mesma configuração sem isolamento real, como ao copiar para `.env.local` em múltiplos Worktrees. O Next.js pode até contornar colisão de porta subindo em `3001`, mas isso não resolve dependências externas que continuam apontando para os mesmos recursos. O efeito colateral é um ambiente aparentemente funcional, porém semanticamente incorreto.

### Scripts de ciclo de vida do ambiente
Retomando a ideia já vista de documentar e operacionalizar o ambiente, scripts como `init`, `check` e `down` deixam de ser auxiliares e passam a ser infraestrutura mínima de execução. `init` prepara variáveis, banco e dados iniciais; `check` valida se migrations e servidor estão de pé; `down` encerra o ambiente. Variantes mais agressivas, como limpeza completa de arquivos, dependências e processos órfãos, são necessárias quando agentes e ferramentas de teste deixam resíduos entre execuções. Sem esse ciclo de vida explícito, a automação degrada rapidamente.

### Conflitos causados por execução paralela com Git Worktree
Git Worktree permite abrir múltiplas cópias de trabalho do mesmo repositório para desenvolver features em paralelo, o que combina bem com fluxos multiagentes. O problema não está no repositório, mas no compartilhamento implícito do ambiente entre essas cópias: duas instâncias podem disputar a mesma porta, o mesmo banco ou o mesmo processo de teste. Quando um agente derruba um ambiente e outro sobe logo em seguida, o estado observado por cada um deixa de corresponder ao que está descrito no seu `.env`. Esse descompasso gera erros difíceis de rastrear porque o código pode estar correto e o ambiente, não.

### Portas dinâmicas não resolvem isolamento completo
Retomando o cenário em que uma instância tenta subir em `3000` e cai para `3001`, a aplicação continua vulnerável se banco, testes e automações ainda estiverem acoplados à configuração original. O Playwright, por exemplo, pode continuar mirando uma instância diferente daquela que o agente acabou de subir. Isso cria uma classe de falhas em que o teste conversa com um processo válido, mas do ambiente errado. O sintoma parece intermitência; a causa real é ausência de isolamento entre sessões paralelas.

### Processos fantasmas e degradação do ambiente local
Ferramentas de automação podem deixar processos órfãos quando a finalização não ocorre corretamente, especialmente em execuções frequentes e concorrentes. Esses processos consomem recursos, mantêm portas ocupadas e distorcem a percepção do estado real da máquina. Um `down --force` ou rotina equivalente passa a ser mecanismo de saneamento do ambiente, não apenas de encerramento. Em fluxos com IA, esse detalhe importa porque o agente pode esquecer de fechar recursos que um desenvolvedor humano encerraria manualmente.

### Documentação operacional em `cloud.md` e `agents.md`
Os arquivos de contexto já apresentados anteriormente continuam centrais, mas aqui o foco muda: eles precisam registrar como preparar, validar, testar e limpar o ambiente Next.js. Isso inclui dependências de teste, como Jest, além dos comandos e pré-condições para execução segura. Sem essa documentação operacional, cada agente reconstrói o setup por inferência e aumenta a chance de divergência entre sessões. A skill reduz esse custo ao transformar conhecimento disperso em um fluxo reutilizável.

### Skill como padronização do setup mínimo
A skill proposta organiza a criação e configuração inicial de um projeto Next.js com o menor atrito possível, especialmente em cenários com paralelismo. Em vez de depender de memória tácita sobre cópia de `.env`, migrations, seed, testes e limpeza de processos, esse conhecimento fica empacotado em uma rotina acionável. O ganho principal não é só produtividade, mas consistência entre execuções de agentes diferentes. Em ambientes com múltiplas sessões, consistência operacional vale tanto quanto qualidade de código.

## Transcrição

**[00:01]** Bom, pessoal, a gente vai pra nossa última skill aqui, tá? E a nossa skill é baseada no setup de uma aplicação com o Next.js. E pra isso, eu tenho que te contextualizar, tá, galera? Seguinte, eu tenho criado um monte de programa usando o Next.js pra eu fazer um monte de teste com o IA e eu tô trabalhando muito com front-end pra tentar deixar as coisas extremamente consistentes com a parte de IA e com agentes de longa duração, pixel perfect, etc. E o que começou a acontecer comigo é o seguinte... Lembra que eu falei para vocês uma das coisas mais importantes que você pode ter no seu sistema é o seu agent.md, o seu cloud.md, mas também formas fáceis de iniciar um ambiente, de baixar um ambiente, verificar se o seu ambiente está ok e uma pancada de coisas desse tipo. E o que acontece? Quando eu estava executando o meu projeto assim, estava tudo muito perfeito. Mas o que acontece?

**[00:55]** Quando eu estou trabalhando aqui, estou dando um exemplo, tá, galera? Por favor, se você é o cara de Next.js, não me crucifique aqui, tá? Eu sou simplesmente um programador Go que estou tentando ganhar meu pão ao sol, tá bom? Mas, basicamente, o Next.js tem uma variável chamada .env.example, tá? E aqui dentro dessa variável, a gente tem qual é a porta que ele vai rolar, que é de, sei lá, tipo, porta 3000. Ele tem diversos outros parâmetros, às vezes tem algumas API keys, ele tem uma pancada de outros parâmetros aqui que a gente vai utilizar. Inclusive portas e algumas outras portas que para mim são importantes. Portas do Wesley, que são importantes. Tem aqui também conexões com bancos de dados do Wesley, que também são importantes.

**[01:49]** Mas, o que acontece? Enquanto estou desenvolvendo o meu projeto assim, eu não tenho nenhum problema com isso. Por quê? Porque quando eu subo o meu projeto, o que eu faço? Basicamente, eu duplico a minha .env... Oh, meu Deus! Está difícil! .env.example para a minha .env.local. Aí, o que eu faço? Eu rodo as migrações, faço as migrations, Eu faço seed, eu faço uma pancada de coisa, para quê? Para a minha aplicação estar no ar, funcionando. Aí, eu tenho um check.sh, que ele faz o quê? Ele verifica se a minha migration passou, se o meu servidor está rodando, etc, etc, que é super útil ali para o servidor. Para olhar como é que está o estado do ambiente para ela trabalhar. Uma outra coisa importante é o down, onde ele desliga o servidor. Mas e se eu dou um down menos clean?

**[02:50]** Ele não só dá um down, mas ele mata o banco de dados, mata o meu .env e .local, ele mata o meu NodeModules, ele zera a minha aplicação, entendeu? Se eu dar um down menos force, ele vai e mata todo o processo que tem em volta daquilo, inclusive o processo fantasma que o Playwright às vezes começa a gerar na nossa máquina. e a nossa máquina começa a ficar lenta e você não sabe que tem fantasmas realmente na nossa máquina, que são os playwrights que ficaram abertos aí, que a IA acabou esquecendo de dar um close, tá? Mas, até então, tudo isso aqui estava lindo. Mas o que aconteceu? Eu estou trabalhando de uma forma multi-agentes o tempo todo. Então, eu crio a fundação de um projeto e eu tenho diversas features que eu rodo simultaneamente. Então, eu tenho um monte de sessões abertas da IA programando para mim.

**[03:41]** sem parar, basicamente. E, para que essas sessões acontecessem, eu uso o Git WorkTree. O WorkTree é, basicamente, como se você pudesse clonar vários repositórios, vários clones do seu próprio repositório, para você trabalhar dentro deles, para não gerar nenhum problema. Então, você consegue trabalhar com o Git Worktree. Agora, olha só que problema bobo. Eu estou aqui nesse meu branch 1 e eu rodo o meu comando, olha, run. Vamos imaginar que chamar run o meu comando. Quando eu dou um run, o que ele vai fazer? Esse cara vai lá, vai chamar o init, o init tem o env.example, ele vai pegar a porta 3000, porta do Wesley, etc, e vai subir a aplicação.

**[04:27]** Quando esse agente subir, o que ele vai fazer? Vai pegar o meu env.xml e vai subir na porta 3.000. Ele não vai achar a porta 3.000, ele vai subir na porta 3.001, que o Next faz isso. Mas o banco de dados está chamando o banco de dados do Wesley. Às vezes, o Playwright sobe rodando na instância 3.000 e esse aqui era 3.001. Aí, quando eu subir essa aplicação 3, ele está pegando o dado... Cara, esse negócio virou uma loucura, tá? virou uma loucura, principalmente porque são agentes que não é que ele sobe uma vez só a aplicação, ele sobe a aplicação o tempo todo, entende? Então, uma hora que ele dá um down, esse processo caiu, mas no ponto env dele, está a porta 3000, por exemplo.

**[05:17]** Mas na hora que esse cara caiu, esse agente aqui subiu o processo e a porta 3000 estava lisa, estava funcionando. Então ele subiu na porta 3000. E aí, o que acontece? Ele vai começar a acessar o banco de dados do outro. Simplesmente começou a gerar conflito de portas, conflitos de processo de teste, conflitos de banco de dados e etc. E daí, eu queria dar um jeito de simplificar todo esse processo. Então, eu organizei aqui os meus scripts de uma forma que eu consiga trabalhar de uma forma paralela e tudo mais. Provavelmente, você que é especialista em Next.js, talvez você tenha uma opção muito melhor do que a minha. Mas, basicamente, trabalhar com WorkTrees, compartilhando o mesmo ambiente ali e não usando o Docker, ela muda ainda mais, porque eu não estava usando o Docker ainda no meio da história, tá?

**[06:07]** Então, o que acontece? A gente fica subindo e descendo e etc. Uma outra coisa é que eu tenho que documentar tudo isso aqui no meu cloud.md ou no meu agents.md. Se eu estiver usando o test, eu preciso documentar o test, eu preciso instalar o Jest, eu preciso fazer um pancado de coisa. Então, eu pensei, já que eu estou passando por esse problema, vamos dizer assim, e eu precisava dar um exemplo aqui para vocês, eu falei, cara, eu vou criar uma skill que me ajuda a começar um projeto Next.js, do mínimo possível, ou até mesmo fazendo com que eu possa ir criando e configurando esse ambiente de uma forma mais simples ali pra mim, tá? Então, esse é o contexto da parada. No próximo vídeo eu vou mostrar pra você como é que ficou, somente pra você ter uma ideia.

---

← [Skill como comando e formatos de invocação](../m03-skills/fc08-m03-a19-skill-como-comando-e-formatos-de-invocacao.md) · [Colocando Skill em Pratica usando tmux](../m03-skills/fc08-m03-a21-colocando-skill-em-pratica-usando-tmux.md) →
