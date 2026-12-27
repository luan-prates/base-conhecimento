---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Design system"
aula: 10
titulo: "Design final do StreamTube"
duracao: "16:41"
status: transcrita
conteudo_id: 17928
video_id: "bc54a9d3-45c2-4a45-bd09-f43f981f2b26"
temas: []
---

# Design final do StreamTube

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Design system](fc08-m09-projeto-pratico-workflow-base-design.md)

← [Problemas na primeira versão do design](../m09-projeto-pratico-workflow-base-design/fc08-m09-a09-problemas-na-primeira-versao-do-design.md) · [Criando projeto Next.js](../m09-projeto-pratico-workflow-base-design/fc08-m09-a11-criando-projeto-next-js.md) →

## Resumo da plataforma

### Design final como base de implementação
Um design pronto para implementação não é apenas um conjunto de telas bonitas; ele precisa estar estruturado para ser reutilizado, ajustado e traduzido para código com previsibilidade. Aqui, o ponto central é que as telas foram geradas e refinadas com IA usando Claude Code e Figma MCP, sem edição manual direta como processo principal. Isso desloca o foco do trabalho para direção, revisão e organização do sistema visual. O ganho não está só em velocidade, mas em transformar design em um artefato operacional para desenvolvimento.

### Custo e produtividade do fluxo com IA
O uso intensivo de tokens tem custo real, mas esse custo precisa ser comparado com o valor de produzir um design completo, consistente e tokenizado em pouco tempo. Um volume de cerca de 13 milhões de tokens em dois dias, mesmo numa estimativa conservadora, ainda pode sair mais barato do que um processo tradicional equivalente. A consequência prática é que o desenvolvedor passa a conseguir assumir parte da construção visual do produto com apoio de IA. Isso não elimina a especialidade de design, mas redefine quem consegue produzir uma base utilizável.

### Construção iterativa por sessões e controle de contexto
Retomando o uso de contexto e tokens já discutido antes, a construção do design foi feita em múltiplas sessões para evitar saturação e alucinação do modelo. O recorte operacional ficou em torno de 300 mil a 400 mil tokens por sessão, trabalhando página por página e, em alguns casos, em batch para extração de componentes. Esse limite melhora a previsibilidade das respostas e reduz deriva estrutural no arquivo. Em vez de pedir “o sistema inteiro”, o fluxo quebra o problema em unidades que a IA consegue consolidar com mais consistência.

### Biblioteca de componentes no próprio arquivo
A base do design system aparece em um frame separado com os componentes reutilizáveis da interface. Botões, variações com loading, campos de texto, text area, checkbox, search, controles de privacidade, indicadores de progresso e ícones ficam organizados como biblioteca de consulta e reuso. Essa separação não é obrigatória no arquivo, mas facilita manutenção, inspeção e reaproveitamento entre páginas. Quando a IA ou o desenvolvedor precisam implementar uma tela, a referência visual e estrutural já está centralizada.

### Componentes como unidade de padronização
No arquivo, o contorno púrpura indica que o elemento é um componente, o que sinaliza reuso em vez de duplicação solta. Isso importa porque a consistência da interface deixa de depender de copiar e colar manualmente cada bloco. Se um botão muda, a alteração pode propagar para todas as instâncias associadas. Em telas mais complexas, esse padrão reduz divergência visual e simplifica a tradução para componentes do front-end.

### Variáveis em vez de cores hardcoded
Um componente bem estruturado não aponta para valores visuais fixos sempre que isso puder ser abstraído. Em vez de aplicar um hexadecimal diretamente no botão, o background referencia uma variável semântica como `primary`. Essa camada intermediária permite trocar o padrão visual inteiro alterando a definição da variável, sem editar componente por componente. O mesmo raciocínio vale para escalas de cor, radius, espaçamento e shadow.

### Primitivos e tokens semânticos
Os primitivos guardam os valores mais básicos do sistema, como escalas de cor, espaçamento e borda. Sobre eles, entram tokens semânticos que nomeiam intenção de uso, como `background`, `foreground` ou `primary`, em vez de expor diretamente um valor cru. Essa separação existe porque o mesmo papel visual pode apontar para valores diferentes em temas diferentes. O resultado é um design system mais estável: muda-se a implementação visual sem mudar o significado do token consumido pelos componentes.

### Temas light e dark por mapeamento de tokens
O suporte a light e dark não exige duplicar todos os componentes; exige mapear corretamente os tokens por modo. Um token semântico como `primary` pode apontar para `Almost Black 1000` no light e `Neutral 100` no dark, enquanto tokens como espaçamento e radius permanecem iguais nos dois temas. Isso evita ramificações desnecessárias na biblioteca e concentra a variação onde ela realmente existe: principalmente nas cores. O componente continua o mesmo; o que muda é a resolução do token no tema ativo.

