---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Design system"
aula: 11
titulo: "Criando projeto Next.js"
duracao: "12:45"
status: transcrita
conteudo_id: 17929
video_id: "99016cc1-0734-4756-8bf1-bcb6c9f992d1"
temas: []
---

# Criando projeto Next.js

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Design system](fc08-m09-projeto-pratico-workflow-base-design.md)

← [Design final do StreamTube](../m09-projeto-pratico-workflow-base-design/fc08-m09-a10-design-final-do-streamtube.md) · [Configuração remota do Figma MCP](../m09-projeto-pratico-workflow-base-design/fc08-m09-a12-configuracao-remota-do-figma-mcp.md) →

## Resumo da plataforma

### Bootstrap do projeto com `create-next-app`
Criar o front-end com Next.js estabelece a base onde o design vindo do Figma será implementado e validado. Nesse fluxo, a geração visual só passa a ter destino real quando existe uma aplicação capaz de receber componentes, estilos e comportamento. O uso da CLI oficial com `npx create-next-app` reduz ambiguidade na configuração inicial, porque aplica um template consistente com as convenções atuais do ecossistema. Escolhas como TypeScript, ESLint, React Compiler e Tailwind já deixam o projeto pronto para evolução com agentes de IA e para manutenção mais previsível.

### Nomeação e organização inicial do projeto
Dar um nome claro ao diretório evita confusão quando existem múltiplos projetos Next.js no mesmo ambiente. Essa decisão parece operacional, mas impacta diretamente a navegação entre pastas, scripts e contexto de ferramentas automatizadas. Em projetos assistidos por IA, nomes ambíguos aumentam a chance de comandos serem executados no lugar errado. Uma estrutura inicial limpa reduz erro humano e também erro de automação.

### `AGENTS.md` e `CLAUDE.md` como proteção contra drift de versão
O arquivo `AGENTS.md`, equivalente ao `CLAUDE.md`, funciona como instrução operacional para o agente de IA dentro do repositório. Em Next.js isso é especialmente útil porque o framework sofre breaking changes entre versões, e o modelo pode estar treinado com convenções antigas ou intermediárias. Por isso, além da documentação pública, faz sentido orientar a IA a consultar as docs embarcadas em `node_modules` quando elas existirem no ambiente de desenvolvimento. Essa estratégia reduz respostas baseadas em memória desatualizada e melhora a aderência do código à versão realmente instalada.

### Consulta de documentação local no ambiente de desenvolvimento
Quando a documentação da dependência está disponível localmente, ela representa a fonte mais próxima da verdade de execução do projeto. Isso não substitui toda busca externa, mas evita que o agente implemente APIs incompatíveis com a versão presente no lockfile. Como esse conteúdo vive dentro de `node_modules`, ele é útil para desenvolvimento e não faz parte da entrega de produção. O ganho principal é alinhar geração de código, convenções de API e comportamento esperado do framework.

### Tailwind CSS como base de estilização
Tailwind é a biblioteca de estilização escolhida porque combina bem com implementação rápida de interfaces e com geração assistida por IA. Em vez de depender de folhas de estilo extensas e altamente encadeadas, o projeto passa a usar classes utilitárias diretamente nos componentes. Isso acelera prototipação, facilita ajustes locais e torna mais explícita a relação entre estrutura e aparência. A popularidade do Tailwind também ajuda porque há mais padrões consolidados para ferramentas automatizadas seguirem.

### Filosofia Utility First
Utility First significa compor a interface com classes pequenas, cada uma responsável por uma propriedade ou por um conjunto mínimo de propriedades. Essa abordagem reduz o efeito cascata típico de CSS mais acoplado, no qual uma alteração em nível superior pode quebrar partes distantes da interface. O custo é um `className` maior dentro do JSX, mas o benefício é previsibilidade de estilo e manutenção mais localizada. Em interfaces complexas, essa troca costuma valer a pena porque diminui o risco de regressões visuais difíceis de rastrear.

