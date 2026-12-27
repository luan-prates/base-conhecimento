---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Quick start"
aula: 10
titulo: "Testabilidade"
duracao: "08:51"
status: transcrita
conteudo_id: 17398
video_id: "8f7549bb-e2e3-4d1f-9bcd-99209dcac406"
temas: []
---

# Testabilidade

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Quick start](fc08-m02-quick-start.md)

← [Entendendo nos detalhes](../m02-quick-start/fc08-m02-a09-entendendo-nos-detalhes.md) · [Gotchas e policies](../m02-quick-start/fc08-m02-a11-gotchas-e-policies.md) →

## Resumo da plataforma

### Marcadores de teste
Marcadores de teste são rótulos explícitos que classificam subconjuntos da suíte, como unit, integration ou slow. Eles existem para transformar pedidos vagos como “rode os testes de unidade” em comandos determinísticos, sem exigir exploração do repositório. Quando o projeto também registra dependências operacionais desses marcadores, como “integração precisa de banco”, o agente deixa de inferir contexto e passa a executar o fluxo correto na primeira tentativa.

### Dados e helpers disponíveis para testes
Fixtures, usuários de teste, estados de autenticação e helpers do `conftest` formam o inventário operacional que o agente pode reutilizar ao escrever ou ajustar testes. Isso reduz duplicação, evita criação de dados inconsistentes e acelera a produção de casos úteis, porque o agente sabe de antemão quais blocos de apoio já existem. Em vez de improvisar factories ou payloads, ele parte de recursos reais como `createTestUserData` e `createLoginData`.

### Execução previsível dentro do container
Retomando a regra operacional já definida para o projeto, os testes devem rodar dentro do container quando essa for a forma oficial de execução. Mesmo que a stack seja facilmente inferível por `pytest` ou `jest`, o comando exato ainda precisa estar explícito para impedir desvios para a máquina hospedeira. A forma mais robusta é listar comandos diretos para cenários frequentes: suíte completa, teste por nome, apenas unitários e apenas integração.

### Evitar modo interativo em testes
Testes acionados por IA não devem entrar em modo interativo, porque isso bloqueia automação e interrompe o fluxo de execução. Em front-end com Jest, a flag `--watchAll=false` elimina esse comportamento e torna a execução compatível com um agente não interativo. O mesmo princípio vale para qualquer ferramenta que abra prompts, watchers ou sessões persistentes sem necessidade.

### Controle de artefatos indesejados
Ferramentas de teste podem gerar diretórios e relatórios que são úteis para humanos em depuração manual, mas atrapalham o fluxo automatizado quando aparecem por padrão. No caso de Playwright, definir o comando com `--reporter=list` evita a criação de reports desnecessários e mantém a execução mais limpa. Esse tipo de detalhe merece entrar no arquivo de inicialização porque altera diretamente o comportamento operacional do agente.

### Quando rodar todos os testes ou só os relacionados
A regra de escopo da execução precisa separar mudanças locais de validações amplas. Durante a interação, o padrão eficiente é rodar apenas os testes relacionados aos arquivos modificados; antes de PR ou após mudanças maiores, a suíte completa passa a ser obrigatória. Como a noção de “mudança grande” ainda depende de inferência, o comportamento deve ser observado e refinado com exemplos se o agente exagerar ou validar de menos.

### O que não vale a pena testar
Nem todo código merece teste dedicado, especialmente quando a cobertura já virá de integração ou quando o comportamento pertence à biblioteca ou ao framework. Entram nessa zona de exclusão validação de schema feita por biblioteca consolidada, CRUD simples já coberto em outro nível, renderização trivial de componentes e utilidades muito básicas como formatação. Essa restrição existe para evitar microtestes caros, redundantes e pouco informativos.

### O que deve ser priorizado nos testes
Os testes mais valiosos cobrem fluxos críticos do usuário e regras de negócio com risco real de regressão. Autenticação, upload, core CRUD, permissões, quotas, tratamento de erro, gerenciamento de estado e edge cases produzem mais segurança do que dezenas de testes triviais. A prioridade correta desloca o esforço do agente para comportamentos que realmente quebram o sistema quando falham.

### Guidelines específicas para conter exageros
Quando o agente começa a produzir testes demais, a resposta não é pedir “mais bom senso”, e sim registrar limites operacionais verificáveis. Regras como máximo de testes por arquivo, máximo de mocks por teste e comparação entre tamanho do teste e tamanho da implementação ajudam a detectar excesso estrutural. Essas guidelines não são universais; elas surgem do comportamento observado no projeto e devem ser ajustadas por feedback contínuo.

