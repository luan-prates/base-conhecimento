---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Design system"
aula: 6
titulo: "Usando os servidores MCP do Figma"
duracao: "15:35"
status: transcrita
conteudo_id: 17924
video_id: "2a6bb5b4-c8aa-462e-81a1-c0dc666e52dc"
temas: []
---

# Usando os servidores MCP do Figma

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Design system](fc08-m09-projeto-pratico-workflow-base-design.md)

← [Configuração do MCP do Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a05-configuracao-do-mcp-do-figma.md) · [Dicas sobre uso de models e tokens com o MCP do Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a07-dicas-sobre-uso-de-models-e-tokens-com-o-mcp-do.md) →

## Resumo da plataforma

### Referência de elementos no Figma
A implementação guiada por MCP depende de uma referência inequívoca ao alvo no arquivo do Figma. Essa referência pode ser a página inteira, um frame específico ou qualquer subelemento, desde que o prompt informe o link ou o identificador correspondente. Quando o alvo é descrito apenas por nome ou contexto visual, o modelo precisa inferir qual nó usar, o que aumenta o número de tool calls e o consumo de tokens. Quanto mais direto for o apontamento para o elemento correto, maior tende a ser a assertividade da implementação.

### Estrutura da URL e uso do Node ID
A URL de um elemento no Figma carrega pelo menos três partes relevantes: o ID do documento, o nome exibido e o Node ID do elemento selecionado. O ID do documento permanece estável dentro do mesmo arquivo, enquanto o Node ID muda conforme a seleção de página, frame ou subelemento. Isso permite direcionar pedidos granulares, como implementar um botão dentro de um frame específico, sem obrigar o modelo a descobrir o alvo por contexto. Retomando a fundação já discutida, esse mapeamento pode ser externalizado em configuração para evitar repetir o ID do documento a cada prompt.

### Inferência versus custo operacional
Quando a URL não inclui o Node ID exato, o modelo precisa consultar o Figma para reconstruir o contexto do design antes de gerar código. Esse processo pode envolver leitura de variáveis, propriedades dos elementos e captura de screenshot, combinando dados estruturados com representação visual. O resultado ainda pode ser útil, mas o caminho até ele fica mais caro em tokens e mais sujeito a ambiguidades. Em fluxos repetitivos, reduzir inferência desnecessária melhora previsibilidade, velocidade e custo.

### Ferramentas usadas para extrair contexto do design
O MCP do Figma oferece múltiplas tools para chegar ao mesmo objetivo, e o modelo escolhe entre elas conforme a estratégia adotada. Em vez de usar apenas `get_design_context`, ele pode buscar propriedades do design, variáveis e screenshot em chamadas separadas, montando um contexto equivalente por composição. Essa flexibilidade é poderosa, mas torna importante entender o que cada chamada entrega, porque a qualidade da implementação depende da combinação entre estrutura semântica e imagem do layout. O screenshot ajuda a preservar fidelidade visual; as variáveis e propriedades ajudam a preservar intenção estrutural.

### Papel da skill `Implement Design`
A skill `Implement Design` funciona como uma instrução operacional de alto nível para orientar o modelo sobre como implementar um design com melhores práticas. Em vez de deixar a decisão totalmente aberta, a skill sugere uma sequência mais adequada de tools e critérios de tradução do layout para código. O efeito prático é semelhante ao da fundação de IA já estabelecida para código: a IA deixa de improvisar o processo inteiro e passa a seguir um guia. Isso tende a produzir HTML e CSS mais fiéis ao design original.

### Diferença prática entre usar ou não a skill
Sem a skill, o modelo ainda pode implementar o design, mas precisa decidir sozinho quais ferramentas consultar e em que ordem. Esse grau extra de liberdade aumenta a chance de omissões, interpretações erradas e perda de detalhes visuais. Com a skill ativa, o fluxo tende a incluir coleta mais completa de elementos e screenshot, o que melhora a tradução de ícones, espaçamentos e composição geral. A diferença não está apenas no resultado final, mas na qualidade do processo que leva até ele.

