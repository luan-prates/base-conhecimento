---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Skills"
aula: 15
titulo: "Conditional details"
duracao: "07:26"
status: transcrita
conteudo_id: 17543
video_id: "40fddc10-4649-4ba0-96d7-7c1fd53eb1b8"
temas: []
---

# Conditional details

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Skills](fc08-m03-skills.md)

← [Progressive disclosure](../m03-skills/fc08-m03-a14-progressive-disclosure.md) · [Agents.md vs Skills e Progressive disclosure](../m03-skills/fc08-m03-a16-agents-md-vs-skills-e-progressive-disclosure.md) →

## Resumo da plataforma

### Conditional Details
Conditional Details é um pattern de organização em que a skill explicita condições para decidir qual arquivo ler, qual referência consultar ou qual caminho seguir. Diferente de uma skill puramente descritiva, aqui o conteúdo funciona como uma árvore de decisão embutida no próprio texto. Isso reduz ambiguidade porque o agente não precisa inferir sozinho qual documentação é relevante. A utilidade aparece quando uma mesma skill cobre cenários distintos e precisa direcionar a leitura conforme o estado real do projeto.

### Classificação por maturidade da codebase
Retomando a organização progressiva já estabelecida, a novidade aqui é usar sinais da codebase para classificar o sistema em categorias como Greenfield, Emerging, Established e Mature. Essa classificação pode ser derivada de artefatos como um arquivo de CodeBase Exploration ou uma análise arquitetural, observando contagem de componentes, acoplamento médio e integração entre partes. A categoria resultante não serve apenas para rotular o projeto: ela define qual referência especializada deve ser carregada em seguida. Assim, a skill deixa de ser um texto linear e passa a operar como um mecanismo de seleção contextual.

### Regras condicionais explícitas
A decisão precisa aparecer em regras claras, por exemplo: sem código ou com zero componentes, o projeto cai em Greenfield; em outros intervalos, passa para Emerging, Established ou Mature. O ponto central não é a nomenclatura das categorias, mas a explicitação do critério que leva a cada uma delas. Quando a condição está declarada, o agente consegue justificar a escolha e seguir um fluxo previsível. Isso melhora consistência entre execuções e reduz leituras irrelevantes.

### Encadeamento para arquivos especializados
Depois de produzir o output da classificação, a skill pode apontar diretamente para arquivos como `greenfield.md`, `emerging.md`, `established.md` e `mature.md`. Esse encadeamento transforma a decisão em navegação objetiva: primeiro identifica-se o contexto, depois abre-se apenas a documentação correspondente. Em relação ao uso de referências já visto anteriormente, a diferença aqui é que a leitura sob demanda passa a ser governada por condições explícitas. O ganho é economia de contexto com maior precisão operacional.

### Skill de assunto único versus skill roteadora
Uma skill pode ser altamente especializada em um único assunto, caso em que o `skill.md` atua como ponto de entrada para referências daquele domínio. Quando a skill cobre vários assuntos, o `skill.md` muda de papel e passa a funcionar como roteador, decidindo para onde o agente deve seguir. Conditional Details é especialmente útil nesse segundo caso, porque evita que um arquivo central grande vire um bloco indiferenciado de instruções. O design correto depende de quantos contextos distintos a skill precisa acomodar.

### Table of Contents como mecanismo de navegação
Quando uma skill cresce para centenas de linhas, uma Table of Contents deixa de ser apenas organização visual e passa a ser uma pista de navegação para o agente. Um índice com seções como `Greenfield Projects` e seus subtópicos oferece uma visão geral do conteúdo antes da leitura detalhada. Se o agente já sabe o que procura, ele pode saltar para a seção relevante em vez de percorrer o arquivo inteiro. Isso reduz consumo de tokens e diminui o risco de dispersão em partes não relacionadas ao problema atual.

### Categorização de conteúdo extenso
Conteúdo grande deve ser particionado por domínio de decisão, como referência de API, autenticação e regras de negócio. Essa categorização não serve apenas para humanos encontrarem informação mais rápido; ela também melhora a capacidade da IA de mapear o espaço da skill e selecionar o trecho necessário. Quanto mais nítida for a estrutura global, menor a chance de o agente carregar contexto excessivo ou misturar instruções de áreas diferentes. A organização, nesse caso, é parte do comportamento da skill.

### Janela de contexto e custo operacional
Mesmo que o custo de token tenda a cair, a limitação prática de janela de contexto continua relevante no desenho de skills. Começar uma sessão com uma fração significativa da janela já ocupada reduz espaço para raciocínio, código, logs e iterações posteriores. Além disso, uma skill excessivamente densa pode levar o agente a ignorar partes importantes, ler tudo sem necessidade ou se confundir com instruções concorrentes. Estruturar Conditional Details e índices bem definidos é uma forma de otimizar contexto antes mesmo da execução.

## Transcrição

