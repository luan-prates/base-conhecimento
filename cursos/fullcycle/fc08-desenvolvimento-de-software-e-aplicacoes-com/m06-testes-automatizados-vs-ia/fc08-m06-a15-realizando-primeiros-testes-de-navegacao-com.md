---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Testes automatizados vs IA"
aula: 15
titulo: "Realizando primeiros testes de navegação com playwright-cli"
duracao: "06:45"
status: transcrita
conteudo_id: 17601
video_id: "fe127e5b-1065-4925-9eba-204202407aea"
temas: []
---

# Realizando primeiros testes de navegação com playwright-cli

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Testes automatizados vs IA](fc08-m06-testes-automatizados-vs-ia.md)

← [Testes E2E de navegação e playwright-cli](../m06-testes-automatizados-vs-ia/fc08-m06-a14-testes-e2e-de-navegacao-e-playwright-cli.md) · [E2E-Nav-Test Skill](../m06-testes-automatizados-vs-ia/fc08-m06-a16-e2e-nav-test-skill.md) →

## Resumo da plataforma

### Playwright CLI para executar um fluxo real de navegação
Playwright CLI permite pedir um fluxo de UI em linguagem natural e observar a execução diretamente no browser. Aqui, o ganho imediato aparece quando o comando aciona login e criação de um item na aplicação sem que você escreva o teste manualmente do zero. A instalação segue o pacote oficial `@playwright/cli`, e a escolha do browser padrão pode ser configurada no setup. O valor prático está em reduzir o atrito para validar um fluxo rapidamente, especialmente no começo da exploração de testes de interface.

### Uso de `--headed` para inspecionar a automação
O modo `--headed` abre o browser durante a execução, o que permite enxergar cada passo da navegação. Isso é útil para depuração visual: você confirma cliques, redirecionamentos, abertura de modal e comportamento responsivo sem depender apenas de logs. Retomando o uso de Playwright já conhecido, a preferência operacional pode continuar sendo headless no fluxo normal; o modo com janela aberta entra quando você precisa entender por que a automação tomou determinada decisão. Essa distinção evita tratar inspeção visual como padrão de execução.

### Pedido ad hoc de teste de navegação
Um pedido como “faça login e crie um novo item no sistema” funciona como experimento rápido, mas ainda é uma abordagem ad hoc. Ela serve para provar que a automação consegue navegar, interpretar a interface e concluir uma tarefa concreta. O problema é que esse tipo de instrução não define critérios de cobertura, independência entre cenários nem prioridade de fluxos. Funciona bem como primeira validação, mas não sustenta uma suíte E2E escalável.

### Descoberta de credenciais por fixture
A automação consultou uma fixture para descobrir usuário e senha padrão antes de executar o sign-in. Isso mostra que o fluxo não depende de credenciais digitadas manualmente nem de contexto implícito fora do ambiente de teste. Fixtures reduzem repetição e centralizam dados necessários para autenticação, o que torna a execução mais previsível. Quando o login depende de dados conhecidos e reutilizáveis, o teste fica menos frágil e mais fácil de reproduzir.

### Como a IA navega e se adapta à interface
A navegação não acontece como uma sequência cega de cliques; a automação observa a tela, ajusta largura, lida com overlay e tira screenshots para decidir o próximo passo. Esse comportamento é importante em interfaces responsivas, nas quais um elemento pode mudar de posição, ficar oculto ou exigir abertura prévia de menu ou modal. O fluxo de criação do folder expõe exatamente isso: antes de preencher o nome, a automação precisou encontrar o caminho correto na sidebar e abrir o modal correspondente. Teste de UI útil precisa considerar essas variações de estado visual.

### Validação do resultado e leitura de restrições da interface
A automação não apenas executou ações; ela também leu feedbacks da interface, como a restrição “only letters, numbers, spaces, hyphens, underscores allowed”. Esse detalhe mostra que validar UI inclui interpretar mensagens de regra de negócio e ajustar a entrada quando necessário. No fluxo demonstrado, o nome com acento gerou atrito, o que revela uma condição real do sistema que um teste precisa capturar. Navegar sem validar mensagens e estados finais produz falsa sensação de sucesso.

### Limite prático do sucesso inicial
Conseguir fazer login e criar um item pelo browser já demonstra valor imediato, mas esse sucesso isolado não resolve a estratégia de testes. Um sistema real exige cenários independentes, cobertura orientada por fluxo e atenção a permissões de usuário. Sem essa estrutura, a IA tende a gerar testes redundantes, deixar lacunas críticas e misturar dependências entre casos. O primeiro fluxo serve como prova de capacidade; a próxima necessidade é transformar capacidade em processo.

### Necessidade de estrutura para escalar testes E2E
Estruturar testes de navegação significa definir como pedir os cenários, quais fluxos são prioritários, quais pré-condições cada caso exige e como evitar sobreposição entre testes. A skill entra como mecanismo operacional para impor esse processo, não como obrigação da ferramenta. Quando a IA recebe um plano claro, ela deixa de apenas “tentar navegar” e passa a executar casos com intenção, escopo e critério de validação. Esse é o ponto em que testes de UI deixam de ser demonstração impressionante e passam a ser engenharia de qualidade.

## Transcrição

**[00:01]** Bom, pessoal, é o seguinte aqui, tá? O que eu fiz? Eu tenho esse projeto, que era o que a gente estava brincando com os testes, né? E o que acontece? Eu quero fazer testes de interface aqui nesse meu projeto. Então, o que acontece aqui, pessoal? Somente para você saber, se eu digitar aqui play, write, CLI, Você vai ver que ele está instalado e daí você segue exatamente o que está lá na página da Microsoft, npm install playwright, arroba playwright, barra cli, arroba latest e você vai ter esse cara instalado ali no seu computador. Tem opções interessantes que você pode escolher qual browser você quer instalar para ele utilizar como padrão, tem bastante opção aqui para você.