### Alternância entre servidor remoto e local
A forma de escrever o prompt permanece essencialmente a mesma ao alternar entre MCP remoto e MCP via plugin local; o que muda é o canal de comunicação com o Figma. No uso local, a interação ocorre dentro do ambiente do Figma Desktop, reduzindo latência e tornando o retorno mais rápido. No uso remoto, a comunicação externa pode introduzir atraso, embora o comportamento lógico do fluxo continue semelhante. A escolha entre os dois modos depende do trade-off já discutido entre conveniência operacional, velocidade e contexto disponível.

### Implementação orientada por endereço do frame
Pedidos como criar um componente, adicionar uma nova página ou inserir um botão no sidebar ficam mais confiáveis quando o prompt aponta para o endereço exato do frame de destino. No Figma remoto, a seleção do elemento já atualiza a URL com o Node ID correspondente, o que elimina a necessidade de ativar o Dev Mode apenas para copiar o link. Esse detalhe operacional simplifica o fluxo e reduz ambiguidade no prompt. A regra é simples: se o alvo está bem endereçado, o modelo gasta menos esforço para descobrir onde agir.

### Fundação de IA aplicada ao design system
Retomando a fundação de IA e as regras de design system já introduzidas, o MCP remoto permite transformar essas convenções em implementação concreta para HTML, CSS, React ou outro destino. O ganho não vem apenas de “gerar código”, mas de alinhar a geração ao arquivo de design, às variáveis e às regras operacionais definidas previamente. Sem essa fundação, cada pedido exige mais improviso do modelo. Com ela, o fluxo fica mais reproduzível e mais próximo de um pipeline de engenharia do que de uma tentativa isolada.

## Transcrição

**[00:00]** Nesta aula, nós vamos usar os dois servidores MCPs, o local e o remoto do Figma, para que nós já tenhamos o primeiro contato e vejamos como as coisas acontecem. Apesar de que nós já vimos como o remoto funciona, você coloca ali um prompt e as coisas já acontecem. Começando pelo remoto, porque na última aula nós tínhamos habilitado aqui nessa parte, inclusive se você quiser desabilitar... É só clicar aqui em desabilitar servidor MCP. Então, como ele já está conectado direto com esse palco aqui, o que nós precisamos fazer para implementar, porque ou eu faço alguma pergunta para avaliar alguma coisa aqui do meu design, ou eu faço a implementação no código.

**[00:54]** Eu não consigo fazer nenhuma mudança no design através do servidor MCP local. Nós precisamos informar para ele qual que é o ID desse palco que nós estamos. Na verdade, eu posso informar o ID do palco ou de qualquer elemento. Então, clicando fora, como eu estou aqui nessa página 1, que está mostrando aqui, página 1, aqui eu tenho a âncora, eu tenho o link que eu posso selecionar. Então, ao clicar aqui, ele mostra ali embaixo que foi... copiado para o ClipBoard. Então, eu posso colar o link, que é o mesmo link que você vai encontrar no remoto.

**[01:49]** Então, eu vou falar para ele que eu quero implementar o design da página. E aí que mora o pulo do gato, porque eu colocando o palco... Eu preciso falar para ele que vai ser esse nome. Obviamente, a IA vai conseguir... Aqui dá para selecionar... Na verdade, eu estou no Dev Mode, vou aqui para o Design. Eu posso selecionar esse nome e passar aqui como referência. Quero implementar o design desta página que está no link em questão. Na verdade, vamos colocar que é para implementar o design no HTML mais CSS.

**[02:51]** Da página, aí aqui. Só por formalidade, não custa nada. Outra maneira seria, enquanto ele está fazendo a implementação, é selecionar esse frame e também, aqui com o DevMode, pegar o link dele. Aqui seria muito mais assertivo, porque quando eu coloquei da forma que eu fiz, ele vai ter que encontrar qual é o ID desse frame lá no Figma. Se eu colocasse o endereço, vamos pegar aqui, na verdade eu copiei e depois acabou desfazendo, olha só o endereço como que vai ser.