**[00:00]** Bom, a gente parou aqui nessa parte de Domain Specific Organization, em relação à Progressive Disclosure, e aqui a gente tem um outro formato, que é um outro pattern, que é chamado de Conditional Details. Ou seja, é onde você realmente consegue colocar condições para ela fazer leituras de arquivos ou tomar qualquer tipo de decisão. Eu vou dar um exemplo aqui. Eu tenho... internamente uma ferramenta, diversos workflows para fazer análise de nível de maturidade de código. Então, na hora que a IA está tendo que tomar uma decisão de rodar alguma ferramenta ou fazer alguma análise de codebase ou qualquer coisa desse tipo, eu faço algumas categorias, ou seja, eu coloco ali se o nível de maturidade do sistema é um Greenfield, que é um projeto do zero, ou se é um Emerging, ou seja, ele tem poucos componentes, ou se ele é um Established, ou seja, já tem bastante componente, já tem padrões mais claros, ou se ele já está maduro, ou seja, já é um projeto Forte já é um brownfield aí no meio da história, né? Então, aqui no meio da história, eu posso colocar o seguinte, olha só... Métodos de detecção, né? Então, extraído o CodeBase Exploration, que é um arquivo que é gerado, ou...

**[01:28]** da análise arquitetural. Vê a contagem de componentes, a média de acoplamento, a integração, e aqui tem a classificação lógica. E é aqui que eu falo pra você que é em relação à Conditional Details. Por quê? Se eu não tiver código ou componente for zero, o nível de maturidade é Greenfield. Se não, é Emerging. Se não, é Established. Se não, aqui é Metro. Então, se você olhar aqui, eu estou trabalhando com condições extremamente claras. É que, obviamente, eu não tenho o restante do arquivo para não ficar muito grande aqui, mas você vai ver que conforme, uma vez que eu tenho esse output, desse tipo de maturidade, logo embaixo eu coloco se é greenfield, veja o greenfield.md, se for emerging, emergem.md, establish.md e o mature.md. Então, quando você começa a olhar as coisas dessa forma, você consegue perceber que ou eu tenho uma skill de altíssimo nível, que ela trata especificamente de um assunto, e baseado nisso, ela traz as referências para a gente ir lendo, ou eu tenho algo que pode falar de diversos assuntos, mas aí o meu skill.md é diferente, porque ele acaba sendo um roteador, E eu tenho casos onde existem condições para que o agente tome determinada decisão. Então, essas são três formas bem claras que você pode utilizar para trabalhar no dia a dia em relação a skills, as componentes e tudo isso.

**[03:23]** Uma dica que eu queria dar aqui para vocês também é o seguinte, sempre quando você tiver uma skill que acaba sendo grande, está batendo quase 500 linhas, Para evitar com que a IA tenha que ler tudo, e muitas vezes ela vai ver as 500 linhas, muitas vezes ela vai realmente carregar tudo, mas às vezes ela pode precisar de algum pedaço. O que você pode fazer? Você pode colocar uma Table of Contents. Então, você pode fazer algo do tipo Table of Contents. Acho que você já viu isso, é um sumário. E aí, no seu contents aqui, você pode colocar, sei lá, deixa eu diminuir isso aqui, vai galera, eu posso colocar algo desse tipo assim, olha, eu vou falar agora aqui sobre Eu quero falar agora aqui sobre Greenfield Projects.

**[04:43]** E daqui, desse Greenfield Project, o que eu posso colocar? Eu posso colocar diversos itens aqui. E esses itens aqui, eles simplesmente formam como se fosse um sumário, ou seja, como se ele fosse mesmo um índice. E o porquê que isso é importante? Porque nesses índices, quando o agente o bater e ele olhar, e ele sabe que ele está atrás, por exemplo, de Greenfield, O que ele pode fazer? Ele pode tentar pular diretamente para essa sessão sem precisar ficar pensando, gastando os tokens para todas as outras partes. Então, super recomendo. Está muito grande o que você tem de conteúdo? O que você pode fazer? Você pode simplesmente categorizar. Ou, por exemplo, eu vou criar uma referência de API, ou seja, para a área X eu tenho esses endpoints, ou existe isso que eu tenho que fazer. Para essa outra área eu tenho autenticação, para essa outra área eu tenho regras de negócio. Quanto mais a IA ela tiver uma visão geral, do que existe ali na sua skill, é melhor pra ela conseguir se adequar, entrar e ler cada vez mais o necessário. No final das contas, eu tenho uma perspectiva muito grande, tá, galera? Eu acho que daqui pra frente o custo de Token só vai diminuir. Eu acredito que daqui a um tempo, não que a gente não vai ficar preocupado com com quantidade de tokens, com janela de contexto, eu acredito que isso é algo que vai evoluir ao longo do tempo. Por outro lado, é muito frustrante você iniciar um projeto, iniciar uma sessão com 20% da sua janela de contexto já sendo utilizada. E também, mesmo quando o agente vai cair ali na sua skill,

**[06:45]** e você colocar tanta informação ali, ou vai fazer o agente pular, ou vai gerar mais confusão, ou vai fazer com que ele queira ler tudo. Então, essas técnicas e essas formas de você organizar acabam mudando muito, muito o jogo para que você consiga trabalhar ali e ter esses níveis de padrão. Uma outra coisa, também é você ajudar a IA a conduzir a forma de como ela vai trabalhar uma vez que ela tem ali a skill dela. A gente vai falar isso aí no próximo vídeo.

---

← [Progressive disclosure](../m03-skills/fc08-m03-a14-progressive-disclosure.md) · [Agents.md vs Skills e Progressive disclosure](../m03-skills/fc08-m03-a16-agents-md-vs-skills-e-progressive-disclosure.md) →
