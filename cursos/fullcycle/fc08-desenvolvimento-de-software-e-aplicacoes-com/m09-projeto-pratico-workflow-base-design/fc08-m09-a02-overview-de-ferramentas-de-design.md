---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Design system"
aula: 2
titulo: "Overview de ferramentas de design"
duracao: "12:57"
status: transcrita
conteudo_id: 17920
video_id: "65c337e0-16c4-4e7a-905e-16f6f264bac3"
temas: []
---

# Overview de ferramentas de design

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Design system](fc08-m09-projeto-pratico-workflow-base-design.md)

← [Front-end na era da IA](../m09-projeto-pratico-workflow-base-design/fc08-m09-a01-front-end-na-era-da-ia.md) · [Teste piloto no Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a03-teste-piloto-no-figma.md) →

## Resumo da plataforma

### Interoperabilidade e mudança de paradigma
Ferramentas de design integradas com IA caminham para um cenário em que o agente deixa de ser um recurso auxiliar e passa a operar como elemento central do fluxo. Isso importa porque reduz a dependência da interface manual e amplia a capacidade de criar, editar e migrar designs por instruções em linguagem natural. Nesse contexto, trocar de ferramenta tende a ficar menos custoso, já que o agente pode interpretar estruturas diferentes e transferir o trabalho entre plataformas. A escolha da ferramenta, portanto, deixa de ser um bloqueio permanente e passa a ser uma decisão mais tática.

### Ferramentas tradicionais versus IA Native
Há duas categorias principais nesse ecossistema. As ferramentas tradicionais já existiam antes da IA e incorporaram recursos inteligentes depois, como Figma e Sketch. As ferramentas IA Native foram concebidas com a IA no centro da experiência, priorizando prompts, chat e automação como interface principal. Essa distinção afeta diretamente o fluxo de trabalho, o nível de dependência de MCP e a forma como o design se conecta ao código.

### Figma como ferramenta tradicional com integração profunda
O Figma mantém o fluxo clássico de edição visual, mas adiciona integração com agentes por meio de MCP. Isso permite gerar elementos a partir de texto, print ou HTML, usando a infraestrutura da própria plataforma para materializar o design. O ganho está em combinar edição manual madura com automação orientada por IA, sem abandonar uma ferramenta já consolidada no mercado. Retomando o cenário do StreamTube, essa combinação é útil quando o design precisa começar rapidamente e depois evoluir com ajustes finos.

### Figma Make e geração conversacional de protótipos
O Figma Make adiciona uma camada conversacional dentro da própria plataforma. Em vez de depender de uma ferramenta externa, você descreve o que quer criar, recebe um protótipo inicial e depois continua refinando o resultado no ambiente de design. Esse fluxo encurta a distância entre ideação e prototipação, porque o primeiro rascunho já nasce integrado ao workspace principal. A exportação para edição posterior preserva a flexibilidade do processo.

### Sketch e integração centrada em MCP
O Sketch segue uma direção diferente: não oferece uma experiência interna equivalente ao Make e concentra a automação na comunicação via MCP. Isso significa que o agente opera a partir de ferramentas externas, como Claude Code ou GitHub Copilot, que passam a controlar ou consultar o ambiente de design. A vantagem é manter um fluxo mais modular, em que a inteligência fica desacoplada da interface principal. A contrapartida é depender mais explicitamente da configuração do protocolo e do ecossistema externo.

### MCP como camada de comunicação
O MCP funciona como o ponto de integração entre a ferramenta de design e o agente de IA. Ele permite tanto enviar comandos de criação e modificação quanto capturar informações do ambiente para uso em automações. Quando uma plataforma adota MCP, ela se torna mais acessível a diferentes agentes e clientes, o que favorece interoperabilidade e experimentação. Por isso, a presença ou ausência desse protocolo muda bastante o potencial de integração da ferramenta.

### Custos e restrições de acesso
Mesmo quando existe uso gratuito, o acesso real aos fluxos com IA e MCP costuma depender de plano pago. Essa limitação aparece em ferramentas tradicionais e também em parte das opções IA Native. O impacto prático é que a avaliação da ferramenta não deve considerar apenas a interface ou a qualidade do design gerado, mas também o custo para habilitar o fluxo completo de automação. Em ambientes profissionais, esse detalhe influencia diretamente a adoção.

### Paper Design e foco em web
O Paper Design é uma ferramenta IA Native em que a interação acontece essencialmente via MCP, sem um chat embutido como interface principal. O fluxo passa pela instalação de um app desktop e pela configuração de um servidor local, que expõe a ferramenta ao agente. O ponto mais relevante é o viés para web: a geração parece se apoiar mais diretamente em HTML e CSS do que em uma linguagem de design isolada. Isso aproxima o design da implementação e pode reduzir atrito no handoff para código.