**[03:41]** Então tem sempre o ID do seu documento, que é esse que está presente aqui, e depois, tem o nome dele e o nó correspondente, o Node ID. Toda vez que você clicar em qualquer elemento ou sub-elemento, Ele vai ter esse ID representado. Então, Se eu colocasse dessa forma, eu poderia simplificar esse pedido que eu fiz. Então, vejamos só. Ele vai buscar o design do Figma para entender a estrutura, como a URL não tem o Node ID. Então, ele fez aqui duas chamadas para o Figma.

**[04:31]** Essa aqui foi a primeira que foi feita. Ele quer pegar as definições das variáveis. E qual mais que ele acabou invocando? Aqui Ele só mostrou essa porque ele quer pegar aqui as propriedades. Então, Ele tem todo o contexto agora, mas ele fez mais uma chamada e acabou não demonstrando aqui. Ali, na verdade, fez duas. Ele estava mostrando duas. Esse get variable... Porque existem vários caminhos. Essas tools do Figma permitem que você faça as coisas de várias formas.

**[05:16]** Ele poderia ter usado aqui o get design context, que pegaria o contexto, mas ele preferiu pegar essa tool que devolve as propriedades do design, mas também ela te dá o screenshot. Nós conseguimos pegar a imagem. O Cloud Code recebeu essa imagem, passou lá para o Opus. O Opus, com as variáveis mais o screenshot, fez o design. Então, aonde que ele fez essa implementação aqui? Fez aqui. E já conseguimos ter o resultado. Vamos abrir. Vamos fazer aqui um Chrome, design, index.html.

**[06:05]** Na verdade, YouTube Channel, index.html. Aí a nova versão da nossa página. Na verdade, está um pouquinho diferente. Ele sumiu e entendeu algumas coisas. Então, esse entendimento aqui é o primeiro entendimento que você precisa ter, que você precisa referenciar as coisas. E claro que com a configuração da fundação de A, nós podemos falar para ele, para toda hora não ter que ficar colocando os IDs. Eu posso... colocar isso no meu CloudMD, falar o documento é exatamente com esse ID aqui, e aí você poderia passar apenas o ID do elemento, mas uma vez que você já passou o ID para ele, passando qual é o elemento, o nome dele, alguma referência, ele vai conseguir achar.

**[07:08]** O ponto é que se você passar mais diretamente, ele vai consumir menos tokens. Porque na hora que ele tiver que fazer inferência, ele vai lá e faz uma tool call para poder ver alguma coisa, depois faz outra, aí ele vai vendo quantas tool calls são necessárias até ele entender qual é o elemento correto de acordo com o prompt que foi lançado. Nós vamos criar um design não exatamente dessa forma, mas vai ser algo muito mais estruturado, aqui é apenas para a gente poder ter o gostinho de como as coisas funcionam, Esses são os macetes, porque se você não sabe trabalhar com esses detalhes, você não vai ter assertividade na hora que você vai trabalhar.

**[07:57]** Então, com esse servidor remoto, Nós faríamos todo o nosso processo de fundação de IA, Montaríamos aqui regras de design system e faríamos a nossa implementação, Seja lá para o React, seja para qualquer coisa que você queira. Agora... Se eu estou utilizando o servidor, vamos colocar aqui o servidor remoto, Vocês viram também que tudo é muito rápido, como eu já havia falado. Como está tudo local no próprio Figma Desktop, Então não tem o delay ou qualquer coisa que possa acontecer no Remote Server MCP do Figma.

**[08:45]** Então aqui, na verdade, eu não preciso desabilitar ele ali. Eu só preciso fazer uma barra MCP, chegar aqui e desabilitá-lo e habilitar o MCP via plugin. Pronto. Só por precaução, vou iniciar novamente. E aí nós podemos usar esse mesmo prompt, porque não tem diferença em relação à forma de trabalhar. Porque o endereço está apontando para o lugar correto do remoto. A questão aqui é o modo agora como eu estou me comunicando com o servidor MCP.

**[09:30]** Então, vamos matar esse design aqui e fazer o mesmo teste novamente para ver se não deu nenhum problema. E aqui nós já vimos uma questão que foi diferente em relação ao servidor local. Ele usou... a skill de implementar design, que vai dar uma habilidade maior, vai dar uma habilidade específica para o modelo saber implementar de uma forma ainda mais correta.

