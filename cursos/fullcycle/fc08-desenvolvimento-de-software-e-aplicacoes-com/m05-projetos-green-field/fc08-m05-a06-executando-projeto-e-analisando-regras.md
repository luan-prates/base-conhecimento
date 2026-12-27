---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projetos green field"
aula: 6
titulo: "Executando projeto e analisando regras"
duracao: "06:30"
status: transcrita
conteudo_id: 17572
video_id: "db419c23-899b-4d14-b3a5-40290d3ebf48"
temas: []
---

# Executando projeto e analisando regras

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projetos green field](fc08-m05-projetos-green-field.md)

← [Fazendo o bootstrap de um projeto](../m05-projetos-green-field/fc08-m05-a05-fazendo-o-bootstrap-de-um-projeto.md) · [Navegando pela Skill](../m05-projetos-green-field/fc08-m05-a07-navegando-pela-skill.md) →

## Resumo da plataforma

### Link simbólico entre `CLAUDE.md` e `AGENT.md`
`CLAUDE.md` continua sendo o contrato operacional principal já estabelecido; o ponto novo aqui é evitar duplicação e divergência entre arquivos equivalentes. Como algumas ferramentas leem `CLAUDE.md` por padrão e outras podem usar `AGENT.md`, criar um link simbólico com `ln -s` faz um arquivo apontar para o outro e mantém uma única fonte de verdade. Isso reduz manutenção manual e impede que a IA opere com instruções diferentes dependendo do nome do arquivo encontrado.

### `init.sh` como redução de setup manual
Um projeto pronto para uso da IA não é apenas um repositório criado: ele precisa inicializar sem descoberta artesanal. O `init.sh` concentra setup de `.env`, instalação de dependências, `prisma generate`, atualização do banco, carga de seeds, subida do servidor e health check em uma rotina única. Esse encadeamento importa porque transforma várias pré-condições implícitas em uma operação verificável, diminuindo o custo operacional logo no primeiro comando.

### `down`, `down --force` e `down --clean`
Encerrar a aplicação não significa apenas parar o processo principal, porque agentes costumam deixar rastros como Playwright, Jest ou subprocessos órfãos. O `down` derruba o servidor; o `down --force` amplia a limpeza e mata processos derivados da inicialização; o `down --clean` vai além e remove artefatos de ambiente e build, como variáveis locais, `node_modules` e `.next`, para recolocar o projeto em estado zerado. Essa gradação é útil porque separa desligamento simples, recuperação agressiva e reset completo do ambiente.

### Ambiente zerado como premissa operacional
Retomando a ideia de segunda fundação, a IA precisa assumir que o projeto pode ser reiniciado do zero a qualquer momento. Isso muda o critério de qualidade do setup: não basta funcionar uma vez na máquina do desenvolvedor, ele precisa ser reproduzível após limpeza total. Quando a inicialização é tranquila mesmo depois de um `--clean`, o projeto deixa de depender de estado acumulado e passa a oferecer previsibilidade real para agentes.

### `check.sh --fix` como troubleshooting automatizado
`check.sh` valida se o servidor está rodando e saudável, mas o ganho operacional aparece quando o script também sabe reagir a falhas. A opção `--fix` mata processos órfãos, tenta reiniciar o serviço e sobe novamente o servidor, convertendo diagnóstico em ação corretiva. Em vez de a IA improvisar comandos de recuperação a cada erro, ela recebe um procedimento padrão de reparo com comportamento conhecido.

### `watch.sh` e `watch.sh --ps` para observabilidade
Logs e processos precisam ser acessíveis por comandos simples, porque a IA depende de evidência de execução para depurar. O `watch.sh` acompanha a saída do servidor como um tail operacional, enquanto `watch.sh --ps` expõe quais processos estão ativos naquele contexto. Essa separação melhora observabilidade porque distingue sintomas da aplicação em execução do estado do ambiente que a sustenta.