### Ajuste iterativo do arquivo operacional
A camada de testabilidade do arquivo de inicialização evolui por observação de falhas reais. Se o agente hesita para rodar um comando, usa a flag errada, testa biblioteca externa ou cria artefatos inúteis, a correção deve virar instrução explícita. O objetivo não é documentar tudo, mas capturar os pontos que eliminam repetição de erro e tornam a validação rápida e previsível.

## Transcrição

**[00:01]** Bom, pessoal, continuando então. Agora, aqui a gente entra também, indo no detalhe, uma parte em relação à parte de testes. Essa parte é muito crítica, porque se tem uma coisa que vai acontecer muito durante o processo de desenvolvimento, é rodar testes. E, se tem uma coisa que você também não quer que a IA perca tempo, é tentando entender como que você roda os seus testes, tá? Por quê? Porque tem sistema que os testes rápidos rodam em memória no SQLite, como esse cara aqui, tá? Existem casos que alguns tipos de testes, dependendo da situação, é para rodar com um banco de dados mesmo que vai rodar em produção, mas num ambiente ali docker da sua máquina. dependendo da situação, o teste vai ser completamente manual. Então, isso tem que estar transparente ali pra IA. Novamente, ela não tem que nem tentar varrer os arquivos para entender como rodar um comando de teste. É que nem a inicialização. Pediu para rodar teste tem que ser a coisa mais simples do mundo que ela nem vai hesitar, tá? E existem algumas coisas que vão ajudar. Por exemplo, aqui nesse caso, eu tenho Python Markers, ou seja, quando ele sabe que eu falo para rodar testes de unidade, ele vai pegar essas marcações de unidade. Quando é de integração, é essa marcação. E eu já estou falando aqui, para rodar de integração eu preciso de banco. Quando os testes são lentos, é dessa forma que você faz, e para fazer um skip você dá um "-n not slow".

**[01:30]** Então, nesse tipo de coisa, o que vai acontecer aqui nesse nosso caso? Isso vai mudar completamente a experiência que a Eva vai ter na hora que eu for falar e fazer desenvolvimento de qualquer tipo de teste. Na hora que eu fale, rode o teste de unidade ou rode testes correlatos, essa parte, ela vai saber em qual momento ela vai rodar, em quais marcadores ela vai utilizar. Outra coisa, quais são os dados que já vêm dentro do meu sistema que ela pode contar? Então, tem banco de dados, client, test user, usuário não verificado, autenticação, usuários múltiplos e tudo mais. Então, tudo isso aqui é o que está disponível para ela poder utilizar. E aqui, helpers, no conftest, createTestUserData, createLoginData aqui, por exemplo. E aqui, rodando testes. Então, olha só que interessante. Aparentemente, rodar testes, a IA iria conseguir inferir, principalmente, sei lá, estou rodando com Python, com PyTest, ou Jest com Node.js, tá? Isso aí é muito fácil da IA inferir.

**[02:37]** Por outro lado, o que acontece? Nesse meu caso específico, eu quero sempre garantir que a IA vai rodar os testes dentro do container, apesar de eu já ter colocado o comando lá. Nesse caso, o que eu prefiro fazer? Eu prefiro dar uma listinha muito simples de como ela roda os testes com comando direto, para ela não ter nem que pensar. E aí eu coloco todos os testes, teste específico pelo nome, somente testes de unidade, somente testes de integração, por exemplo. E está aqui o comando. Acabou. Ela tem a árvore de diretórios, caso ela queira saber mais e etc. Então, nesse caso aqui pra mim, pra esse projeto, nesse momento, os testes estão rodando liso e eu estou tendo zero problema da IA pererecando, procurando como rodar teste. Pronto, Andy? Mesma coisa. Olha só que interessante. Eu estou usando o Jest, então ó...

**[03:29]** teste de ambiente, o módulo de alias aqui, ele vai resolver com arroba, o arquivo de setup, e daqui você vai ver também que provides browser API mocks, e a gente vai seguir pra frente, vocês vão ver um pouquinho mais, apesar de aqui não ser um curso de front-end, mas o que é um teste é, patterns para conseguir fazer testing aqui, porque o front-end para a parte de teste é um outro mundo também completamente diferente. Se você for pedir para ele sair fazendo teste, ele vai criar fazendo teste em todos os componentes do mundo e daí de repente você vai ter com 50 mil testes testando um monte de coisa boba, tá? Então aqui tem alguns padrões que Estão sendo usados nesse momento para fazer os testes. E como é que eu rodo os testes aqui no frontend? Agora, olha só que interessante. Importante, sempre inclua menos menos watch all false para evitar modo interativo, tá?