### Leitura e composição de classes pela IA
A IA tende a trabalhar bem com Tailwind porque as decisões visuais ficam serializadas em classes explícitas, em vez de espalhadas por múltiplos arquivos CSS. Isso facilita gerar componentes, ajustar espaçamentos e combinar estados visuais sem precisar inferir tanta cascata implícita. Extensões de editor ajudam na inspeção dessas classes, mostrando rapidamente o significado de utilitários menos óbvios. O resultado é um ciclo mais curto entre intenção visual, geração de código e revisão humana.

### Variáveis de tema em `:root` e suporte a light/dark
O CSS base do projeto define variáveis globais em `:root`, que servem como ponto central para temas como light e dark. No browser, valores como `background` e `foreground` podem ser lidos com `var()`, enquanto regras como `prefers-color-scheme` permitem reagir à preferência do sistema operacional. Isso cria uma camada de abstração entre o valor bruto da cor e o uso efetivo no componente. Se houver um seletor manual de tema, a mesma estrutura pode ser reaproveitada para alternância controlada pelo usuário.

### Compilação do Tailwind e geração de classes
Tailwind não entrega apenas o CSS escrito manualmente; ele compila instruções, tokens e convenções em um CSS final consumido pela aplicação. Prefixos e padrões reconhecidos pela ferramenta podem virar classes concretas durante o build, o que explica por que parte do sistema parece declarativo e parte aparece somente no CSS gerado. Esse mecanismo é importante para entender a ponte entre variáveis do projeto e utilitários disponíveis no markup. Sem essa leitura, fica difícil saber quando um valor está sendo reutilizado corretamente e quando está sendo apenas aproximado.

### Tradução de tokens do design system para o front-end
Retomando os tokens já definidos anteriormente, o ponto novo aqui é a tradução deles para as convenções reais do projeto Next.js com Tailwind. Alguns tokens coincidem com utilitários nativos da biblioteca; outros exigem personalização para preservar medidas, cores e tipografia com precisão. Se a IA mapear um valor do Figma para a classe “mais próxima” em vez da classe correta, surge drift visual entre design e implementação. A fidelidade depende de decidir conscientemente quando reutilizar utilitários existentes e quando criar extensões específicas.

### Drift visual e responsabilidade técnica do front-end
Se o Figma define um `font-size` e o front-end aplica outro valor por aproximação, a interface já deixou de ser fiel, mesmo que a diferença pareça pequena. Esse tipo de desvio se acumula em espaçamento, tipografia, cores e comportamento responsivo, produzindo uma implementação apenas parecida com o design original. A IA acelera a execução, mas não elimina a necessidade de julgamento técnico sobre equivalência, personalização e compatibilidade com um código legado ou moderno. O front-end continua sendo uma camada ativa de decisão, não apenas um destino passivo para o design.

## Transcrição

**[00:00]** Nesta aula, nós vamos criar o projeto front -end para que nós possamos dar continuidade ao trabalho de conectar com as coisas do Figma. A partir de agora, nós não conseguimos fazer nada sem ter um front -end para onde as coisas vão. Então, como nós vamos utilizar o Next .js, que é esse framework criado pela Vercel, muito conhecido, até se você não trabalha, provavelmente você sabe da Vercel. Ela proveu serviços de nuvem, é um dos principais frameworks e todo ano o Next .js cresce enormemente. Com o IA também tem sido uma boa ferramenta de front -end e nos permite ter ali o back do front, o back dele para poder fazer coisas, até como conectar em banco de dados e etc. Eu vou fazer a instalação nem utilizando o IA, eu prefiro fazer a instalação utilizando o CLI, aqui do... próprio Next .js, que é esse CreateNextApp, então roda o npx com o CreateNextApp.

