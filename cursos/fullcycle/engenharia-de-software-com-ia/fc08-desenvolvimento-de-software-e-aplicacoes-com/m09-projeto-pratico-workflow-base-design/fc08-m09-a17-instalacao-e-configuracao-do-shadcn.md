---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Design system"
aula: 17
titulo: "Instalação e configuração do shadcn"
duracao: "09:34"
status: transcrita
conteudo_id: 17935
video_id: "fc36e031-eb21-4d51-a738-912cab1b1149"
temas: []
---

# Instalação e configuração do shadcn

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Design system](fc08-m09-projeto-pratico-workflow-base-design.md)

← [Skill de aplicação dos tokens no código](../m09-projeto-pratico-workflow-base-design/fc08-m09-a16-skill-de-aplicacao-dos-tokens-no-codigo.md) · [Sincronizando globals.css com o Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a18-sincronizando-globals-css-com-o-figma.md) →

## Resumo da plataforma

### Papel do shadcn na base de componentes
O shadcn funciona como uma base de componentes reutilizáveis para aplicações front-end. Ele acelera a construção da interface porque entrega componentes prontos para serem incorporados ao projeto, mas sem substituir a responsabilidade de alinhar a implementação ao design system. Neste fluxo, a fonte da verdade continua sendo o Figma e seus tokens; o shadcn entra como estrutura inicial para organizar e evoluir a biblioteca de componentes.

### Inicialização no projeto Next.js
A instalação é feita com `npx shadcn@latest init`. O inicializador detecta a estrutura do projeto Next.js e configura os arquivos nos locais esperados, além de perguntar qual base de componentes será usada, como Base UI ou Radix. Ao escolher Radix, o projeto passa a receber uma implementação inicial compatível com essa fundação, o que influencia variantes, estilos padrão e utilitários adicionados.

### Dependências e arquivos gerados
A inicialização adiciona dependências como `class-variance-authority`, `tailwind-merge`, pacotes do Radix e, em alguns casos, `lucide-react`. Nem toda dependência instalada precisa permanecer: se o projeto já possui sua própria estratégia para ícones, por exemplo, `lucide-react` pode ser desnecessário. O processo também cria arquivos como `components.json`, componentes base em `components/ui` e utilitários em `lib`, estabelecendo convenções de importação e organização.

### `components.json` e aliases de importação
O `components.json` centraliza decisões estruturais do ecossistema do shadcn, como arquivo de CSS, estilo-base escolhido, cor principal e aliases de caminho. Esses aliases definem de onde os componentes serão importados e ajudam a manter a biblioteca consistente ao longo do projeto. Em vez de espalhar convenções pela base de código, o arquivo concentra a configuração que orienta a geração e a instalação de novos componentes.

### Mescla de classes com Tailwind
O utilitário de mescla de classes permite combinar classes do Tailwind dinamicamente sem gerar conflitos triviais entre utilitários equivalentes. Isso é importante porque os componentes do shadcn são compostos por variantes e estados, e a combinação final de classes precisa continuar coerente. Retomando a base do projeto criada anteriormente com Tailwind, essa camada facilita a customização sem exigir reescrita manual de toda a lógica de composição.

### Alterações no `globals.css`
A instalação modifica o `globals.css` para incluir variáveis e convenções esperadas pelos componentes gerados. Essas mudanças podem envolver tokens de cor e formatos modernos como OKLCH, embora o projeto ainda possa continuar trabalhando com hexadecimal ou RGB. O ponto central não é o formato em si, mas garantir que os nomes e valores definidos no CSS global correspondam ao design system que veio do Figma.

### Componente base não equivale ao design final
O botão criado automaticamente serve como ponto de partida, não como representação fiel do componente do produto. As variantes e propriedades fornecidas pelo shadcn refletem o padrão da biblioteca escolhida, mas não conhecem variantes específicas do seu design system. Se o projeto tiver uma variante própria, como uma opção semântica adicional, ela precisa ser implementada manualmente na evolução do componente.

### Desalinhamento entre estilos padrão e tokens do projeto
Quando o botão renderiza com aparência incorreta, o problema costuma estar no desacoplamento entre as classes usadas pelo componente e os valores definidos no `globals.css`. Um utilitário como `bg-background` só produz o resultado esperado se o token correspondente estiver corretamente mapeado no tema global. O mesmo vale para tipografia, espaçamento e outras classes semânticas: o componente pode estar tecnicamente correto, mas visualmente errado se os tokens não refletirem o design aprovado.

