---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Design system"
aula: 8
titulo: "Processo de iniciar um design system"
duracao: "07:47"
status: transcrita
conteudo_id: 17926
video_id: "241422e8-6319-434d-b1f1-88b59603a69f"
temas: []
---

# Processo de iniciar um design system

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Design system](fc08-m09-projeto-pratico-workflow-base-design.md)

← [Dicas sobre uso de models e tokens com o MCP do Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a07-dicas-sobre-uso-de-models-e-tokens-com-o-mcp-do.md) · [Problemas na primeira versão do design](../m09-projeto-pratico-workflow-base-design/fc08-m09-a09-problemas-na-primeira-versao-do-design.md) →

## Resumo da plataforma

### Escolha da ferramenta para iniciar o design
Quando não existe nenhuma tela pronta, um agente de IA voltado para código nem sempre é a melhor ferramenta para iniciar a prototipação. Retomando o cenário em que a IA já consegue reproduzir interfaces a partir de prints, o problema agora não é só gerar algo parecido, mas obter uma base visual mais consistente e produtiva para evoluir. Ferramentas especializadas em UI tendem a responder melhor nessa etapa porque foram otimizadas para compor layouts, hierarquia visual e estrutura de telas antes da implementação.

### Geração inicial a partir de referências visuais
Um fluxo eficiente de partida consiste em capturar prints da interface de referência e enviar essas imagens gradualmente para uma ferramenta de geração de design. Em vez de tentar descrever tudo apenas por prompt, cada print adiciona contexto visual concreto, e a ferramenta passa a se apoiar no que já foi gerado para manter continuidade entre as telas. Isso reduz a ambiguidade da geração e acelera a criação de uma primeira versão utilizável.

### UX Pilot como ferramenta de arranque
O UX Pilot entra como uma camada de prototipação inicial, não como substituto do Figma. Ele recebe prompt, imagens, PDF e outras referências, e usa esse conjunto para produzir uma proposta visual já estruturada. O ganho prático está em sair do zero com mais velocidade: em vez de montar cada tela manualmente, você obtém uma base que depois pode ser refinada e transferida para o ambiente principal de design.

### Iteração por versões
A geração de telas com IA funciona melhor como processo iterativo do que como tentativa única. Uma mesma página pode ter várias versões até atingir um resultado aceitável, e isso é esperado porque a IA também infere elementos que não foram explicitamente pedidos. Esse comportamento é útil para explorar alternativas, mas exige revisão constante para separar o que realmente melhora a interface do que apenas parece plausível.

### Acoplamento inicial com design system
Mesmo em uma fase ainda exploratória, já vale conectar elementos a propriedades reutilizáveis de design system. Se a cor de um botão estiver ligada a uma propriedade central, uma alteração única se propaga para todos os botões relacionados. Esse passo começa a transformar um conjunto de telas soltas em uma base mais coerente e prepara o terreno para a padronização que virá depois.

### Exportação e integração com o Figma
Depois que a versão inicial atinge um nível satisfatório, o próximo passo é exportar para o Figma. No caso do UX Pilot, essa passagem acontece por plugin, que funciona como elo de integração entre a ferramenta de geração e o arquivo de design. A integração permite importar páginas, reutilizar componentes existentes e pedir a criação de telas faltantes dentro do próprio fluxo do Figma.

### Uso de componentes existentes no fluxo de importação
Quando o plugin oferece a opção de usar componentes já presentes no arquivo, a geração deixa de ser apenas visual e começa a respeitar a estrutura do projeto. Isso aproxima a prototipação da futura implementação, porque as novas páginas passam a nascer com mais aderência ao vocabulário visual já estabelecido. Quanto mais cedo essa conexão acontece, menor tende a ser o retrabalho de reorganização posterior.

### Alternativas de mercado para a mesma etapa
UX Pilot é apenas uma opção para iniciar esse processo. Figma Make, Google Stitch e Magic Patterns cumprem papel semelhante: receber referências, gerar propostas visuais e acelerar a saída do estado de tela em branco. A escolha da ferramenta depende menos de fidelidade absoluta e mais de qual delas produz um ponto de partida melhor para o seu fluxo.

### Diferença entre iniciar do zero e evoluir um design existente
Quando já existe um design no Figma, o foco muda: a prioridade deixa de ser gerar telas iniciais e passa a ser padronizar, corrigir e extrair o que precisa ir para o código. No início do projeto, porém, o risco maior é gastar muitas interações sem convergir para um resultado bom. Por isso, usar ferramentas diferentes para etapas diferentes não é desvio de processo; é uma forma de reduzir atrito e aumentar a qualidade da base visual.

### Protótipo rápido não substitui estrutura
Gerar várias telas em poucas horas é valioso, mas velocidade não elimina a necessidade de padrões. Retomando a preocupação com fidelidade entre design e implementação, uma primeira versão ainda pode carecer de consistência suficiente para ser traduzida diretamente para o projeto. O protótipo acelera o começo; a estruturação do design system é o que permite transformar esse começo em produto implementável.

## Transcrição

**[00:00]** Nesta aula, nós vamos falar sobre o início da prototipação de um design. Quando nós queremos fazer telas, não temos nada, podemos usar o nosso agente de IA, como nós já vimos aqui na terceira era, mas talvez usar esse agente de IA mais voltado para codificação não seja a melhor opção. Nós vimos ali naquele exemplo do Cloud Code Config, nós passamos um print... do YouTube, ele conseguiu fazer quase tudo idêntico, mas com várias questões, vários problemas a serem ajustados. E às vezes, dependendo do nível de complexidade do que tem ali na tela, usar uma ferramenta como essa que nós estamos acostumados, pode ser que não seja tão produtivo assim.

