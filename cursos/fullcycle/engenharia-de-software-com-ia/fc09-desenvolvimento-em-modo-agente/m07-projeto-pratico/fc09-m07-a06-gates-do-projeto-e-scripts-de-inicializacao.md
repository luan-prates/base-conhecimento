---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Projeto prático"
aula: 6
titulo: "Gates do projeto e scripts de inicialização"
duracao: "07:03"
status: transcrita
conteudo_id: 17971
video_id: "fe6c3d05-d0c3-4a6b-bbfa-e3315de84721"
temas: []
---

# Gates do projeto e scripts de inicialização

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Projeto prático](fc09-m07-projeto-pratico.md)

← [Gates do Projeto](../m07-projeto-pratico/fc09-m07-a05-gates-do-projeto.md) · [Guidelines de UI](../m07-projeto-pratico/fc09-m07-a07-guidelines-de-ui.md) →

## Resumo da plataforma

### Gates como automação operacional do projeto
Gates de projeto não servem apenas para lint, testes e validação arquitetural já definidos anteriormente. Aqui eles também assumem um papel operacional: preparar o ambiente, impedir estados inválidos e reduzir atritos de execução em cenários paralelos. Quando o back-end concentra Prisma, scripts, Dependency Cruiser, ESLint e outros validadores, o objetivo é transformar regras do projeto em verificações executáveis. Isso reduz dependência de memória individual e torna o harness mais previsível.

### Geração assistida de scripts e configurações
Criar gates e scripts de controle não exige domínio completo de cada biblioteca ou ferramenta envolvida. O ponto central é saber qual comportamento o projeto precisa e usar a IA para produzir a implementação inicial, revisando e iterando até que ela fique aceitável. Esse fluxo vale para `init`, `stop`, limpeza de banco, prevenção de conflito de porta e validações auxiliares. A qualidade vem menos de escrever tudo manualmente e mais de especificar bem a intenção e revisar o resultado.

### Boilerplate como fonte das regras
Retomando o scaffolding e o `hello world` já estabelecidos, a estrutura inicial do projeto funciona como referência concreta para os gates. Você fornece imports, organização de pastas e convenções desejadas, e as ferramentas passam a barrar desvios em relação a esse padrão. O Dependency Cruiser, por exemplo, não inventa a arquitetura: ele formaliza a arquitetura que já foi materializada no boilerplate. Por isso, a regra nasce da estrutura real do projeto e é refinada por iteração.

### Script de inicialização adaptativo
Um script de `init` robusto não apenas sobe dependências; ele detecta o ambiente e escolhe a estratégia compatível. Se houver Postgres disponível na máquina ou no ambiente remoto, o script pode reutilizá-lo; se não houver, ele tenta usar Docker Compose, conforme a infraestrutura disponível. Essa adaptação importa porque o mesmo projeto pode rodar localmente com containers e, em outro contexto, executar em cloud sem Docker. O valor do script está em encapsular essas decisões operacionais para que a inicialização continue consistente.

### Isolamento de banco por WorkTree ou branch
Quando múltiplos branches ou WorkTrees executam o mesmo projeto em paralelo, compartilhar o mesmo banco de dados cria interferência entre execuções. A solução ensinada aqui é derivar um banco distinto para cada WorkTree, isolando estado e evitando que uma execução contamine outra. Isso é especialmente útil em fluxos com agentes rodando tarefas simultâneas, porque cada contexto passa a ter seu próprio espaço de persistência. O resultado é menos concorrência acidental e menos depuração de efeitos colaterais.

### Alocação dinâmica de portas
Conflito de porta é um problema recorrente quando várias instâncias do projeto sobem ao mesmo tempo. Em vez de falhar imediatamente, o script pode verificar qual porta já está em uso e selecionar a próxima disponível para aquela execução. Esse comportamento transforma um erro operacional comum em uma decisão automática do ambiente. Em fluxos paralelos, essa automação reduz intervenção manual e evita bloqueios desnecessários.