**[10:25]** E aí o ponto da skill, que ela pode ser chamada em qualquer momento. No local também ela poderia ser chamada e não foi. Lembre-se sempre daquela questão que... o modelo que decide quando ele vai chamar ou não. Mas nada impede que a gente coloque aqui o Implement Design, posso colocar aqui Figma, Implement Design, e aí coloco o meu prompt na frente também. Se eu quero criar o design com as melhores práticas, é recomendado que você use essa skill aqui. Nós vamos depois dar uma repassada nesse contexto. Vamos aguardar ele terminar aqui o processo e nós já vemos que é um pouquinho mais demorado, porque estamos nos comunicando fora.

**[11:15]** Mas aqui já foi diferente, porque a skill vai recomendar que ele use a outra ferramenta de pegar as informações do design. Então ele vai pegar ali os elementos, vai pegar mais detalhes. Dos elementos envolvidos da página, e depois ainda vai pegar o screenshot. Então ele vai conectar as duas coisas, e é passado lá para o modelo, Então o design vai ser gerado como ele já deve ter terminado aqui de gerar. Olha só a diferença. Porque se eu colocar só o Implement Design sem, Ou melhor, se eu colocar apenas implementar, É, implementar o design sem a skill, ou ele não chamar a skill, Pense que é o modelo que vai ter que se virar para poder fazer essa implementação.

**[12:10]** A mesma coisa acontece quando eu estou desenvolvendo código. Eu não tenho a fundação da IA aqui, nós já estamos trabalhando com essa fundação, Que é ter já uma skill que vai falar, olha, Quando você for fazer tais coisas, usa essas tools, depois faz outras coisas. Então, Eu tenho um guia que vai ensinar a IA como fazer as coisas. Aqui nós já vamos ter os assets, temos o HTML, Eu não sei mais o que ele vai acabar fazendo aqui, Mas acho que já está praticamente pronto. Posso até abrir já o resultado. Então aqui em Design, YouTube Full Cycle. Ele ainda está terminando, mas Aí já vai ser bem diferente do Que a gente teve antes. Vamos aguardar. Pronto, Ele terminou de fazer toda a implementação, Então vamos abrir aqui novamente, É só atualizar para que a gente veja o que foi implementado.

**[13:14]** Em relação ao anterior, na verdade eu apaguei, Então não dá para fazer uma comparação, Mas na verdade eu tinha aqui, vamos Colocar lado a lado. Até nesse aqui que foi feito, vamos comparar com O que tem aqui, parece que ele... Fez coisas erradas, mas olha só que o ícone fez, Na verdade, igualzinho como estava lá. Então, a tradução foi bem mais correta, uma vez utilizando essa skill. Então, com esse servidor MCP remoto, Nós podemos fazer aqui a criação de Um componente, De uma nova página.

**[14:14]** Basta que você forneça o ID correto. Utilizando o mesmo sistema. Ah, eu quero implementar um botão, você apenas... Ah, Eu quero colocar um botão no sidebar da Esquerda que fica ali nesse endereço desse frame aqui. Então você vai lá e copia o endereço do frame. Quando você está com o Figma Remoto, toda vez que você seleciona... o elemento, Aqui em cima você já tem o endereço, Não é necessário ativar aqui o Dev Mode para poder fazer a cópia. Selecionou, ou você coloca aqui essa parte da esquerda, Selecionou alguma coisa, aqui em cima o Node ID muda.

**[15:00]** Esse outro trecho daqui para trás sempre é o mesmo. Então você pode ir selecionando, às vezes, Eu quero implementar alguma coisa nesse palco, Então você seleciona aqui, eu quero agora adicionar mais uma linha nesse design. Você escolhe como você vai trabalhar. O quanto mais ele tiver que inferir, Vai acabar consumindo mais tokens. Então, assim, Nós fazemos a implementação do que nós queremos. A princípio, Mostrando de forma bem crua. Nós vamos estruturar isso ao longo das aulas.

---

← [Configuração do MCP do Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a05-configuracao-do-mcp-do-figma.md) · [Dicas sobre uso de models e tokens com o MCP do Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a07-dicas-sobre-uso-de-models-e-tokens-com-o-mcp-do.md) →