### Controle de range de portas em cenários com múltiplos agentes
Quando vários agentes ou processos sobem aplicações em paralelo, conflito de porta deixa de ser exceção e vira condição normal de operação. Definir no `.env.local` uma porta escolhida dentro de um range controlado permite verificar ocupação, selecionar uma porta livre e persistir essa decisão no arquivo de ambiente. O efeito prático é evitar que testes, navegação automatizada e servidores diferentes se misturem por apontarem para instâncias erradas.

### Regras de teste no dia zero
Testes já tinham sido apresentados como parte da base operacional; o avanço aqui é torná-los explícitos no contrato do projeto desde o início. Regras de qualidade, comandos de execução, localização dos arquivos e padrões de teste orientam a IA sobre como validar mudanças sem precisar inferir convenções a cada tarefa. Isso reduz atrito porque o agente não apenas sabe que deve testar, mas também sabe onde, como e com quais critérios.

### Projeto pronto para uso da IA
Um projeto pronto para uso da IA é aquele em que contrato, scripts, limpeza, recuperação, logs, portas e testes já estão organizados como componentes verificáveis. A diferença em relação a um scaffold comum não está só na existência dos arquivos, mas no fato de cada artefato responder a um problema operacional recorrente: iniciar, parar, reparar, observar, isolar e validar. Quando essas peças existem no dia zero, a IA deixa de gastar energia descobrindo o ambiente e passa a investir esforço em desenvolver o software.

## Transcrição

**[00:01]** Bom, pessoal, no vídeo anterior a gente basicamente subiu, utilizando uma skill, um novo projeto e ele foi criado e aqui ele está pronto para uso. E quando eu digo para uso é ponto, pronto para eu desenvolver qualquer coisa. E o porquê que eu estou dizendo isso aqui? Pelo fato do seguinte, primeira coisa, se você perceber, ele tem aqui um Cloud MD. Pode eu ter o meu Cloud MD aqui de cara, ou o meu Agent.MD? Eu recomendo, na realidade, quando você for fazer e gerar, você já gere um link simbólico para um apontar para o outro, porque basicamente a Antropic insiste em ter o cloud.md e não lê por padrão, não joga por padrão agent.md, pelo menos no momento da gravação desse vídeo, talvez em algum momento sim, mas o que normalmente é feito, você gera um agent.md baseado no cloud.md e vice-versa.

**[01:03]** Então, você dá um ln menos s e segue a vida. Mas o que é o grande ponto aqui? Se você olhar, você já deve ter visto até alguma similaridade com esse script. Se você perceber, ele trouxe um overview do projeto e aqui, de cara, ele trouxe os scripts que eu preciso para IA conseguir se guiar no dia a dia. Ou seja, eu tenho o meu init.sh, o que ele faz? Ele faz um setup do .env, pega as dependências, dá um prisma generate em relação ao banco de dados, dá um push no banco de dados, sobe as seeds, são aquelas fixtures, aqueles dados fakes, sobe o servidor e ainda mostra o health check para garantir que está tudo funcionando. Então, somente de eu dar esse init aqui pra mim, eu sei que eu já resolvi um monte desses problemas e eu vou mostrar ainda outros problemas que eu acabei resolvendo somente com alguns desses scripts. Outra coisa em relação a script, eu dou um down, ele mata o servidor. Se eu dou um down menos menos force, o que ele vai fazer? Ele vai derrubar o servidor, mas ainda assim ele vai matar todos os processos que vieram a partir dessa inicialização. E o porquê que eu estou dizendo isso? Às vezes você executa uma aplicação, de repente ele vai gerar um Playwright para fazer o teste, tem um Jest parado ali no meio, que ele estava testando no meio da história e tudo mais, e você fica com um monte de processo zumbi ali na sua aplicação. Então, quando eu dou um menos menos forte, eu garanto que eu mato tudo que está em volta ali.