### Scripts como parte do harness
Lembra dos quality gates e do papel operacional da skill já definidos anteriormente: aqui os scripts de inicialização entram como extensão desse mecanismo. Um `init` simples pode funcionar como gate preventivo ao validar branch, dependências disponíveis, portas e isolamento de banco antes de liberar a execução. Isso amplia a noção de gate: ele deixa de ser apenas verificação estática e passa a coordenar condições seguras de execução. Em harness engineering, esse tipo de automação é uma das peças que mais aumentam reuso e confiabilidade.

### Linguagem de implementação é detalhe
Esses scripts podem ser escritos em shell script, TypeScript ou outra linguagem adequada ao contexto do time. A escolha da linguagem importa menos do que a existência de automações confiáveis para inicialização e controle de ambiente. Se a equipe consegue manter, revisar e evoluir melhor em TypeScript, não há obrigação de usar shell. O critério correto é capacidade de manutenção e integração com o fluxo do projeto.

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior eu dei uma visão geral dos gates que a gente vai utilizar, e novamente, eu estou focando muito, mas muito mais mesmo no quê? Na parte do back-end do que na parte do front-end aqui nesse projeto, principalmente por conta da skill que eu criei. E grande parte desses gates você vai ver aqui no lado do back-end, senão a gente iria deixar esse projeto gigante de todos os aspectos. Mas se você olhar aqui, tá? Você vai perceber que eu tenho o Prisma, onde tem ali a pasta do Prisma, tem a pasta ali de scripts, e depois a gente entra ali com a parte do DepCruise, né? O Dependency Cruiser, você vai ver que a gente tem o S-Link configurado, você vai ver que a gente tem o NIP, você vai ter...

**[00:50]** uma pancada de script no final das contas que vão ajudar a gente a conseguir executar um determinado script pra sair fazendo a verificação da nossa arquitetura, tá? Então, como que eu criei todas essas coisas? E novamente, pessoal, eu não sou o mago do TypeScript, eu não sou o mago que entende de todos os detalhes de todas essas bibliotecas, tá? Mas o que eu tenho? Eu tenho a IA do meu lado, eu tenho um modo de planejamento, eu tenho o Grilled Me, e obviamente eu tenho o conhecimento, obviamente, de TypeScript também. Mas o que eu estou querendo dizer é que, a partir de hoje, você não precisa também ficar somente preso ao que você sabe.

**[01:38]** Você vai pedir para a IA criar os seus gates, fazer essas configurações para você. Você vai revisar, mas aos poucos você vai começar a perceber que essa criação dos gates, essas gerações desses scripts de init, de stop, de limpar banco de dados, de evitar conflito de porta, todos esses tipos de detalhes, não vai você que vai desenvolver. Vai ser o seu próprio agente. E é por isso que... Eu super recomendo que você trabalhe com scaffolding e coisas desse tipo, porque nos próximos projetos que você vai tendo, você já vai reutilizando e sempre melhorando essa sua skill, que ela vai te ajudar. Com determinados tipos de projeto, tá? Então, essa que é a, como que eu posso dizer, a ideia principal, né, que eu levo principalmente na hora que eu estou desenvolvendo, tá? Então, você vai ver que ele já inicia ali com env.example, mas eu tenho um slint configurado, eu tenho um NIP configurado, perceba que ele já está olhando as pastas, né, que eu preciso ter, né? Então, a gente começa a olhar aqui...

**[02:45]** diversos padrões que ele começa a buscar, olha só o Dependency Cruiser, com vários padrões, simplesmente por quê? Porque eu quero que ele siga esse cara. E como que eu fiz para ele seguir? Eu coloquei o meu boilerplate, a estrutura, o meu hello world que eu queria, e pedi para ele criar essas configurações baseado naqueles imports, naquela estrutura que eu acabei trabalhando. Se ele fizer algo diferente, ele vai barrando. Então, isso é um trabalho entre astros e formiguinha. Depois, um dia, se você quiser seguir esse padrão que eu estou utilizando aqui, Você vai fazer o download lá no GitHub e você vai poder utilizar e ver como é que foi feito, tá? Mas se você perceber, basicamente, ele vai criando várias regras e eu fui iterando até facilitar a minha vida, até eu ver que isso está aceitável, tá? Então, um ponto importante que eu quero que você esteja muito claro é Wesley, de onde você tirou esses scripts? Por que estão assim?