### PencilDev e chat acoplado ao fluxo técnico
O PencilDev segue um modelo semelhante ao do Paper no uso de MCP, mas adiciona um chat lateral integrado ao ambiente. Esse chat pode operar com modelos da OpenAI ou da Anthropic, aproveitando assinaturas já usadas no desenvolvimento, como Codex ou Claude Code. O resultado é um fluxo híbrido: o design é guiado por conversa, mas continua conectado ao pipeline técnico por MCP. Para quem já trabalha com agentes no dia a dia, essa integração reduz troca de contexto.

### Google Stitch como ponto de entrada para ideação
O Google Stitch funciona bem como ferramenta de partida para criar um design a partir de prompt, com escolha de contexto como web ou app e uso dos modelos do Google. Um diferencial importante é a exportação para o Figma, que permite iniciar em um ambiente mais generativo e depois continuar em uma ferramenta tradicional. Essa combinação é útil quando a prioridade é velocidade na fase inicial, sem abrir mão de refinamento posterior. A aquisição pelo Google sugere evolução rápida da plataforma.

### Claude Design e integração fechada no ecossistema Anthropic
O Claude Design cria telas, apresentações e outros artefatos visuais com uma interface baseada em painel e chat, mas não expõe um servidor MCP. Em vez de interoperabilidade ampla, ele privilegia um handoff conectado ao Claude Code e ao ecossistema da Anthropic. Na prática, a automação continua existindo, porém por conexão direta com a estrutura da própria plataforma, e não por um protocolo mais aberto. Isso simplifica o uso para quem já está nesse ecossistema, mas reduz portabilidade.

### Magic Patterns e fidelidade entre design e código
O Magic Patterns se destaca pela fidelidade do resultado, especialmente na transição entre design gerado e implementação em código. Esse ponto é relevante porque muitos fluxos com IA sofrem com drift: o layout parece correto no design, mas exige várias rodadas de ajuste quando vira interface real. A ferramenta também já considera responsividade com mais consistência do que várias alternativas. Quando o objetivo é reduzir retrabalho no handoff, essa característica pesa bastante.

### Critério prático de avaliação
A melhor forma de avaliar essas ferramentas é testar o uso gratuito disponível, mesmo que parcial, e observar como cada uma se comporta no fluxo real. O critério central não é apenas a qualidade visual, mas a combinação entre integração com IA, suporte a MCP, facilidade de handoff, custo e aderência ao tipo de produto que será construído. Ferramentas mais voltadas para web tendem a facilitar a aproximação com o código. Em um cenário que muda rápido, entender as diferenças entre elas vale mais do que se prender a uma única plataforma.

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre ferramentas para criar design que se integram com inteligência artificial. Nós temos hoje uma vasta variedade dessas ferramentas, tem para tudo que é gosto, vários preços diferentes. A questão é que nós temos que entender que todas essas ferramentas listadas aqui, principalmente, elas vão entrar naquela terceira era, ou seja, nós vamos conseguir... ter o agente de IA sendo um cidadão de primeira classe. Porque às vezes você pode ter uma ferramenta de IA que ainda não permite que o agente faça tudo, manipule o design de forma completa. Nós devemos sempre ficar de olho nas ferramentas que mais se destacam, porque esse movimento de design vai mudar muito com o passar do tempo.

**[00:57]** Pode ser que daqui a pouco nós tenhamos... um padrão que todo mundo vai seguir, porque vai ter muita intercambiação desses designs. Pensa que eu posso ter algo no Figma e daqui a pouco eu vejo que uma outra ferramenta vale a pena, nós conseguimos fazer uma transferência do Figma para essa outra sem permissão nenhuma do Figma, porque o agente de IA vai conseguir entender a outra ferramenta, então ele vai e transfere as coisas. Então, mudar de ferramenta não vai ser mais um problema. Por isso que nós não devemos ficar totalmente presos a elas, mas devemos entender o que cada uma dessas ferramentas fazem. Eu listei dois tipos de categorias dessas ferramentas, que são as ferramentas tradicionais, que são ferramentas que já existiam antes da IA para fazer design, e quando chegou a IA, ela foi e fez a integração, como é o caso do Figma, o caso do Sketch, que são duas ferramentas muito conhecidas no mercado, usada por grandes empresas. Mas aí surgiu ferramentas de design IA Native, em que IA é o centro da ferramenta. Todas essas ferramentas aqui abaixo, você vai conseguir fazer tudo através de um chat, ela vai...