### Estilos tipográficos como agrupamento reutilizável
Além das variáveis isoladas, o Figma permite agrupar propriedades de texto em estilos tipográficos. Um estilo pode combinar fonte, peso, tamanho e line-height, como em um padrão de display ou heading, para ser reaplicado em vários pontos da interface. Mesmo que esses estilos não sejam facilmente capturados por tool calls, eles continuam valiosos como convenção de organização. Isso reduz inconsistência tipográfica e deixa explícita a hierarquia textual do produto.

### Tradução do design para Next.js e Tailwind
Retomando a fundação já estabelecida entre design e implementação, o arquivo do Figma não vira código de forma automática e perfeita sem mediação. No front-end com Next.js e Tailwind, será necessário ensinar à IA como traduzir tokens, componentes e decisões visuais para a convenção local do projeto. Esse “mapa de tradução” define como uma referência do Figma corresponde a classes, componentes e padrões reais do código. Quando houver imperfeições no design ou incompatibilidades com a stack, o ajuste acontece conscientemente no código, não por cópia cega do layout.

## Transcrição

**[00:00]** Nesta aula nós vamos conhecer o design que nós vamos implementar no front-end. Este aqui é outro Figma separado daquele, os dois são compartilhados com vocês. Inclusive você pode fazer o mesmo processo que eu fiz, de pegar aquele básico e transformar nesse. Todas essas páginas que são as mesmas do básico, eu criei sem triscar em nada aqui no Figma. Eu não fiz uma modificação qualquer, não usei... uma paleta de ferramentas. Utilizei apenas o Cloud Code mais o Figma MCP. Em alguns momentos que ficaram algumas coisas erradas, eu cheguei até a tirar um print e passar para o Cloud Code para que ele fizesse a correção. Mas foi totalmente usando inteligência artificial. Veja, esse aqui é o tema light, nós vamos ter o tema light e o dark. O usuário vai...

**[00:57]** Poder escolher. Na verdade, não tenho nada planejado de mudança de tema, mas isso aí seria apenas um botão em qualquer lugar do sistema. Então aqui a tela de login, quando é light, tem esse campo de texto. Qualquer campo de texto vai ter esse fundo cinza e o botão preto. Eu posso mudar o tema clicando nesse botãozinho aqui de cima. Então vem aqui em tema, dark. O Dark está um pouquinho diferente do que eu tinha mostrado para vocês, porque o botão antes era vermelho e agora é branco. Então eu fiz algumas modificações no design, considerando que ele ficaria mais adequado, uma vez que a gente tem esses dois modos.

**[01:56]** Eu fiz algumas sessões ao longo de dois dias, obviamente não foi 24 horas e 24 horas, eu usei um final de semana para poder fazer esse design. E vamos fazer uma continha básica aqui. Eu gastei cerca de 13 milhões de tokens. O preço por milhão de tokens é mais barato da conta que eu vou fazer aqui agora. Mas vamos supor que cada um milhão de tokens nós estamos pagando 100 dólares. Então nós vamos ter o 13 vezes 100, que vai ser 1.300 dólares. Fazendo uma conversão grossa para o real.

**[02:44]** Vai ser sempre maior que 5 mil reais. Num design totalmente estruturado, usando componentes, usando os primitivos, tendo várias camadas de tokens. Tem os primitivos, tem os semânticos. Eu vou mostrar isso daqui a pouco. Todas essas páginas em dois dias. E olha que eu fiquei fazendo alguns refinamentos até desnecessários. Poderia ser até menos. Dois dias para 5 mil reais. É muito barato. Um design como esse custaria mais caro do que isso. E a questão também é a produtividade. Então, você desenvolvedor, até mesmo que não tenha experiência, é o que nós estávamos falando, agora você expandiu as suas habilidades.

**[03:37]** Você pode expandir, obviamente, se você quiser. Mas é isso que o mercado vai pedir. Agora você pode criar o design do seu projeto sem que tenha um design. Não é que nós estamos acabando com a profissão de design. A questão é que as coisas estão sendo definidas. Pense nisso. Uma pessoa leiga conseguiria fazer isso aqui que eu fiz também. Poderia demorar um pouco mais, mas ela conseguiria fazer. Porque uma vez que ela pede ali boas práticas, o que deve ser feito, pede para ele pesquisar na web, enfim, tem várias técnicas que pessoas não leigas já sabem aplicar. Então as coisas mudaram.