**[03:45]** De onde veio? Você está cuspindo código? Não. Cada projeto, cada desenvolvedor tem uma necessidade, tem uma estrutura diferente. O importante é você conseguir ter clareza do que você quer, porque o restante, principalmente nesses scripts de controle, a IA vai te ajudar. Por exemplo, o script de inicialização. Basicamente, esse cara vai iniciar meu banco de dados, ele vai verificar se o Docker Compose existe. Tem diversas manhas aqui que eu acabei colocando e melhorando ao longo do tempo para facilitar um pouco a minha vida. Vou dar um exemplo aqui para você. Quando eu dou um init, ele busca se eu tenho um Postgres instalado na minha máquina. Se eu não tiver, ele vai e busca o Docker Compose.

**[04:31]** Se ele não tiver, ele vai fazendo isso. Por quê? Porque às vezes eu quero testar esse script na web, usando dentro da plataforma da cloud, e eles não têm Docker lá dentro. Mas eles já têm um Postgres instalado. Então, nesse caso, o que eu acabo fazendo? Eu utilizo um Postgres local lá. Mas na minha máquina, eu utilizo o Docker Compose com o Postgres ali. Por exemplo, se eu vou trabalhar em diversos branches, eu não quero que um banco de dados atrapalhe, quer dizer... Uma execução atrapalha outra, então eu quero que eles trabalhem em bancos de dados separados. Então, a regra que eu crio é, toda vez que eu tiver uma WorkTree diferente, ele vai criar um banco de dados diferente. Mesma coisa com portas. Ele vai verificar qual porta está rodando aquele projeto.

**[05:19]** Se aquele projeto estiver rodando uma porta que já está criada, o que ele vai fazer? Vai pegar uma próxima porta. Então, esses detalhes vão fazer muita diferença para você. Quando você estiver trabalhando em forma paralela, principalmente porque você vai começar a ter problema de porta, você vai começar a ter problema de concorrência com banco de dados, esses tipos de coisa, tá? Então, depois você analisa com calma, perceba aqui que eu resolvo, verifico se está no branch main, como é que vai funcionar e etc, um monte de rejeições, quem fez isso foi a IA, basicamente foi isso, tá? Então... A gente tem que ficar sempre muito ligado nesses tipos de scripts, nessas coisas, porque isso aí vai facilitar o desenvolvimento, mas você não precisa ficar, ó, eu não sei fazer alguma coisa. Cara, pega a IA, pede pra ela fazer code review, pega o seu par, dá uma olhada, sempre tem um cara muito bom na sua empresa que manja de shell script, ou você não precisa fazer isso em shell script, você pode fazer na linguagem que você quiser.

**[06:20]** Você pode fazer utilizando o TypeScript, não interessa. O grande ponto é que você tenha esses scripts que vão ajudar você a fazer a inicialização, que vão ajudar a você a ter esses gates de controle, porque... Um script simples de inicialização, ele tem que conseguir fazer parte de uma espécie de um gate para evitar concorrências com outras execuções de agentes que vão rodar em paralelo. Beleza? Então, fiquem ligados, vocês vão poder baixar esse repositório e tudo mais, mas é importante você ter essa clareza sobre esses gates, porque fazem muita diferença e é uma das coisas principais que você tem ali na hora que você está customizando o seu harness.

---

← [Gates do Projeto](../m07-projeto-pratico/fc09-m07-a05-gates-do-projeto.md) · [Guidelines de UI](../m07-projeto-pratico/fc09-m07-a07-guidelines-de-ui.md) →