**[01:00]** Nós já temos o Node instalado, porque já tínhamos feito isso lá atrás. Vou dar apenas um Enter e agora ele vai me fazer algumas perguntas. Eu vou chamar esse projeto de Next FrontEnd. Eu não quero que tenha nenhum tipo de confusão. na hora de abrir as pastas. Então tem o Next .js, apesar que tem o Next... Vou colocar Next .frontend, como eu já tinha o Next .js Project. Vou deixar exatamente dessa forma. Aí ele vai me perguntar se eu quero trabalhar com os padrões TypeScript, S -Lint, React Compiler. E ele acrescenta já o arquivo do Agents .md, que equivale ao CloudMD. Então eu quero tudo isso, já está ótimo. Então ele já vai fazer a instalação de tudo que é necessário e da dependência do Tailwind, que vai ser a biblioteca de estilização que nós vamos utilizar.

**[01:57]** O Tailwind é uma das bibliotecas mais utilizadas e famosas hoje do mercado. Inclusive o Cunha acaba ajudando também muito a implementar as telas. Então agora nós temos o nosso projeto. Ele já está aqui com o Agents .md. Eu não quero trabalhar com esses conceitos aqui nesse momento, a gente está focado aqui no Cloud Code, mas aí você pode manter se você quiser. Vou pegar isso aqui, e como ele criou um link simbólico, eu vou apenas criar o arquivo novamente e colocar as mesmas instruções.

**[02:46]** Esse Cloud MD, o Agents MD que ele criou, é muito importante porque o Next .js é um framework que costuma ter breakchanges, certas breakchanges de uma versão para outra. Então, o que ele está colocando aqui é que tem a parte das convenções de APIs, pode ser diferente dos dados treinados da IA. Então, ele está recomendando que ao invés que vá se buscar lá na documentação do Next .js, ou até mesmo que vá fazer uma busca com Context7, que ele leia as docs que estão dentro da NodeMods. Então, dentro aqui, nós podemos pegar Next, nós vamos ter Kindest e Docs.

**[03:45]** Então tem uma série de markdowns aqui. Obviamente isso aqui é somente para desenvolvimento. Em produção isso aqui não ficaria. Mas como nós já temos as instruções dessa forma, fica muito melhor para que a IA não se confunda. É muito comum, às vezes ela pode estar treinada em uma versão bem mais antiga do Next e você está usando uma versão mais nova. Ou o contrário também, ou pode surgir uma versão... Ela está treinada na versão mais nova, mas surge uma mais nova ainda. Então isso aqui vai ser já algo pilar desse CloudMD, porque tem o CloudMD do NestJS, então estamos com isso aqui já pronto.

**[04:35]** Eu quero falar um pouco do Tailwind, nós temos aqui até a página padrão, vamos até ver se isso está funcionando corretamente. Depois nós vamos configurar o Docker também nesse projeto, não vai ser agora. Mas ele vai rodar aqui na porta 3000. Então nós teremos uma página de boas-vindas do Next.js. Está aqui. Aquela página é esse componente do React. Então tem todos os elementos, a forma de trabalhar, misturado código junto com a programação, da forma bem característica. Mas o que eu quero chamar a atenção...

**[05:22]** é para esse número de classes que estão aqui. Isso é o Tailwind. O Tailwind que é amado por algumas pessoas, odiado por outras, mas é uma das tecnologias mais usadas e aumentou muito mais ainda a utilização com a IA, porque é bem fácil para IA poder entender as classes e fazer a combinação entre elas. Nós trabalhamos com um conceito de CSS chamado de Utility First, esse é o... Serna é filosofia do Tailwind, que são essas classes utilitárias. Então nós temos a classe Flex, que vai ter apenas uma propriedade. Então uma classe vai ter uma, duas ou três.

**[06:09]** Normalmente a maioria tem uma propriedade só. Poxa, mas por que criar classes com apenas uma propriedade? Justamente para poder evitar aqueles problemas em cascata, que você vai encadeando, CSS altera alguma coisa. no nível superior, acaba quebrando o seu design inteiro. Se você não souber lidar com isso no CSS, quando o seu design ficar muito complexo, fica impossível fazer manutenção. Então, na verdade, não tem encadeamento. Você vai combinando as classes. Então, o class ou className, aqui no caso do React, acaba ficando grande mesmo. A princípio, isso pode assustar, mas depois que você acostuma, na verdade... você até aumenta a sua produtividade.

