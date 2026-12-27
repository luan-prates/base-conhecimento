---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Testes automatizados vs IA"
aula: 6
titulo: "Criando na prática planejamento para remoção de testes sem valor"
duracao: "11:36"
status: transcrita
conteudo_id: 17592
video_id: "07f83cbf-21ea-47e3-87e3-2ed7e7184b7d"
temas: []
---

# Criando na prática planejamento para remoção de testes sem valor

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Testes automatizados vs IA](fc08-m06-testes-automatizados-vs-ia.md)

← [Testes desnecessários](../m06-testes-automatizados-vs-ia/fc08-m06-a05-testes-desnecessarios.md) · [Report dos testes que poderiam ser removidos](../m06-testes-automatizados-vs-ia/fc08-m06-a07-report-dos-testes-que-poderiam-ser-removidos.md) →

## Resumo da plataforma

### Inventário quantitativo da suíte
Auditar uma suíte inflada começa por medir o tamanho real do problema. Um projeto com 958 testes de back-end e 1.834 de front-end, totalizando 2.792 testes, já oferece um sinal objetivo de possível excesso quando a complexidade do sistema não acompanha esse volume. Esse inventário não prova sozinho que a suíte é ruim, mas cria a base para investigar onde existe custo sem ganho proporcional de proteção.

### Acionamento do modo planejamento
O modo planejamento serve para pedir estratégia antes de pedir execução. Em vez de mandar a IA sair removendo ou reescrevendo testes, você força a construção de um plano de auditoria: o que mapear, como classificar, quais critérios usar e que saída produzir. Retomando o planejamento de auditoria já estabelecido, a novidade aqui é transformar esse raciocínio em uma sequência operacional observável dentro do agente.

### Prompt para mapear testes sem valor
Um prompt útil para auditoria precisa pedir quatro coisas ao mesmo tempo: inventário, classificação, critério de valor e estimativa de remoção segura. A formulação usada separa testes que protegem fluxos de negócio e regressões daqueles que são desnecessários, redundantes ou inúteis, além de exigir contagem aproximada do que poderia ser removido sem impacto negativo relevante. Escrever esse prompt “da cabeça” funciona quando o time já tem um racional claro sobre o que considera valioso; o ponto central não é copiar um template, mas explicitar a régua local do projeto.

### Critério de valor orientado a regressão
Teste valioso, nesse contexto, é o que protege comportamento relevante da aplicação: fluxo de negócio, feature importante, consistência de estado, tratamento de erro ou regra que realmente pode quebrar. O filtro não é “o teste executa código”, e sim “o teste detecta regressão que importa”. Isso evita repetir a armadilha já conhecida de confundir volume ou cobertura com confiança real.

### Testes cobertos por bibliotecas
Parte da auditoria consiste em identificar testes que apenas repetem garantias já fornecidas por bibliotecas. Se um schema do Zod já valida formato de e-mail, campos obrigatórios e tipos, criar testes só para confirmar que o Zod continua fazendo isso tende a gerar custo sem aumentar confiança sobre o comportamento do produto. A exceção depende do nível de dependência que a equipe aceita ter da biblioteca: quanto mais você confia nela como contrato externo, menos sentido faz testar o mecanismo interno que ela já garante.

### Classificação prática no front-end
A exploração do front-end usa categorias operacionais para separar valor de ruído. Entram como valiosos testes com múltiplos comportamentos, interações do usuário, lógica de estado, tratamento de erro e regras de negócio; entram como candidatos à remoção testes de render smoke sem meaningful assertion, validações triviais de display estático, classes de CSS e duplicações já cobertas em outro ponto. Essa classificação é útil porque transforma uma percepção vaga de “tem teste demais” em grupos auditáveis e comparáveis.

### Subagentes de exploração paralela
Quando o agente principal lança subagentes em paralelo, ele distribui a leitura dos arquivos para acelerar a exploração e reduzir pressão sobre sua própria janela de contexto. Cada subagente recebe um recorte do problema, processa diretórios, arquivos e testes, e devolve apenas o resultado consolidado do que foi pedido. Esse desenho importa porque auditorias em repositórios grandes deixam de depender de um único contexto monolítico, que rapidamente seria compactado ou perderia detalhes relevantes.

### Leitura do comportamento dos subagentes
Observar o que o agente invoca revela muito sobre a qualidade da auditoria. Um subagente chamado para `MapFrontEndTestInventory`, com instruções explícitas para listar arquivos, aplicar glob patterns e categorizar cada `test call`, indica que a exploração está sendo feita com granularidade suficiente para sustentar um plano confiável. Quando um subagente falha e é relançado, o ponto importante não é o erro em si, mas a capacidade do sistema de retomar a coleta sem perder o objetivo da análise.