**[02:39]** E se eu dou um "--clean", ele zera tudo, ou seja, ele mata minhas variáveis de ambiente, ele mata minha NodeModules, ele mata o meu .next e tudo mais para quê? Para deixar o meu projeto zerado. E o mais interessante é, toda vez que você for trabalhar com o seu projeto, parte do princípio sempre que a IA vai trabalhar com ele zerado, ou seja, a inicialização dele tem que ser tranquila. Eu tenho o meu check.sh, que eu verifico se o meu servidor está rodando, eu tenho o "--fix", que faz o quê? Se o meu servidor não está funcionando ou se ele não está saudável da forma como ele deveria, eu dou um "--fix", e o que ele faz no final das contas? Mata o processo orphan, tenta reiniciar o serviço e sobe o servidor. E eu tenho um watch.sh, que ele vai fazer o quê no final das contas?

**[03:29]** ele vai ficar vendo os logs que estão rodando ali no servidor. E eu tenho um watch.sh --ps que ele fica mostrando quais são os processos que estão rodando aqui nessa aplicação, nesse momento. E isso aqui, galera, é importante porque se a IA quiser ficar vendo e lendo um tail ali do que está vindo, ela pode chamar um watch.sh. Se ela quiser ver os processos, ela pode chamar o menos-menos.ps. Tudo isso ajuda para que ela não tenha que ficar digitando entre as suas, ela manualmente inferindo e tentando fazer esses tipos de coisa, tá? Uma outra coisa aqui, mas isso aqui, lembrando, tá, pessoal? Isso aqui que eu estou passando, São exemplos exatamente para esse tipo de situação, para esse tipo de aplicação, mas você deve fazer isso para o seu framework, para a sua aplicação, para a sua linguagem de programação e etc. O importante aqui é a ideia principal.

**[04:27]** Quando eu estou trabalhando, aqui no caso, com Next.js e etc., às vezes eu estou rodando múltiplos agentes e eles vão rodando diversos... aplicações, diversos processos. E daí eu começo a ter problemas, às vezes, de porta. Ou seja, eu estou usando uma porta, daí ela começa a fazer o quê? Ela vai subir outra, daí ela sobe em outra porta, mas daí eu tenho um outro script navegando e fazendo teste num pedaço, e daí ele mistura com o software do processo do outro, e aí a coisa começa a virar uma bagunça. Então, o que eu fiz no final das contas? No meu .env e .local, na hora da geração, eu escolho qual é a porta que ele vai subir baseado num range que ele pode escolher. Então, se eu subir um outro processo, ele vai verificar se está ocupado, se não está, ele vai subir, mas ele já vai configurar o meu arquivo baseado na porta que ele vai ser usado exatamente para evitar confusão. Mas isso aqui não interessa muito em relação ao nosso foco, isso é uma questão muito mais técnica do Next.js e etc. aqui pra mim.

**[05:33]** lista de comandos básicos, a minha tech stack, basicamente a minha estrutura do projeto, a forma de como que a gente testa, inclusive, e depois a gente vai parar uma parte só para falar de teste. A gente precisa de um capítulo só de teste, porque teste também é algo que tem que estar organizado no dia zero, tá? Então, você vai perceber que eu tenho regras de qualidade de teste, os comandos de teste, localizações dos arquivos de testes, os padrões de testes, as regras e etc. Por quê? Porque tudo isso vai me ajudar eu sair, a partir de agora, já programando, sem fazer com que a minha aplicação IA fique sofrendo para desenvolver. Porque ela já tem agora, aqui com ela, as regras do jogo que ela tem que seguir, porque eu não parti mais do zero. Mas, No próximo vídeo, vamos dar uma olhada na skill que gerou isso aí e como que você pode fazer isso no seu dia a dia.

---

← [Fazendo o bootstrap de um projeto](../m05-projetos-green-field/fc08-m05-a05-fazendo-o-bootstrap-de-um-projeto.md) · [Navegando pela Skill](../m05-projetos-green-field/fc08-m05-a07-navegando-pela-skill.md) →