### Auditoria das classes geradas
Depois da instalação, é necessário revisar se as classes aplicadas pelos componentes padrão realmente correspondem às convenções do projeto. Algumas classes podem existir e funcionar, mas ainda assim não serem as classes certas para o design system adotado. Esse ajuste é uma auditoria de compatibilidade entre a base gerada pelo shadcn, os tokens já sincronizados do Figma e as decisões de estilo do produto.

### Relação com IA no workflow
O ganho operacional aparece quando a IA passa a trabalhar sobre uma base de componentes já estruturada. Em vez de gerar componentes do zero com baixa consistência, ela encontra nomes, variantes, utilitários e padrões de composição já estabelecidos. Isso reduz improvisação na implementação e aumenta a chance de reutilização correta nas páginas, desde que a biblioteca esteja previamente alinhada com o design system real.

## Transcrição

**[00:00]** Nesta aula, nós vamos instalar o ShadCN, que é uma lib muito conhecida para front-end, que permite que nós organizemos componentes, criamos os nossos, pegamos componentes de outras pessoas. Então, é uma lib para ter essa base do que vai abastecer as páginas. Ela já era muito utilizada antes da IA e está sendo muito utilizada agora com a IA também. Então você pode acessar aqui ui.shadcn.com e logo de cara nós já vemos aqui os vários componentes, mas nós temos tudo isso aqui e mais outras coisas também. Além disso, você pode configurar um servidor MCP para quando você vai instalar ali no projeto e sempre tem que fazer um comando para poder puxar algum componente de pronto.

**[00:56]** Então, com o MCP, ele busca o componente e já instala. Aí amplifica mais quando eu quero puxar algum componente que eu preciso. Nós não vamos configurar porque o nosso design já tem tudo. Então, nesse caso aqui, tem que tomar cuidado porque a fonte da verdade é o Figma. E o ShadCN vai nos ajudar a organizar e ele vai trabalhar junto com os tokens que estão vindo do Figma. Agora nós vamos instalar o ShadCN no projeto. Eu já estou na pasta do Next.js e vamos rodar o npx do Node, ShadCN arroba latest para pegar a última versão, init. Ele identifica que eu já tenho o Next.js, então ele sabe posicionar as coisas de forma correta no projeto e vai me fazer algumas perguntas.

**[01:49]** Qual é a forma que você quer organizar a sua biblioteca de componentes? Quer usar o BaseUI ou o Radix? Vamos usar o Radix. com a variação nova. Nós temos várias outras variações, ou até criando uma própria se você quiser criar lá no site do ShadCN. Então, aqui eu vou colocar essa opção, e ele vai criar algumas coisas no projeto. Ele vai instalar algumas dependências já no package.json, pronto, temos tudo feito. Então, ele vai criar as bibliotecas aqui no package.json. Então, nós temos... essa aqui de Class, Variance, Authority, essa de Classes, o Lucidchart até não é necessário, a gente pode até remover, porque os nossos ícones já, Lucid React, seria se a gente quisesse trabalhar com os ícones deles, não é necessário, ADX adicionado, ShadCN, TailwindCSS para fazer merge das classes, ok.

**[02:57]** Temos todas as bibliotecas, o components.json sabe exatamente onde colocar as coisas, o que ele está usando por padrão, por exemplo, esse radix novo, qual é o arquivo de CSS, qual é a cor base, estamos colocando que é neutro, enfim, tem várias configurações que podem ser adicionadas aqui, mas tem os aliases que vão ser... os caminhos que nós vamos importar esses componentes, onde que eles vão ficar. Então, temos aqui UI, Componentes UI, onde ele adicionou a parte do botão. Então, ele já cria um botão por padrão. Temos outras coisas também. A parte de libs, ele fez a adição aqui da mescla de classes, que serve para a gente poder fazer isso de forma dinâmica.

**[03:46]** E nos layouts, ele acaba adicionando esse... importado ali do lib para fazer esse magic dessas classes. Então, quando eu tenho variáveis que não são valores diretos, eu posso fazer a mescla com as outras variáveis, fazendo a combinação ali de tudo para o Tailwind poder entender tudo de forma correta. E faz também as alterações no globals.css, porque ele vai incluir variáveis do ecossistema dele, e vai até colocar a forma de definir as cores, que é esse hex, nós podemos chamar assim, ou K-L-C-H, que é uma forma recente que foi criada, até já suportada pelos browsers mais novos, desde 2023 os principais browsers já trabalham com isso aqui, você pode colocar exatamente essa forma no CSS e vai ser entendido.