**[04:25]** Mas vamos falar sobre como que esse design foi construído. Então eu fiz várias sessões, fui enchendo a janela de contexto. Eu sempre usei o Opus, como eu falei que o Opus é um modelo que tem um bom resultado para poder fazer essa parte de criar as coisas no Figma e também criar no código. Quando chegava ali em torno de 300 mil, 400 mil, eu não gosto de passar disso para evitar que ele fique fazendo qualquer tipo de alucinação. O que eu fui fazendo de prompt foi fazendo página por página. Teve alguns momentos que eu pedi para ele fazer em batch. Pegue essa página aqui e extraia os componentes. Você pode dar detalhes, que o campo de texto vai ser o componente, o botão também vai ser o componente.

**[05:15]** E aí coloque isso no outro frame e reutilize através das páginas. Então aqui você vai encontrar componentes, que vai ter toda a base do nosso Design System. Olha só como que fica legal. Então aqui eu tenho a parte dos botões, tem o botão que é preenchido com a cor padrão, o Outline, o Secondary, tem o botão que vai ter o Loading, tem todas as variantes desse botão. Temos também a parte de Button Icons, tem também a parte de ícones que eu vou mostrar daqui a pouco.

**[06:04]** Os text fields, quando aparecer um helper embaixo do campo de texto, quando ele tiver um erro, text area, checkbox, campo de search, a parte onde vai ter ali a opção de privacidade, que você pode selecionar se o vídeo é não listado ou público, isso é inerente ao YouTube, indicadores de progresso, isso aqui eu pedi para ele fazer do zero. Depois eu pedi alguns ajustes. Enfim, eu tenho toda essa malha de componentes. Isso aqui é a minha biblioteca. Porque aí quando ele precisar consultar, está num frame separado. Poderia até estar lá na mesma página.

**[06:49]** Eu precisaria ter essa separação que eu fiz aqui. É mais uma organização. A questão é que um bom design vai ter essa biblioteca. Ele pode consultar. Na base, ver vários detalhes. E também eu fiz a parte de ícones. Na verdade, eu tinha pegado o design do Figma do Material UI, que é bem famoso com o pessoal do React, e fiz algumas modificações para ter alguns ícones. Então, os ícones também são componentes. Toda vez que você vê esse contorno púrpura, significa que ele é um componente. Então, também ele é reutilizado. Mas além disso, quando a gente vem aqui em componentes, vamos pegar aqui o botão, esse label que está aqui. Nas propriedades, nós vamos ver que o background dele não é uma hardcoded color, não é uma cor que está ali direta com hexadecimal.

**[07:54]** Ela é uma cor primary, então ela está ligada a uma variável. Aí se eu quiser mudar todo o padrão, eu mudo as variáveis. Então nós temos aqui a parte de variáveis com as cores. Eu tenho a cor por link, cor link dark, warning dark, success dark. Tem cores também no range, que vai de 0 a 900, na verdade vai de 0 a 1000, isso aqui é boa prática. Que são as cores que vão desde o mais claro até o mais escuro, porque a gente tem uma padronização nas cores.

**[08:42]** Fiquei usando pixels decimais aleatórios. Tem até uma forma de você fazer a criação disso. A IA já consegue fazer a criação também. Então, a maior parte são cores. Temos também quantos pixels para o radius que vai ser utilizado, os espaços com uma escala, 4, 8, 16, 20. Shadow, quando precisar ser utilizado. E aí é que nós estamos trabalhando com semântica, né? Tem o x, small, o small, o médio, o large, o x large, e por aí vai. Então tudo isso aqui são propriedades que são usadas nos componentes, ou ainda nós podemos usar como tema.

**[09:34]** Então aqui nós temos os primitivos, eu coloquei... para ficar bem claro esse conceito, são os valores mais básicos que nós vamos utilizar nos elementos e nos componentes, o elemento não precisa ser necessariamente um componente, mas quando eu preciso de fazer o tema light e dark, então eu posso criar, esses aqui são os dois modos, eu tenho aqui em cima... o Light e o Dark, eu crio um nome para ele, por exemplo, o Background. Eu não vou colocar um Background aqui. Poderia até colocar, se eu quisesse, um BG Dark e um BG White, mas apenas como um primitivo básico, ele não tem sentido de ser utilizado diretamente. Então, aí eu crio o Background, eu poderia reusar tudo o que está como primitivo.

**[10:35]** Então eu tenho a cor para o light e a cor para o dark, do background, do foreground, do card, do popover, enfim, de várias coisas. Então alguns primitivos vão ser usados direto porque eles podem ser o mesmo, por exemplo, no caso de radius, de espaço, nós não vamos diferenciar se o tema é light ou dark. Eu estou usando o espaço 1, que vai ser 4 pixels, então vai ser a mesma coisa para os dois. Agora, quando é caso de cor, não. Então, algumas coisas são usadas diretamente dos primitivos, outras são usadas dos temas. Então, nós vamos ver aqui, por exemplo, No caso do botão, que ele está usando esse Primary. Nós podemos achar onde Nós temos aqui o Primary.