### Janela de contexto e retorno consolidado
O uso de subagentes preserva a janela de contexto do agente principal porque ele não precisa carregar o conteúdo integral de todos os arquivos analisados. Em vez disso, recebe apenas listas, contagens, categorias e exemplos de remoção, o que mantém espaço para sintetizar um plano final. Esse padrão é especialmente útil em auditorias extensas, nas quais ler tudo no mesmo contexto consumiria tokens demais e forçaria compactação prematura.

### Custo do excesso de testes
Uma suíte inflada não custa apenas tempo de CI/CD; ela também consome tokens, esforço computacional e atenção humana durante a manutenção. No exemplo, a exploração paralela já mostra consumo alto de tokens por causa do volume de arquivos, do nível de effort e do modelo usado, o que evidencia que testes sem valor encarecem até a própria auditoria. Remover esse excesso não é uma limpeza estética: é uma redução concreta de custo operacional e de ruído para futuras decisões de qualidade.

## Transcrição

**[00:01]** Bom, pessoal, então vamos nessa. Eu preciso trazer aqui como que a gente pode fazer essa brincadeira aqui, tá? Então, o que acontece? Eu tenho um projeto aqui de Video Transcriber. É um código que eu já tenho aqui, já faz um bom tempo aqui. Ele tem back-end, ele tem front-end, etc. A questão não é essa. A questão é que esse código aqui, ele tem muitos testes automatizados, tá? Eu vou, inclusive, fazer a... Eu vou até fazer uma pergunta aqui. Quer ver ou assim? Quantos testes de back-end e front-end eu tenho no projeto? Aproximadamente. Eu vou trazer isso aqui para ele dar uma olhada. Vamos ver o que ele traz de retorno aqui para a gente. Vamos aguardar uns segundinhos para a gente dar uma olhada.

**[00:58]** E tá aqui, galera, aproximadamente 958 testes de back-end e 1.834 testes em 88 arquivos de front-end. No total, 2.792 testes para um projeto que a complexidade dele não é alta. Não é um projeto super simples, mas é um projeto que não tem uma complexidade gigante pra ter quase 3 mil testes, entendeu? Então, é disso que eu tô falando. O que eu fiz nesse caso? Eu comecei a criar esse projeto, chegou um momento que eu falei, eu quero tanto de cobertura, faça todos os testes necessários. e deixei A e A trabalhar aí em relação aos testes, e aí a gente começa a perceber o grande problema que a gente acaba encontrando na frente, gerar um monte de teste bobo e que não faz sentido ter, tá? O que eu vou fazer? Eu vou entrar em modo planejamento aqui, tá? Então, se você olhar aqui, ó...

**[01:57]** Plan Mode, tá? Isso tem praticamente em todos os agentes de IA, galera. Você pode estar usando o Gemini, você pode estar usando o Cloud Code, o Codex, você pode estar utilizando o Cursor, você pode estar usando a IDEC4 hoje em dia, você vai encontrar o modo Planejamento. O modo Planejamento vai te ajudar a criar um plano de ação para que você consiga interagir com a IA para ela conseguir fazer o mapeamento. E agora, eu não vou nem fazer um prompt e colar um prompt, eu vou escrever aqui da minha cabeça, somente para você tentar entender uma ideia e depois eu vou mostrar para vocês de uma forma mais, vamos dizer, estruturada e organizada, tá? Então, eu vou fazer o seguinte, quero que você mapeie todos os testes back-end e front-end, avalie quais testes realmente geram valor para a aplicação e cobrem fluxos importantes de negócio, de feature, que garantem realmente problemas de regressão. Não quero você... Na realidade, eu quero fazer o contrário, né? Baseado nisso, entenda quais são os testes considerados desnecessários, redundantes, inúteis, que não geram valor para aplicação e que não deveriam existir.

**[03:48]** Obviamente, se há regras de negócio e componentes que precisam manter a consistência e estado do projeto, esses testes deverão deverão existir. Isso que eu estou colocando. Traga para mim a quantidade aproximada de testes que eu poderia remover e que não geraria um impacto negativo no projeto, principalmente referente a regressões.

**[04:45]** evite totalmente testes que já, em tese, são cobertos pelas próprias bibliotecas. Exemplo, o Zod, onde ele vai identificar esses próprios caras Esses próprios caras, galera, só para vocês saberem, já têm o próprio mecanismo de validação. Então, não preciso criar, às vezes, um teste. e criar um teste para validar algo que uma biblioteca externa, naquele caso, já está validando. Obviamente que depende do nível de purismo que você quer ter. Tem gente que quer fazer algo extremamente puro sem depender completamente de uma biblioteca externa. Tem gente que quer e pode depender. Então, isso vai depender muito do seu approach como desenvolvedor, como arquiteto de software. Nesse caso aqui, eu não quero que ele fique validando se o e-mail é válido, e aquele model é uma instância de um, sei lá, de um Zod que já faz uma validação de e-mail, por exemplo. Entendeu? Boteca. Eu vou fazer totalmente esses testes assim. Traga para mim a quantidade de testes de back-end e traga para mim separado.

