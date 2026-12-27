---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projetos green field"
aula: 3
titulo: "O problema do Hello World"
duracao: "07:50"
status: transcrita
conteudo_id: 17569
video_id: "3e708e67-737a-4f5f-bf08-12e708749fee"
temas: []
---

# O problema do Hello World

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projetos green field](fc08-m05-projetos-green-field.md)

← [Abordagem padrão dos nossos frameworks](../m05-projetos-green-field/fc08-m05-a02-abordagem-padrao-dos-nossos-frameworks.md) · [Skill personalizada](../m05-projetos-green-field/fc08-m05-a04-skill-personalizada.md) →

## Resumo da plataforma

### Hello World não é mais só o início da aplicação
O bootstrap nativo do framework continua útil para criar a fundação da aplicação, como já foi estabelecido na abordagem vanilla. O problema é que esse Hello World entrega apenas a estrutura que faz o software existir e rodar, não a estrutura que permite à IA colaborar com eficiência. Em projetos reais, a base gerada pelo comando oficial quase sempre sofre adaptações de arquitetura, testes e organização. Com IA, essa limitação fica mais visível porque a produtividade do agente depende menos do “projeto criado” e mais do “projeto operável”.

### A segunda fundação para IA
Projetos com IA exigem uma segunda fundação em paralelo à fundação tradicional do framework. A primeira organiza arquivos, dependências e convenções da aplicação; a segunda organiza as condições mínimas para um agente entender, executar, validar e depurar o sistema sem operar no escuro. Essa camada existe porque gerar código sem contexto operacional produz uma colaboração lenta, cara e instável. O Hello World útil para IA, portanto, não é apenas o que compila: é o que já nasce com contrato, execução e feedback observável.

### Mínimo viável para a IA colaborar
O mínimo viável para a IA colaborar não é um conjunto arbitrário de arquivos, mas um bloco operacional que reduz ambiguidade. Esse bloco inclui instruções claras sobre como agir, como subir a aplicação, como testar, como inspecionar falhas e como navegar pela interface quando necessário. Sem isso, o agente até consegue começar, mas passa a depender de tentativa e erro para descobrir o ambiente. O resultado é aumento de tempo, consumo de tokens e uma curva maior até a colaboração se tornar realmente produtiva.

### CLAUDE.md como contrato operacional
`CLAUDE.md` funciona como contrato operacional do agente. Ele explicita regras, expectativas, limites e formas de trabalho que não deveriam ficar implícitos em prompts soltos ou na memória do operador. Esse arquivo existe para transformar contexto recorrente em instrução persistente, reduzindo reexplicações e decisões inconsistentes. Quando o agente sabe onde está, como deve agir e quais critérios seguir, a execução deixa de depender de improviso.

### Scripts operacionais e inicialização
Scripts operacionais são parte da fundação porque a IA precisa iniciar e controlar o ambiente com previsibilidade. Subir e derrubar a aplicação, descobrir a porta em uso e verificar rapidamente se o sistema está respondendo são ações básicas para qualquer ciclo de implementação e validação. Se essas rotinas não estiverem padronizadas, cada tarefa começa com fricção operacional antes mesmo de chegar ao código. O ganho do script não é só automação; é tornar o ambiente legível e executável por agentes.

### Testes como mecanismo de validação da colaboração
Testes deixam de ser apenas uma prática de qualidade e passam a ser também um mecanismo de comunicação com a IA. Eles informam se a mudança funcionou, onde quebrou e qual comportamento esperado foi violado, o que encurta o ciclo entre geração e correção. Retomando a ideia de bootstrap já conhecida, a aplicação não deve nascer apenas com estrutura de código, mas com estrutura de validação. Sem testes e regras de teste, o agente produz alterações com feedback fraco e revisão mais cara.

### Navegação e testes de UI na preparação operacional
Quando a colaboração envolve interface, a preparação operacional precisa incluir meios de navegação no browser e execução de testes de UI. Isso permite que o agente observe comportamento visível, reproduza fluxos e valide interações além do nível de código-fonte. A UI deixa de ser uma área dependente exclusivamente de inspeção manual e passa a integrar o ambiente operável pela IA. Sem essa capacidade, parte importante do sistema continua invisível para o processo automatizado.