**[00:49]** Então, quando a gente começa com esse agente de IA, não precisa ser necessariamente este agente que nós utilizamos para desenvolver. Pode ser outra ferramenta de IA qualquer. Para esse StreamTube, eu abri o YouTube no browser e fui tirando prints, como tem a parte aqui do canal, do início, onde aparecem os vídeos. Enfim, fui tirando esses prints e usei uma ferramenta... para que ele gerasse essa primeira versão para mim, que é essa ferramenta que está aqui, UX Pilot. É uma ferramenta que eu já tenho usado faz um tempo. Ela é nova, mas ela já tem quase dois anos. Da data que eu estou gravando aqui o vídeo, ela já tem quase dois anos e muita gente tem utilizado essa ferramenta.

**[01:41]** Ela não é concorrente do Figma, não é concorrente desses outros. A ideia dela é dar esse stat. Pode passar um prompt qualquer, passar com print, passar com outras referências, e ela tem uma inteligência especialista para criar esse design. Se você passar até, assim, crie para mim aqui um YouTube, ele vai fazer algo bem bacana, porque aí nós já temos um design inicial mais estruturado, e aí eu posso fazer a transferência para o Figma. Então, aqui está a parte inicial do que eu desenvolvi. Do lado esquerdo tem a parte do prompt, aí você pode adicionar imagem, PDF e outras coisas.

**[02:32]** Então, eu adicionei um print por vez e fui fazendo as coisas, depois ele se baseia no que já existe. Olha só como ficou aqui a parte do login de usuário. Então temos aqui o campo de e-mail e senha, tem a parte de criar a conta dele. Algumas coisas até a IA vai fazendo a inferência e vai adicionando sem você pedir. E aí você vai criando versões. Veja aqui em cima que eu tenho, acho que está um pouco pequeno, eu tenho três versões dessa página. Já para essa são seis versões que eu acabei criando. Então, uma vez que você faz isso, dá até para poder adicionar aqui um design system.

**[03:21]** Isso é legal para que você possa, se eu quero mudar a cor do botão, eu ligo com uma propriedade e aí muda todos os botões de uma vez só. Então, no momento que eu fiquei satisfeito, eu posso fazer o export com o Figma. No Figma, nós podemos fazer uma integração com o UX Pilot através de um plugin. O Figma suporta plugins. Tem esse aqui, UX Pilot, AI UI Generator. Você pode fazer aqui a busca dos plugins, tem aqui o gerenciamento dos plugins, faça a busca e faça a instalação. Então, ele abre essa janela, inclusive a forma como eu tinha feito mudou, porque antes eu fazia aqui o design e importava as páginas.

**[04:10]** Agora ele tem aqui um AI agent, então eu posso marcar aqui para usar os meus componentes, ele vai importar tudo pra cá, e eu posso colocar pra ele criar as páginas. Ele já identificou que eu já tenho algumas criadas, ele está falando, ah, se estão faltando tais páginas, eu posso fazer a interação, e ele vai fazendo a criação. Então, esse aqui é o elo de integração entre essa ferramenta e o Figma. Essa aqui foi uma opção que eu usei, porque eu já usei isso outras vezes, e já tive um resultado interessante, mas o ponto que agora, como... nós temos muitas opções no mercado, eu poderia utilizar diretamente o Figma Make, voltando aqui para a parte de Files, nós podemos iniciar aqui um Figma Make, adicionar os prints e fazer as interações.

**[05:18]** O Figma Make é muito bom para poder fazer isso. O Google Stitch também é muito bom, como eu já tinha mostrado anteriormente. e o Magic Patterns. São essas ferramentas que eu tenho tido um melhor resultado, mas enfim, existem várias outras também. Então, foi assim que eu comecei o design. Você pode criar um processo como esse, encontrar uma ferramenta que não seja necessariamente a sua agente de arte de codificação para iniciar as coisas. Quando você já tem um design, vamos supor que você já tenha um design no Figma, aí a história é diferente. O que nós vamos nos preocupar é em padronizar esse design, fazer algumas correções e puxar o que tem que ser puxado para o código.

**[06:09]** Agora, quando você está iniciando, é muito fácil de você ficar rateando até conseguir chegar no resultado ou nunca chegar em um resultado bacana. Você fica fazendo várias interações e não consegue um bom resultado. Então, a questão é que nós podemos usar vários agentes de IA. Não tem segredo para poder fazer essa criação das telas quando, eu não vou mostrar isso aqui nas aulas, mas quando às vezes algo não está centralizado, aí você pode tirar um print, mandar para a IA, falar que isso aqui deveria estar no centro da tela, no centro vertical, horizontal. Você vai fazendo essas interações e ela vai fazendo os ajustes.

**[06:57]** Então, essa aqui foi a primeira versão que eu fiz. Não é a versão final, a gente vai conversar sobre essas mudanças no design, mas pense que, na verdade, isso aqui eu demorei umas duas horas para poder fazer todo esse processo. E eu tenho todas essas telas já prontíssimas. E nós poderíamos, inclusive, já trabalhar em cima delas, Já criar as páginas ali no nosso projeto e tudo mais, Mas a gente tem que ir devagar, que o Andor do Santo é de barro. Porque aqui nós não temos determinados padrões, e são esses padrões que vão fazer com Que o nosso design fique estruturado e consiga Ser traduzido com fidelidade para o nosso projeto.

---

← [Dicas sobre uso de models e tokens com o MCP do Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a07-dicas-sobre-uso-de-models-e-tokens-com-o-mcp-do.md) · [Problemas na primeira versão do design](../m09-projeto-pratico-workflow-base-design/fc08-m09-a09-problemas-na-primeira-versao-do-design.md) →