**[02:15]** te ajudar de alguma forma a criar tudo sem ter que ficar fazendo movimentos ali nas ferramentas, na paleta de ferramentas para desenhar as coisas. A IA é o centro da atenção, ela te dá uma série de prompts, você vai conseguir fazer tudo com a ajuda de IA, como é o caso do Paper Design, Pencil Dev, Google Stitch, que é uma aquisição recente do Google, ela... comprou essa ferramenta e acabou renomeando ela para Google Stitch, o Cloud Design, que é a ferramenta da Anthropic, que foi lançada também recentemente, Magic Patterns e mais uma série de outras ferramentas. Vamos fazer um overview rápido sobre essas ferramentas, começando pelo Figma, que inclusive vai ser a ferramenta que nós vamos utilizar para fazer o design do nosso StreamTube.

**[03:08]** Figma é uma das ferramentas mais conhecidas do mercado, usada por grandes empresas. Então, nós continuamos com o básico do Figma, de conseguir fazer o design conforme nós queremos. E o que aconteceu foi a integração com inteligência artificial. Então, tendo um painel como esse aqui que eu posso desenhar, usando o protocolo MCP, nós podemos, através dos agentes de IA, pedir para criar qualquer coisa. Usando print, usando texto, usando HTML. E aí nós temos aqui tudo o que é criado de forma automática, usando aqui a parte do código do Figma. Agora ficou aqui verdinho, mas a ferramenta não se limitou apenas a isso.

**[03:58]** Ela criou também o Figma Make, que permite que você, através... aqui do próprio Figma, sem que você tenha que usar uma ferramenta adicional, você pode pedir para fazer um protótipo, iniciar um design, por exemplo, quero criar um YouTube. Ao dar um Enter, vai mostrar esse chat em que você pode ir fazendo a sua interação, o design é mostrado aqui, e aí depois você exporta ali para a parte de design e continua fazendo as suas modificações ou continua interagindo aqui com ele. É uma ferramenta tradicional que fez esse tipo de integração. Aqui ele vai continuar fazendo o design, etc. Por enquanto, eu não vou mostrar nada de configurações, depois nós vamos ver isso com calma. O Sketch, que é um concorrente direto, não tem uma ferramenta como o Make, que você pode fazer dentro da própria plataforma.

**[04:55]** Então, você faz tudo via MCP. Tudo que a gente vai ver aqui, o MCP... é o centro da comunicação, permitindo que a sua ferramenta de IA faça qualquer coisa ou capture as informações de lá. Então, o Sketch também é uma opção interessante, mas não está se preocupando em dar uma integração desse tipo. Se você quer criar o seu design, usa o seu Cloud Code, o GitHub CodePilot integrado comigo. Sobre custos, tanto o Figma quanto o Sketch e até outras ferramentas que nós vamos falar aqui depois, vão exigir que você tenha um plano pago. Essa é a dor que nós temos ao lidar com tanto IA quanto com essas ferramentas.

**[05:43]** Para que você possa usar o MCP, que tem o uso gratuito do Figma, tem o uso gratuito também do Sketch, mas elas vão exigir que você tenha um plano pago. Depois com o Figma eu vou falar... o que é necessário ter para que você possa usufruir dessa integração com IA. Vamos agora para as ferramentas IA Native, começando pelo Paper Design, que é essa ferramenta aqui. Você pode utilizá-la de forma gratuita, mas aí ela vai ter uma limitação, se você quer de fato usar MCP, fazer as criações utilizando IA, é necessário que você adquira pelo menos o primeiro plano. Pago deles. Mas o Paper Design, sendo essa ferramenta aí a nativa, ela não vai disponibilizar nenhum chat aqui ou nada desse tipo.

**[06:37]** Você faz a integração, tudo via MCP. Você instala esse app Desktop, que é a mesma coisa ali do web, e seguindo ali a documentação, tem o endereço local, que ele roda em localhost, o servidor do MCP. Fazendo a configuração com qualquer uma das ferramentas que você tenha, Gemini CLI, Copilot, Cloud Code, enfim. E aí você consegue ir pedindo via prompt as mudanças. E aí depois você pode fazer as correções manuais se você quiser, mas o legal de uma ferramenta como essa é que ela tem um enfoque mais voltado para a web em si, então essas ferramentas tendem às vezes até... ter por debaixo dos panos o HTML e não uma outra linguagem de design, o HTML e CSS.