**[06:55]** As pessoas que acostumam com o Tailwind dizem que é muito mais fácil você prototipar e fazer as telas do que com o CSS comum. Você pode até instalar, se Você quiser, a extensão aqui do Tailwind, porque aí quando você passa o mouse, você já sabe qual é a classe. Esses padrões aqui são fáceis de adivinhar, mas quando você tem alguma classe mais específica, você vai lá e tira a sua dúvida. Então, a dinâmica da IA vai ser ela ou criar as páginas e criar os componentes utilizando essas classes. Agora, ela vai transcrever os tokens, eu estou falando dos tokens do Design System, para cá.

**[07:50]** Algumas coisas já são padrões do Tailwind, outras podem ser personalizadas. O que acontece é que quando nós compilamos isso aqui, porque esse aqui é o CSS base do projeto, ele não é carregado assim, porque tem instruções aqui que inclusive não vão funcionar, mas importa se eu tenho índice CSS, tem a definição aqui desse root que vai ser o tema light, tem o background branco com a cor de fonte... mais voltada para o escuro. Então essas variáveis, veja só, eu tenho aqui esse tema light e o tema dark, então ele define o root, o root é o marcador global para essas variáveis. No Browser, utilizamos o var para pegar o background e o foreground, então dependendo do que acontecer...

**[09:00]** ou essa parte aqui que vai ser o dark, está vendo como ele coloca o Preference Color Scheme? Vai ser dark, então ele define esses valores, ou seria o light se eu quiser colocar um botãozinho para o usuário escolher o tema dele. Quando ele compila, ele vai pegar o que está aqui, combinado com o que ele já tem, e gerar um novo CSS. Nós até podemos ver isso aqui. Temos aqui a parte do CSS, provavelmente esse camaradinho aqui, aqui na parte de sourcing.

**[10:02]** Temos font-face, por aí vai. Está vendo que as classes são compiladas? Quando nós definimos algumas informações aqui, por exemplo, se eu definir aqui um text-sm, vai ser 4 pixels. Isso aqui seria uma variável, mas tem variáveis com um prefixo padrão como esse text, que ele vai acabar fazendo ela virar uma classe, dessa forma.

**[10:49]** Ah, eu tenho a variável, então eu vou criar uma classe, então nós podemos usar lá. A questão aqui agora é fazer com que essa tradução do Figma ou de qualquer outra ferramenta consiga casar com essas propriedades. porque nós podemos já de modo prévio criar as variáveis, mas aí ele vai tentar combinar classes existentes do CSS que às vezes podem não condizer com os tamanhos e com as propriedades, pode ser parecido, ele vai lá e faz alguma inferência. Então, nós temos que tomar cuidado nessa implementação, nessa tradução, para que esse design fique... fidedigno, senão nós vamos ter esses drifts, essas diferenças. Lá no Figma está definido que a fonte size é 5, mas aqui está 4.

**[11:45]** Isso causa uma distorção no design. Então, esse entendimento de eu tenho as variáveis, algumas vão virar classes, como que nós vamos às vezes combinar questões discrepantes, isso precisa ser definido nessa tradução, nesse processo. que nós vamos fazer juntos, mas já é uma prévia para que a gente entenda que são desafios a se tomar, porque nós temos aqui o Tailwind CSS, você pode ter outras N tecnologias que você usa no seu front-end, pode ser um front-end mais remoto, mais legado, em que você vai ter que fazer essas adaptações. A IA vai te ajudar nesse processo, mas você que vai tomar essa decisão. Então, vê como que nós... Logo de cara, nós continuamos a ter o front-end ainda ativo? Ele não morreu.

**[12:36]** Nós temos várias questões a serem mantidas e ajustadas para que o nosso front-end esteja condizente com o design.

---

← [Design final do StreamTube](../m09-projeto-pratico-workflow-base-design/fc08-m09-a10-design-final-do-streamtube.md) · [Configuração remota do Figma MCP](../m09-projeto-pratico-workflow-base-design/fc08-m09-a12-configuracao-remota-do-figma-mcp.md) →