### Logs e observabilidade para evitar operação no escuro
Logs e sinais de observabilidade são a forma mais direta de dar percepção ao agente durante a execução. Eles mostram o que a aplicação fez, onde falhou e em que estado está, permitindo depuração orientada por evidência em vez de suposição. Uma IA sem acesso claro a logs trabalha como alguém tentando corrigir um sistema vendado. Por isso, observabilidade não é detalhe posterior: ela compõe a base mínima para colaboração confiável.

### Skills entram depois da base operacional
Skills continuam importantes, mas entram depois que a base operacional já existe. Sem contrato, scripts, testes e observabilidade, a skill apenas acelera um ambiente mal preparado e herda sua desorganização. A customização faz sentido quando existe uma fundação sobre a qual padrões específicos podem ser aplicados de forma repetível. Primeiro o projeto precisa nascer operável para agentes; depois ele pode nascer otimizado para convenções próprias.

### Implicação para o bootstrap em projetos greenfield
O bootstrap de um projeto com IA passa a combinar dois mundos: a estrutura oficial gerada pelo framework e a estrutura adicional que permite colaboração produtiva desde o primeiro momento. Se essa segunda camada for adiada, a equipe entra em um processo progressivo de ajustes manuais, prompts corretivos e desperdício de tokens até alcançar um nível aceitável de operação. O verdadeiro Hello World com IA é aquele em que o sistema já nasce pronto para ser desenvolvido, testado, observado e conduzido por agentes. Isso redefine o que significa “começar do zero” em projetos greenfield.

## Transcrição

**[00:01]** Bom, pessoal, eu acredito que tudo que eu falei foi bem óbvio, mas por que eu quis trazer novamente esse nosso nível de consciência? Porque o que acontece é que a gente sabe que, apesar de, quando eu estou criando uma estrutura básica, ali de uma aplicação. Então, vamos imaginar que eu tenho a minha aplicação, e aí eu rodeio um comando, sei lá, para ele criar um Next App, uma aplicação ali com Next.js, e aí, de repente, eu vou ter ali um monte de arquivo. Ele vai começar a criar um monte de arquivo lá, sei lá, app.js, .ts, x.ts, ele vai sair criando um monte de arquivo aqui para mim. Mas eu sei que, na prática, existem duas situações aqui, tá?

**[00:49]** Uma situação é que, se você trabalha em qualquer empresa, provavelmente você deve saber que, raramente, essa estrutura aqui vai ser seguida para o restante do projeto. A gente sabe que a estrutura base que esses comandos trazem ali para a gente vai ajudar inicialmente, mas isso aqui tem uma tendência muito grande de mudar, certo? Ou seja, a gente tem uma chance, não, isso aqui vai ter uma mudança muito forte e acabou e não tem nada de errado com isso tá obviamente nós temos alguns frameworks que eles são mais opinativos que existem regras claras você tem que ter os arquivos na pasta app você tem que ter os arquivos dessa forma ou seja existem frameworks que Mesmo sendo opinativos dessa forma, você vai ainda fazer customização nas estruturas, porque você precisa trabalhar com teste de um jeito, você precisa trabalhar com outro tipo de arquitetura, você vai trabalhar com clean architecture, você vai trabalhar de uma forma completamente diferente. Então, essas mudanças são naturais, ou seja, Não é porque eu gerei um comando e ele gerou uma estrutura base ali pra mim, que significa que essa estrutura vai resolver a minha vida, porque eu sei que ao longo do tempo ela vai mudar, e vai mudar muito, e muitas vezes a gente já sabe o que ela vai mudar, e muitas vezes a gente já tem até um template pronto, sei lá, no GitHub, onde você dá um clone pra você não começar do zero, tá?

**[02:27]** Agora, a gente tem um outro ponto quando nós estamos trabalhando com IA para começar o nosso projeto, que é o seguinte, rodeia esse meu script, vamos dizer, Agora, a gente entra naquele aspecto. Comecei meu projeto. O que eu vou precisar? Eu vou precisar de um agent, ok? Já falou disso. Eu vou precisar de skills? Vou. O que mais eu preciso na hora de eu trabalhar com qualquer tipo de projeto? Eu preciso trabalhar com teste? Eu preciso fazer inicialização? para inicializar, para que o meu agente consiga subir e descer rapidamente a minha aplicação. Ou seja, tem diversas etapas para que daí eu faça, entre aspas, o meu Hello World. O que eu estou querendo dizer, galera? Eu lembro que quando...