**[11:30]** Aqui, está aqui o Primary. Quando é Light, ele vai usar este Color. Almoço Black porque ali na organização Das variáveis, nós podemos colocar esse Namespace, Essa categorização. Então, este Almoço Black 1000 e para o caso do Dark, o Neutro 100. Então, eu ligo ele no componente, não importando mais qual vai ser a cor. Isso já está definido lá na categorização dos temas. E também... Nós adicionamos um Primary for a Ground, então essa Fonte que está com preta é por causa disso aqui. Se eu quiser ir lá e mudar as duas cores, Eu já mudo todos os botões em todos os lugares.

**[12:21]** E vai acabar mudando também quando o tema for Light. Então, eu fui criando, pedindo para ele organizar isso aqui, reusar as coisas, Ir criando os primitivos, ir criando a separação dos temas. Às vezes, ele comete alguns erros até que tudo fique devidamente ajustado. Mas, para o caso, Quando nós temos aqui do texto, por exemplo, nesse caso do Label, na Typography, nós Podemos usar estilos, e esse é um conceito do Figma, Isso aqui acaba sendo a mão na roda, Porque no estilo do texto, eu posso criar estilo para qualquer coisa, Mas eu tenho um estilo que...

**[13:10]** Seleciona qual é a fonte, que é essa fonte Inter, com O peso da fonte, que é 400, isso aqui vem lá das variáveis, e O tamanho, que é 24. Isso aqui também está vindo de lá. Esse 24 aqui. E tem até a altura da linha, que também está vindo de lá. Então, eu posso agrupar várias informações no estilo e chego e reuso ele. Então, eu tenho aqui o estilo da... fonte Inter, Posso ter para várias fontes, eu tenho o Display 3036. Então, tem o peso da fonte, O size dela e o tamanho da linha.

**[14:03]** Isso aqui não é obrigatório, Estilos não é algo que a gente consegue capturar via Tool Call, mas... Normalmente, ele nem é capturado, Mas a questão é que eu organizo para que nós possamos ter os padrões, Porque eu posso colocar aqui que eu tenho o H1, tenho o H2, O H3, determinados tamanhos, quando eu vou usar a fonte para Caption, Quando é para Display, quando é para Parágrafo, qualquer coisa assim, Eu já faço ali o casamento de algumas propriedades e já vou fazendo o reuso. Então, aqui, nós já temos um pouco de noção de como que as coisas funcionam. Por exemplo, uma página como essa aqui, que é uma das páginas mais complexas, Ela está totalmente padronizada.

**[14:50]** Tudo usando componentes, Alguns elementos, necessariamente, não são componentes, mas vamos Colocar assim, 99% quando é necessário, acabam sendo componentes. Então eu gastei esses 13 milhões de tokens criando essas páginas e nem foi nada tão perfeito. Nós temos aqui melhorias que podem ser feitas. E eu vou falar dessas melhorias ao longo da implementação porque eu não quero mostrar também algo perfeito. A minha intenção toda nessa parte que nós estamos vendo no desenvolvimento não é já mostrar as coisas acontecendo de primeira, porque não é assim no dia a dia. Você vai ter sempre decisões a tomar, questões a serem ajustadas, intermediar algumas questões.

**[15:44]** no seu desenvolvimento, e aqui no front -end vai ser assim, porque nós temos um design que determina algumas funções e lá no front -end, que nós vamos ter o Next .js, vamos usar o Tailwind, que tem a sua fórmula de trabalhar e vão ter decisões, vão ter traduções que nós vamos ter que ensinar a IA para que ela não cometa os erros e que ela sempre use as coisas do Figma, mas que case com a tecnologia local. Então você vai ter que criar um mapa de tradução ou algumas instruções para que ela use as coisas de forma correta. Ah, mas aí eu tenho algumas questões no design, então nós vamos ter que ajustar isso no código. Eu quero mostrar o cenário do dia a dia para que você saiba lidar com isso independente de qual é a tecnologia que você vai utilizar, que não seja necessariamente o Tailwind.

---

← [Problemas na primeira versão do design](../m09-projeto-pratico-workflow-base-design/fc08-m09-a09-problemas-na-primeira-versao-do-design.md) · [Criando projeto Next.js](../m09-projeto-pratico-workflow-base-design/fc08-m09-a11-criando-projeto-next-js.md) →