**[04:48]** É uma maneira mais eficiente quando você quer determinar um brilho sem perder a forma. Enfim, não vou entrar nesses detalhes, mas nós vamos trabalhar com hexadecimal. Eu não vou mudar agora para a gente não perder o foco aqui no ChatCN. Então, foram essas as modificações. Nós vamos ter que ajustar esse arquivo ainda, mexer em algumas variáveis, desfazer. Essas mudanças aqui não têm problema nenhum, nós podemos trabalhar com hexadecimal, RGB, o que a gente quer, ele não interfere nisso, mas por padrão ele acaba adicionando dessa forma. Vamos chegar aqui na página default e eu vou adicionar um botão. Então, esse é o ganho que nós temos, porque senão a gente teria que criar esses componentes lá do Figma que nós criamos.

**[05:39]** Transcrevê-los na mão, pedir para a IAR criar, e com certeza não ficaria muito bom. Então aqui eu posso declarar o botão com as minhas variantes, já tem todas as variantes pertinentes, todas as propriedades, todas as configurações lá no Figma, elas já vão vir para cá. Na verdade, vou até fazer uma correção, elas vão vir para cá depois, se eu tiver outras propriedades, obviamente aqui o ChatCN não sabe. Isso aqui é o padrão dele, vamos supor que eu tenha lá um XPTO como variante, então depois a gente teria que, no processo de desenvolvimento, fazer a atualização desse componente, mas a base dele já está pronta. Então, nós podemos rodar aqui o servidor para a gente ver esse resultado.

**[06:29]** Vamos ver se o botão vai ficar exatamente conforme nós especificamos. Estamos aqui no modo... Light, nós já vimos que o botão não está ok. Inclusive, quais foram as configurações do botão? Ele está outline? Ele está com outline. Se eu colocar o botão padrão, ele deveria ficar preto. Ele está totalmente despadronizado, exatamente porque ele mudou a forma de trabalhar aqui do globals.css. Então nós temos que fazer essas modificações. Mas assim, com o ShadCN... A IA vai entender já o componente, ela já vai fazer a criação nessa base usando tudo isso que já foi adicionado.

**[07:18]** E aí nós temos a nossa biblioteca de componentes para reusar nas páginas. E uma vez que o componente é criado, ele usa toda a combinação de classes do Tailwind. Então, o que a gente tem que garantir é que essas classes, por exemplo, essas aqui são padrões, essas classes existam de fato. Na verdade, todas vão existir, porque ele não vai usar nada fora do escopo, mas pode ser que alguma dessas classes tenha que corresponder a alguma configuração que tem que existir aqui no Globos. Por exemplo, se eu vou trabalhar com o BGBackground, como ele mudou aqui o background em algum lugar, ele colocou aqui, esse background tem que estar condizente com o nosso layout, então eu tenho que traduzir do Figma para o globals.css e o globals tem que estar condizente também com os componentes, nós precisamos revisar se as classes estão ok, às vezes ele pode estar utilizando uma classe aqui que não é exatamente o que nós queremos, nós já temos outra, que deveria ser utilizada. Por exemplo, temos aqui um texto...

**[08:41]** O que a gente tem de texto aqui? Tem algum tamanho de texto? Vamos supor que o botão está utilizando aqui, nesse caso, do texto extra... na verdade, texto extra small, mas... Na verdade, tem que ser outro. Então, nós temos que fazer esse alinhamento, porque o ShadCN sempre vai colocar já o padrão conforme o Radix, que é o que nós escolhemos. Mas aí pode ser que outras classes eu tenha que remover, adicionar. Então, nós temos que fazer essa auditoria também. Então, com isso aqui feito... Na próxima aula nós vamos fazer as correções pertinentes para deixar o nosso design alinhado aqui com o nosso código.

---

← [Skill de aplicação dos tokens no código](../m09-projeto-pratico-workflow-base-design/fc08-m09-a16-skill-de-aplicacao-dos-tokens-no-codigo.md) · [Sincronizando globals.css com o Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a18-sincronizando-globals-css-com-o-figma.md) →