**[06:11]** entre back-end e front-end, tá? Perceba, galera, escrevi da minha cabeça aqui, e eu tô falando o porquê que eu escrevi da minha cabeça. Porque você pode fazer isso da sua cabeça, baseado no racional que você tem de testes na sua empresa, no que você realmente acredita que vale a pena ter. Então, essa aí é a nossa primeira etapa para a gente conseguir fazer o mapeamento dos nossos testes. Então, eu vou dar um rodar aqui, e agora, em modo de planejamento, ele vai criar um plano de como ele pode fazer essa identificação. Então, provavelmente, ele vai... a fazer uma avaliação de todos os testes. Ele está falando aqui que ele vai lançar três agentes de exploração em paralelo para tentar cobrir a maior parte de código possível ali para a gente. Então, a gente vai ter que aguardar um pouco para ver toda essa parada funcionar. Vou dar uns pauses aqui no vídeo para que o vídeo não fique gigante, inclusive, aqui, tá?

**[07:09]** E, pessoal, só para vocês verem uma coisa que é interessante, tá? Aqui no Cloud, ele teve um problema num agente e ele relançou um agente para pegar os testes de front-end. Olha que interessante quando um agente, no caso aqui o Cloud Code, o agente principal, envia uma solicitação para um subagente, que nesse caso é o agente de explore, tá? É um agente que é embedded, é built-in, no caso o Cloud Code, mas provavelmente aí em diversas ferramentas você tem agentes similares. Mas, assim, esses agentes, eles recebem um prompt, né? E como o Cloud Code, nesse caso, ele sabe do que a gente está precisando, olha o que ele fez.

**[07:55]** Ele invocou o agente para MapFrontEndTestInventory, usando o modelo SONET 4.6. E aqui, olha só que interessante, olha o prompt que ele passou para a gente. Olha, faça uma thorough investigation, uma investigação detalhada de todos os testes front-ends que estão nessa pasta aqui. Primeiro, liste os diretórios e arquivos. Use o globpattern.tests ou .spec nessa pasta. Depois, leia todos os testes de categorias e todos os testes each test call. Valuable, ou seja, esse teste, ele vale alguma coisa, ou seja, ele tem multi-behavior, user interactions, state logic, error handling, business rules. Zod library validation, testes que justifiquem, testes que justifiquem um Zod Schema Validation, Required Fields Type Checking, Things that Zod Already Guarantees, ou seja, coisas que o Zod já traz. Aqui, Render Smoke, ou seja, somente Render Without Crashing, ou seja, não tem nenhuma minimum, meaningful assertion, no final das contas. São chamar e fazer uma renderização básica de um componente que, na prática, você não vai conseguir, na realidade, garantir muita coisa, principalmente com mudanças rápidas do front-end.

**[09:20]** Trivial, elementos resistentes, estáticos de display, classes de CSS ou qualquer coisa que não traga problemas de regressão. E de redundante, lógicas duplicadas que já estão testadas em algum outro lugar. Cada arquivo traga o caminho, o total de testes, a contagem por categoria e especifica os exemplos de testes que podem ser removidos. Be very thorough, basicamente... seja bem pique, seja bem profundo ao fazer isso e leia todos os casos, tá? E daí, basicamente, é aqui que ele começou a fazer e começou a ler todos os arquivos, aqui que ele está encontrando. Deixa eu voltar aqui para o agente para ver se ele está rodando, porque ele ainda está rodando para trabalhar, já faz nove minutos, galera, é que eu estou dando um pause no vídeo, e agora, pelo jeito, ele falou, agora eu tenho dados suficientes para escrever um plano. Deixa eu completar essa análise, porque o que está acontecendo? Ele soltou um monte de agentes de paralelo para sair vendo os pedaços dos códigos, Para quê? Para que a janela de contexto aqui do agente principal não fique cheia e já entre no processo de compactação. Então, ele joga isso para subagentes fazerem essa validação, essa verificação, e os subagentes têm a sua própria janela de contexto e, quando ele retorna, ele retorna só o resultado do que foi pedido e esse agente preservou a janela de contexto dele. Então, o que está acontecendo é que todos os agentes que rodaram aqui de Explore

**[11:01]** retornaram essa lista de arquivos. Perceba que ele tem parte 1, parte 2, ou seja, eles se dividiram aqui para fazer todas essas chamadas. E moeu Token pra caramba, na realidade, porque eu acho que estou com um eforte alto e ainda estou usando o modelo Opus e etc. Então, olha só que interessante, galera. Olha só. Vamos olhar o modo de planejamento dele nesse momento aqui. Para que esse vídeo não fique gigante, eu vou parar o vídeo aqui e a gente continua para a nossa interpretação dos dados que ele trouxe aqui.

---

← [Testes desnecessários](../m06-testes-automatizados-vs-ia/fc08-m06-a05-testes-desnecessarios.md) · [Report dos testes que poderiam ser removidos](../m06-testes-automatizados-vs-ia/fc08-m06-a07-report-dos-testes-que-poderiam-ser-removidos.md) →