**[07:29]** No caso do Paper, quando nós fazemos as interações através da ferramenta de IA, ele mostra que um load vai mostrando os elementos sendo criados, é bem interessante, então essa ferramenta aqui tem sido utilizada também por muita gente. Uma outra ferramenta desse mesmo modelo é o PencilDev, como eu estou aqui. Ela nem dá... Nada para você poder fazer mudanças ou criar o seu design na própria web. Você é obrigado a trabalhar. Tem extensão para ideias, mas tem aqui o app desktop. Então, no mesmo modelo, você pode fazer integração com o MCP e usar o seu agente de IA para realizar o seu design. Mas ele traz um chat ao lado que você pode usar tanto os modelos da OpenAI quanto da Anthropic, que você pode usar. A sua inscrição com o Codex ou com o Cloud Code.

**[08:25]** Isso já fica habilitado aqui. Se você tem tudo instalado bonitinho, você pode usar, fazer o seu design aqui de dentro e usar o MCP para poder fazer a integração no seu código. Por enquanto, essa ferramenta tem sido gratuita. Eu acredito que eles vão criar, eles estão experimentando a versão inicial. Mas depois provavelmente deve ter alguma cobrança. Então você vai pagar apenas a sua inscrição que você já usa para o seu desenvolvimento padrão. Tem o Google Stitch, que é por enquanto uma ferramenta gratuita também, que usa os modelos do Google.

**[09:12]** Você pode colocar aqui, só acessar esse endereço que está aqui em cima, eu quero criar um YouTube. Você pode selecionar se é para web, se é um app, escolher os modelos. E aí ele vai começar a fazer aqui a montagem e você pode fazer as suas edições também. Ele permite que você faça um export lá para o Figma, então tem muita gente que tem utilizado o Stitch para iniciar um design. E aí quando você fica satisfeito, vai lá e exporta aqui para o design do Figma. Então também é uma opção interessante e a Google adquiriu a empresa. que tinha essa ferramenta do Stitch, então provavelmente ela vai crescer e melhorar bastante, é algo que você deve ficar de olho, pode ser interessante para fazer o design.

**[10:06]** A Anthropic lançou a ferramenta dela também de design, chamada de Cloud Design, é só acessar o cloud.ai.design, é uma ferramenta focada não somente para criar as telas, mas você pode criar a apresentação e outras coisas também. Então aqui nós temos um painel, E do lado um chat que você vai fazendo as suas coisas e vai mudando o seu design. E não tem um servidor MCP, essa é a diferença dela para as outras. Por enquanto não é uma ferramenta que preze pela interoperabilidade, você consegue fazer o handoff apenas com o Cloud Code, então está tudo conectado com as ferramentas da Antropi, você pode pegar esse endereço aqui, passar ali no seu chat fora desse que já está aqui.

**[10:53]** E fazer as suas interações. Abre o Cloud Code, sei lá, dentro de onde você quiser, com esse link, e ele faz as mudanças como se fosse em um MCP. Ele faz a conexão direta utilizando a própria estrutura dele. E tem também o Magic Patterns, que é uma ferramenta que tem se destacado pela fidelidade do design. Então, muita gente tem falado que... não tem tido fricções ou drifts que acontecem quando você cria ali o seu design, mas aí você vai transportar por código, às vezes as coisas têm que ter algumas rodadas de ajustes, então também é uma ferramenta interessante. É a mesma ideia, você vai criar o seu design aqui a partir do prompt, e veja só, nós temos aqui algo que está idêntico, né? Está idêntico, ele já...

**[11:52]** Tem aqui a ideia de responsividade, enfim. Nem todas as outras ferramentas já têm esse pensamento para já criar um design responsivo logo de cara. E é o que eu tinha falado desse novo paradigma. Essas ferramentas como o Pencil, como o Paper, elas estão pensando mais no estilo de usar a própria web. para fazer o design do que criar uma linguagem nova. Então, também torna essa integração com o código mais fácil. Então, essa visão aqui nos dá um leque de opções que nós podemos utilizar. Eu sugiro que você faça um teste nessas ferramentas, elas vão ter, de certa forma, o uso gratuito. É importante para que você sinta, veja como que as coisas estão sendo feitas, exercite também as configurações.

**[12:47]** de MCP e tudo mais. Então aqui nós fechamos essa visão geral sobre as ferramentas para fazer designs que se integram com a IA.

---

← [Front-end na era da IA](../m09-projeto-pratico-workflow-base-design/fc08-m09-a01-front-end-na-era-da-ia.md) · [Teste piloto no Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a03-teste-piloto-no-figma.md) →