**[04:29]** Outra coisa também é, toda hora que eu estava fazendo o teste end-to-end com o Playwright, ele estava gerando aqueles diretórios de report, que eu não quero que ele gere aqueles diretórios de report. Então, aqui, eu já coloquei o comando que ele vai rodar. Bonitão para fazer o teste com o Playwright. sem aparecer aqueles reports. Então, pessoal, se você perceber, não é nada de outro mundo, tá? Mas são coisas que você percebe que você usa no dia a dia, tá? Então, se aí a pererecar para fazer algum tipo de teste, na hora que estiver sendo desenvolvimento, você viu aquilo, para tudo, entende o porquê que ela não entendeu, não funcionou, o que você faz? Adiciona no seu arquivo, salva, manda executar de novo e vê se resolveu. Tem muita coisa, é um pouquinho de tentativa e erro, mas normalmente quando você acerta a linha, você não vai ter mais aquele tipo de problema. Beleza? E aqui ó...

**[05:28]** Regras de teste. Nunca use menos menos coverage, cover report, no pay write sempre use menos menos report igual list. Quando rodar? Todos os testes vão rodar com mudanças maiores, antes de PR, antes de uma tarefa específica. testes específicos, focado somente nas mudanças durante a interação. Por que eu estou colocando isso aqui? Porque, simplesmente, às vezes, você tem tantos testes no seu projeto e, às vezes, você fala, faz isso e testa. Daqui a pouco, ela está rodando todos os testes no seu sistema. Então, o que você pode fazer? Você pode colocar uma regra muito simples. Você menciona aqueles arquivos ali, roda só os modificados no momento. Antes de fazer um APR, ou se você fez uma mudança muito grande, Roda todos os testes. Mas como ela sabe se é muito grande? Como ela sabe se é específico ou não? Basicamente, é inferência. E por isso que é importante você testar o comportamento. Do jeito que eu coloquei aqui, está funcionando perfeitamente. Talvez, pudesse estar muito aberto. Então, poderia dar algum exemplo de teste específicos. Mas, mesmo assim, eu gerei guidelines aqui pra gente olhar. Então, olha só que interessante.

**[06:45]** O que ele tem que testar? Não testar, na realidade. Validação de esquema, crude simples, que os testes de integração vão cobrir, renderização de componentes, comportamentos do framework, utilidades triviais, tipo formatar data, formatar bytes, etc. Ou seja, eu falei para não testar isso. E o que testar? Critical user flows, tipo, autenticação, upload, core crude, aqui business logic with edge cases, locality, quotas, permissions, error handling, state management, edge cases. Ou seja, edge cases normalmente são aqueles pontos que normalmente não são óbvios e ele vai poder testar. Então, se você olhar aqui, tá?

**[07:34]** Eu estou deixando muito claro para evitar testes desnecessários. E como que eu cheguei nisso aqui? Porque eu percebi que ele estava fazendo uns testes muito bobos aqui comigo. Simplesmente ficava testando a validação do Pydent, sendo que o Pydent já é uma biblioteca que já tem a validação. ou fazendo diversos testes que são tão microtestes que simplesmente estava gastando tempo e gerando um monte de arquivos desnecessários. E se você quisesse, pode ser ainda mais específico, eu fui aqui, mas vai depender muito de cada um, é. no máximo 10 testes por arquivo, no máximo 5 mocs por teste, se o arquivo de teste tiver a implementação do arquivo de teste for maior que a implementação do arquivo, talvez esteja que muitos testes.

**[08:25]** rode os testes relacionados a cada finishing task step. Por quê? Porque no meu workflow eu tenho um step de tasks. A IA sabe qual step, qual passo ela está no processo de desenvolvimento. Então, aqui, cada vez mais são coisas que vão ficando específicas aqui do meu projeto. Então, vou parar por aqui porque a gente já falou sobre testes e a gente continua em seguida.

---

← [Entendendo nos detalhes](../m02-quick-start/fc08-m02-a09-entendendo-nos-detalhes.md) · [Gotchas e policies](../m02-quick-start/fc08-m02-a11-gotchas-e-policies.md) →