**[00:49]** Então, eu tenho algumas formas de pedir pra ele fazer os testes aqui pra mim. A forma que muita gente faz e que não é estruturada, e por isso que eu gosto de mostrar as coisas de uma forma mais estruturada aqui pra vocês, é o seguinte, tá? Muita gente fala o seguinte, tô dando um exemplo, tá? Faça um teste de navegação, sei lá, vou escrever, inclusive, com o Playwright CLI, fazendo o login e criando uma nova categoria no sistema chamada de vídeos de worship, por exemplo. Então, vou tentar escrever para ele fazer isso, vamos ver se funciona. Passa isso headed, ou seja, menos menos headed.

**[01:48]** Eu quero ver o browser abrir. Eu estou colocando especificamente porque, normalmente, no CloudMD, nas guidelines que eu tenho, eu sempre falo para, quando for trabalhar com Playwright, trabalhar headless, para não ficar abrindo o browser na minha frente. Basicamente é isso. Então, eu vou dar um Enter aqui e vamos ver como é que ele vai se comportar. Vamos ver se ele vai abrir o browser para mim. Não é esse browser que está aberto aqui na minha IDE. Ele tem que abrir um outro browser. Perceba aqui que ele já olhou e carregou a skill do Playwright CLI. E agora vamos ver se ele consegue trabalhar menos-menos-headed aqui pra mim. E prontinho, abriu a janela aqui do meu computador. com uma tela aqui para que você consiga ver direito. Agora ele clicou provavelmente em login, deixa eu tentar aumentar o zoom aqui para você ver melhor, mas isso não sei se vai atrapalhar a visualização dele ali no Playwright. E deixa eu fechar esse cara aqui que não preciso mais, e vamos ver ele aqui no nosso Chrome aqui do lado.

**[02:55]** Então, aqui ele está navegando. Perceba, ele buscou na fixture qual era o usuário e senha padrão para ele preencher. E agora ele vai dar o sign-in. Navegou aqui na nossa aplicação. Entrou. E agora ele sabe que precisa pedir para ele criar uma nova categoria. Vamos ver se ele acha aqui como é que cria novas categorias. Na realidade, não era categoria, era o novo folder que eu pedi para ele. Ah, e é folder sidebar porque eu tenho um sidebar aqui, se eu não me engano. Não sei como é que está a parte responsiva dessa parada. Vamos ver como ele... Ah, que ele tem aqui overlay. Então, ele fica fazendo todos os esquemas aqui, galera, para ele conseguir enxergar o que tem realmente na interface. Então, ele ajusta a largura, ele mexe na responsividade. Olha, ele abriu o modal ali para mim. Está vendo? E aí, ele vai preencher vídeos de worship. Vamos ver se ele vai criar o folder. Aqui para mim.

**[04:12]** E perceba, ele vai navegando, ele abre, tira o screenshot, aí ele sabe o que ele vai ter que fazer, e ele está falando only letters, numbers, spaces, ifs, underscores allowed. Eu não sei por que ele não está deixando, não sei se foi o tamanho, vamos ver. E beleza, ele criou e apareceu aqui, vídeos de worship. Então, abriu essa parada toda aqui, é que eu não tô com a janela inteira aberta, que já dá pra perceber, né? E prontinho, ele deu um fechar, fechou a janela aqui pra mim e falou que ele conseguiu fazer, ele vai fechar o browser e limpar os screenshots que ele teve ali, que ele acabou criando pra conseguir fazer, tá? Então, essa é uma forma, e é realmente fantástico, e ele conseguiu falar que fez a validação e etc, só aceita a letra sem acento, números e espaços, então deu rolo, né? Então, ele já trouxe algumas afirmações. Caras, isso aqui, de forma geral, é fantástico, porque nos ajuda pra caramba pra fazer os testes, né? Mas, o grande problema é que... Como que eu organizo esses testes? Como é que eu consigo fazer com que a IA, ela consiga...

**[05:27]** a gente, de forma intencional, consiga criar um plano para que a IA consiga testar melhor o nosso sistema, tá? Então, isso aí é uma das coisas mais importantes, porque pedir para ela fazer testes é fácil, a gente acabou de pedir, mas o ponto é que quando a gente está num workflow, onde eu desenvolvo, rodo testes automatizados ou fazer testes de navegação, eu preciso ter um processo para conseguir pedir para ela fazer, para ela não fazer testes redundantes, para fazer testes que façam sentido indeterminado dos fluxos e também para fazer testes que sejam independentes de outros testes. E também tem testes que são baseados na permissão que o usuário tem. Então, sistemas são complexos, inclusive, para a gente testar. No próximo vídeo eu vou mostrar pra vocês uma forma que eu trabalho, uma skill que eu tenho, que ajuda a fazer esse tipo de coisa. E perceba, galera, eu tô tacando um monte de skills em cima de você, mas cara, essas skills você pode modificar à vontade, mas você perceba que a skill não é algo obrigatório, a skill faz com que a gente reconheça que nós temos que ter um processo, e a skill ajuda a gente a trabalhar dentro desse processo.

**[06:40]** Beleza? Então, próximo vídeo, vamos nessa pegada das nossas skills.

---

← [Testes E2E de navegação e playwright-cli](../m06-testes-automatizados-vs-ia/fc08-m06-a14-testes-e2e-de-navegacao-e-playwright-cli.md) · [E2E-Nav-Test Skill](../m06-testes-automatizados-vs-ia/fc08-m06-a16-e2e-nav-test-skill.md) →