**[03:23]** Eu trabalhava muito tempo atrás e a gente fazia um hello world, a gente gerava um arquivo e gerava o hello world. E depois de um tempo, você começava ali com um framework, você digitava um comando, ele gerava 100 arquivos e daí saía o mesmo hello world. Mas o que acontecia? Qual era a grande diferença ali? Uma coisa era ter um hello world aqui em cima, como uma ponta do iceberg, porque eu sei que aqui no meio é onde tem todo um preparo e uma complexidade que esse Hello World, ele apenas é uma saída, porque eu sei que todo o meio aqui da minha aplicação é o que está valendo. E quando a gente está trabalhando com IA, as coisas voltaram a acontecer dessa forma.

**[04:18]** Quando eu gero agora o meu hello world com esses scripts, o hello desse cara simplesmente traz essa fundação antiga, mas agora a gente tem uma outra fundação em paralelo que nós precisamos ter. E essa fundação é a fundação onde a IA veio. Ou seja, eu não consigo trabalhar decentemente com IA se eu não tenho a infraestrutura base onde o meu software vai ser desenvolvido, ou seja, os meus scripts, o meu NodeModules, os... os arquivos e tudo mais do meu projeto para fazer o meu Hello World, mas pensando em desenvolvimento, eu tenho que ter, por exemplo, as regras claras de um agent de um CloudMD, eu preciso ter claramente os skills que eu vou utilizar, eu tenho que saber como eu vou realizar os testes e as regras para fazer os testes, eu tenho que ter aqueles scripts de inicialização para subir, descer a minha aplicação, ver se a aplicação está funcionando, ver qual port ela está utilizando, eu conseguir ficar vendo os logs da aplicação ou de uma forma para que ela fique vendo os seus próprios logs para ela conseguir fazer a depuração. Eu preciso ter formas para fazer com que ela navegue, por exemplo, no meu browser e consiga fazer alguns testes de UI. Então, se você perceber, tem tanta preparação de infraestrutura para que esse Hellos gerado com o IA também funcione.

**[05:50]** Ok? Então, esse que é o nosso ponto principal. E eu acho que a maior parte, a maior dificuldade de todo mundo hoje em dia é... Ok. Qual é o meu Hello World com IA? A partir de onde eu posso começar o meu projeto para eu saber que tudo que eu fizer a partir de agora, a IA realmente vai poder me ajudar para eu não ficar batendo a cabeça? A gente já falou muito sobre esses aspectos, desde Skills, a gente falou sobre os arquivos de inicialização, Cloud MD e tudo mais, mas o que é o mínimo necessário? Porque uma coisa eu tenho certeza aqui para você, se você criar o seu projeto com aquele comando maroto que vai funcionar, e daí você começar a usar Near e etc, sem esse bloco aqui inicial, você simplesmente vai demorar, vai ter uma curva enorme, até ela começar a ser produtiva para você, porque você não está trazendo a fundação base ali para ela. Então, o nosso objetivo aqui é como eu trago essa fundação base e, ao mesmo tempo, trago essa estrutura. Então, a nossa ideia é juntar esses dois mundos agora, para que o meu Hello World saia utilizando todos aqueles milhares de arquivos que o meu framework gere, mas que esse meu Hello World também saia com todos os arquivos que eu também preciso para que a IA consiga trabalhar a partir daquele momento. E é isso que eu vejo a galera mais perdendo tempo.

**[07:27]** porque ela vai por aqui e aqui a gente vai de forma progressiva. E vai de forma progressiva, ou seja, a gente começa a gastar um baita tempo e token porque a gente não gerou essa estrutura agora, vamos dizer assim, mais personalizada. Beleza? No próximo vídeo, a gente vai falar um pouco mais sobre isso e entender como que a gente pode resolver essa pegada aí.

---

← [Abordagem padrão dos nossos frameworks](../m05-projetos-green-field/fc08-m05-a02-abordagem-padrao-dos-nossos-frameworks.md) · [Skill personalizada](../m05-projetos-green-field/fc08-m05-a04-skill-personalizada.md) →
