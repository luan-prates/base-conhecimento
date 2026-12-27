---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Design system"
aula: 3
titulo: "Teste piloto no Figma"
duracao: "09:55"
status: transcrita
conteudo_id: 17921
video_id: "1217396d-63c7-49f3-b7f5-04568fe9847b"
temas: []
---

# Teste piloto no Figma

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Design system](fc08-m09-projeto-pratico-workflow-base-design.md)

← [Overview de ferramentas de design](../m09-projeto-pratico-workflow-base-design/fc08-m09-a02-overview-de-ferramentas-de-design.md) · [Plano do figma e limites do MCP](../m09-projeto-pratico-workflow-base-design/fc08-m09-a04-plano-do-figma-e-limites-do-mcp.md) →

## Resumo da plataforma

### Piloto de design iniciado por IA
Iniciar um design por agente de IA significa usar uma entrada textual, visual ou até código existente para produzir uma interface diretamente no Figma. Retomando a inversão de fluxo já discutida, o design deixa de ser apenas artefato manual e passa a ser também uma saída gerada a partir de instruções. O ponto central deste piloto é validar que um print de referência mais a URL de um arquivo do Figma já são suficientes para começar. Isso transforma o Figma em um ambiente manipulável por automação, não apenas por edição humana.

### Entrada mínima: prompt, imagem e arquivo de destino
O fluxo depende de três elementos: descrever o que deve ser criado, anexar a referência visual e informar qual arquivo do Figma será manipulado. Sem a URL do arquivo, o agente não sabe onde aplicar as operações. No exemplo, a imagem do canal do YouTube funciona como base visual para reconstruir a tela. Essa combinação reduz a necessidade de desenhar manualmente cada bloco antes de começar.

### Uso de MCP e skills para modificar o Figma
O agente não altera o Figma diretamente por “entendimento implícito”; ele precisa invocar ferramentas, como o servidor MCP e a skill responsável pelas operações no arquivo. Isso importa porque a geração depende de chamadas explícitas para inspecionar o documento, criar elementos e atualizar a estrutura visual. Quando o arquivo está vazio, o agente primeiro detecta esse estado e depois inicia a composição do layout do zero. A automação, portanto, é mediada por ferramentas operacionais, não apenas por geração textual.

### Criação com primitivas, variáveis e tokens
O ganho mais relevante não é apenas desenhar rápido, mas gerar a interface usando primitivas e variáveis alinhadas aos tokens. Como o capítulo já estabeleceu a importância da tokenização, o avanço aqui é ver esses tokens sendo usados na construção concreta do layout. Quando cores e propriedades ficam ligadas a variáveis, uma alteração centralizada se propaga por todo o design. Isso aproxima o design gerado da base que depois será traduzida para código.

### Qualidade do resultado e necessidade de revisão
A geração inicial pode acertar a estrutura geral e ainda falhar em detalhes como ícones, logos, banners ou fontes. Esse comportamento não invalida o fluxo; ele apenas mostra que o primeiro resultado é um rascunho operacional de alta velocidade, não um artefato final perfeito. Ajustes finos continuam necessários, principalmente em elementos visuais mais específicos. O valor está em sair de zero para um layout editável em minutos.

### Custo computacional e gestão de contexto
Esse tipo de operação consome tempo e tokens porque envolve múltiplas trocas de informação entre agente, histórico da sessão e ferramentas externas. Ao gerar uma tela inteira do zero, a janela de contexto cresce rapidamente, o que exige o mesmo cuidado já discutido para sessões longas com IA. Salvar, compactar e organizar o contexto deixa de ser detalhe e passa a ser parte do workflow. Escolher um modelo mais capaz também melhora a qualidade das inferências feitas durante a montagem do design.

### Geração de HTML e CSS a partir do design criado
Depois de construir a interface no Figma, o mesmo fluxo pode espelhar esse resultado em HTML e CSS. O agente reaproveita o contexto da sessão quando já possui as informações do design; se a sessão for limpa, ele precisa reler o arquivo por MCP para recuperar o estado visual. Esse detalhe mostra que o histórico local pode substituir temporariamente novas leituras externas. Na prática, design e implementação passam a operar como etapas contínuas do mesmo processo assistido por IA.

### Fidelidade visual e drifting entre design e código
Mesmo quando o HTML gerado parece idêntico ao design, diferenças sutis de tipografia, espaçamento ou comportamento visual ainda podem surgir. Esse drifting acontece porque a tradução entre design e código depende da qualidade da fundação do design system e da precisão dos ativos usados. Retomando os tokens já definidos anteriormente, quanto mais estruturada estiver essa base, menor tende a ser a divergência. A consistência não vem só da geração automática, mas da qualidade do sistema que orienta essa geração.

### Redefinição prática do papel do desenvolvedor
O desenvolvedor que entende os pilares de design system passa a conseguir produzir interfaces mesmo sem domínio profundo de ferramentas de desenho. Isso não elimina especialistas, mas amplia a capacidade de execução de quem já trabalha com front-end e agentes de IA. O ganho profissional está em atravessar fronteiras antes separadas entre design e implementação. Em vez de apenas codificar a interface, esse perfil consegue iniciar, revisar e traduzir o design dentro do mesmo fluxo de trabalho.

## Transcrição

**[00:00]** Nesta aula nós vamos fazer um piloto, um Hello World, para essa terceira era que nós já conversamos de iniciar o design através do agente de IA. Nós vamos usar o Figma, mas aqui não é o momento para que a gente possa configurar MCP ou fazer nada do tipo, então nós vamos focar apenas no exemplo em si. Então vai ter um momento que nós vamos configurar tudo bonitinho, vou passar as informações. sobre o Figma. Inclusive eu já tenho aqui o meu servidor totalmente configurado, está aqui através do plugin do Figma. Então a questão é que nós podemos iniciar o design com texto, com prints, com o código que eu tenho, às vezes eu já tenho os componentes ali de React, tenho HTML, então eu posso iniciar através de um código.

**[00:53]** Basta colocar o que eu quero, mais uma... URL do Figma e ele já vai fazer a criação desse design pra mim. Então eu vou colocar assim, que eu quero criar um design do YouTube no Figma utilizando esta imagem que eu vou anexar. Então eu tenho essa imagem que eu tirei lá do canal FullCycle lá do YouTube, tem ali os vídeos, enfim, tem todos os elementos do painel de um canal. Então eu vou puxar essa imagem aqui para o meu Cloud Code e ela já vai ficar anexada. Aqui eu já poderia dar um Enter, mas é necessário saber qual é o arquivo de design que nós vamos manipular.

**[01:46]** Então eu vou chegar aqui no Figma, eu vou criar um novo design e vou chamá-lo de YouTube Test. Então tem o palco, tudo bonitinho, meu servidor MCP já está apontado aqui para a minha conta. Então eu pego essa URL que está aqui em cima e colo para cá. Aí eu vou adicionar aqui, use esta URL. Pronto. Vamos dar um Enter, mas antes disso, até de recomendação, sempre utilize o modelo mais poderoso para esse caso, porque vai ser um modelo que vai ter que fazer várias inferências, então quanto melhor o modelo, melhor vai ser o resultado. Pronto.

**[02:44]** Como eu já tenho o plugin do Figma, não tem apenas o servidor MCP, como tem skills também. Então tem skills, nós vamos ver isso depois, a skill de gerar, design, de fazer aqui o Figma Use, que é a ferramenta que vai fazer as modificações no Figma. Então ele já acionou isso logo de cara, porque ele não sabe fazer as coisas no Figma. Então pelo menos o Opus foi... modesto em entender que ele precisa chamar a skill. Então, ele vai criar esse design lá, primeiro ele vai inspecionar o arquivo, ele vai ver que não tem nada lá, que está vazio. Eu deixei a ferramenta rodando um tempo, porque demora um pouco para poder criar todo esse processo, todas as ferramentas vão demorar, vai demorar de 10 minutos para sim. Ele identificou que o arquivo está vazio.

**[03:35]** Então ele disse que vai criar do zero com as primitivas. Ou seja, com os tokens, e isso aqui que é o que vale ouro, Porque a gente tem essa tradução correta para o nosso código, Criou as variáveis, depois Ele acabou criando o header, e ele criou a listinha de tarefas, Ele já está finalizando, rodando aqui há 6 minutos, e consome token, Essa aqui é outra questão também, porque o MCP, Essas trocas de informações aqui são... Muitas informações que estão sendo traduzidas e manipuladas. Olha só como está ficando o nosso design. Nós vemos aqui que ele não conseguiu fazer a Menu lateral de forma correta na questão dos ícones, Mas conseguiríamos facilmente fazer esses ajustes.

**[04:28]** O logo aqui da Full Cycle e o banner ficaram um pouco diferentes, Mas, poxa, com Um prompt apenas, eu criei um design em alguns minutos, algo que demoraria... Às vezes um dia inteiro para fazer algo desse tipo. É trabalhoso. E ainda mais porque ele cria com as variáveis. Nós Temos aqui as variáveis do modo dark ligado com os Elementos. Então significa que se eu quiser mudar alguma coisa, Eu mudo uma variável e afeta todo o meu design. Ele está terminando de criar a parte aqui dos vídeos. Falta esse Vídeo cards e fazer... Um review depois no design.

**[05:20]** Então nós podemos abrir várias sessões, Pedir para ele fazer várias coisas e assim vai. Você pode, como um leigo, ir digitando o que você quiser e vai fazendo as correções. Encheu a janela de contexto, Aqui nós já estamos utilizando 10%, então utiliza bastante tokens, No caso também estou criando uma tela do zero, você simplesmente... Salva, compacta, Aquelas mesmas dicas que nós já conversamos Sobre bom uso das sessões com inteligência artificial. Então agora ele está aqui no final. Eu vou fazer o review. Talvez ele conserte mais alguma coisa. Então ele criou aqui o header, o sidebar, o banner, a informação do canal, Abas, vídeos. Então está aqui o nosso design sem nenhum esforço.

**[06:12]** Então é assim agora que as coisas já estão se movendo nessa área de front-end. E vamos terminar o nosso exemplo. Nós podemos gerar um HTML e CSS espelhando aquilo que aconteceu. Então basta que eu coloque aqui um... eu quero implementar o Design recém-construído, Criando um arquivo HTML com O CSS já embutido. Depois nós vamos... Fazer todo o processo de forma mais estruturada. Então somente isso aqui já vai fazer com que ele pegue todos os elementos, Mas a questão é entender o processo.

**[07:00]** Você vai ver que ele vai invocar de novo operações De MCP toda vez que ele faz aqui esse Figma, Ele está invocando essas operações. Então ele vai usar aqui SVG para as imagens, vai criar tudo num arquivo só. Vamos ver como que ele vai fazer essa criação. Ele vai ter que ler. Nós escrevemos do Figma, agora vai ter que ser de leitura. Inclusive, até colocando aqui uma inspeção melhor, ele não vai mostrar aqui com detalhes as chamadas de MCP que ele fez, não. Mas tem como verificar, fazer uma inspeção mais detalhada. Então, aqui ele vai analisar algumas coisas.

**[07:48]** Vamos ver o que ele vai invocar. Ele não invocou nenhum MCP porque ele já tinha as informações de design no histórico. Se eu limpasse aqui a sessão e pedisse para ele criar o HTML, aí sim ele não tinha informação ali na sessão, ele teria que fazer a chamada do MCP. Então ele criou aqui o YouTube .moc .html com as informações e eu já abri aqui no Chrome, que é o Chrome que roda dentro do WCL. Olha só como que ficou. Inclusive já... Com os rovers, quando eu passo o mouse, isso me entendeu algumas coisas. Talvez isso já esteja ali no design, porque o Figma também, você consegue adicionar esses comportamentos, o link, tudo bonitinho. Enfim, ficou idêntico.

**[08:37]** Mas mesmo assim, nós podemos olhar, por exemplo, a fonte do Full Cycle, veja que essa fonte aqui está mais... comprimida do que essa, então tem uma fonte diferente, nós temos certo drifting nesse design, por isso que é importante criar a fundação também do design system no nosso projeto para que o agente de codificação consiga fazer a tradução de forma correta. Mas voltando àquele ponto que nós estávamos falando sobre a redefinição do profissional desenvolvedor, é isso aqui. Você que antes não dominava Figma, que não dominava nenhuma dessas ferramentas, agora você consegue fazer um Design System. Então, se você souber os pilares de Design System, mesmo sem ser especialista em ferramentas de desenho, você agora vai conseguir fazer uma coisa que você não conseguia fazer antes, vai entregar mais valor para a empresa e vai ser muito mais valorizado.

**[09:41]** Então, a nossa dinâmica agora é também... não só desenvolver o código virou comodidade que você desenvolve utilizando agentes de IA, mas é fazer o design também utilizando agentes de IA.

---

← [Overview de ferramentas de design](../m09-projeto-pratico-workflow-base-design/fc08-m09-a02-overview-de-ferramentas-de-design.md) · [Plano do figma e limites do MCP](../m09-projeto-pratico-workflow-base-design/fc08-m09-a04-plano-do-figma-e-limites-do-mcp.md) →
