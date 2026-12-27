---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Design system"
aula: 13
titulo: "Teste falho de puxar tokens do figma"
duracao: "16:47"
status: transcrita
conteudo_id: 17931
video_id: "0b57094f-7e86-44cd-a58b-6e4f6372b3a4"
temas: []
---

# Teste falho de puxar tokens do figma

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Design system](fc08-m09-projeto-pratico-workflow-base-design.md)

← [Configuração remota do Figma MCP](../m09-projeto-pratico-workflow-base-design/fc08-m09-a12-configuracao-remota-do-figma-mcp.md) · [Visão sobre a sincronização dos tokens do Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a14-visao-sobre-a-sincronizacao-dos-tokens-do-figma.md) →

## Resumo da plataforma

### Separar extração de tokens da implementação
Puxar tokens do Figma e implementar telas no mesmo passo aumenta o risco de drift entre design e código. O problema não está apenas na geração automática, mas no fato de o modelo tomar decisões estruturais sobre variáveis, temas e classes sem uma etapa intermediária de revisão. Separar esses fluxos cria um ponto de controle para validar nomes, cobertura de temas e localização dos tokens no projeto. Essa separação funciona como guard rail para preservar a fidelidade do design system ao longo da evolução da aplicação.

### Tailwind dinâmico não substitui tokens centralizados
Retomando o uso de Tailwind já estabelecido, classes arbitrárias como `text-[#000000]` resolvem um valor pontual, mas não constroem um sistema sustentável. Quando cores, espaçamentos e raios ficam espalhados em utilitários inline, refatorações futuras exigem buscas manuais e aumentam a chance de inconsistência entre páginas. O lugar correto para esses valores recorrentes é a camada central de variáveis, como o `globals.css`, de onde as classes reutilizam os tokens. Isso transforma estilo visual em contrato técnico reutilizável, e não em decisão local de cada componente.

### Centralização de tema em arquivos explícitos
Quando o projeto distribui decisões de tema em muitos arquivos, o modelo passa a inferir demais e erra mais. Concentrar tokens e regras globais em um arquivo conhecido reduz ambiguidade e facilita instruções objetivas para a IA. Esse mapeamento também pode ser documentado em arquivos de orientação do repositório, como `CLAUDE.md`, para que a automação saiba onde escrever e onde não escrever. O ganho principal é previsibilidade: a IA deixa de “descobrir” a arquitetura e passa a seguir uma convenção explícita.

### Limitação prática de `getVariableDefs`
A tool call `getVariableDefs` retorna definições de variáveis resolvidas no modo ativo do Figma, não um inventário completo de todos os temas. Isso significa que, se o arquivo estiver com o tema dark ativo, a extração tende a refletir apenas esse contexto, mesmo que existam variantes light no design system. O resultado pode parecer correto à primeira vista, mas ainda assim estar incompleto. Em design systems com múltiplos modos, essa limitação inviabiliza confiar cegamente na primeira sincronização.

### Erro típico: colapsar múltiplos temas em um único resultado
Um erro grave ocorre quando o modelo interpreta o modo ativo como se fosse o único tema existente e sobrescreve a base global com ele. Foi exatamente esse tipo de inferência que levou à substituição do light pelo dark, apenas porque o dark estava selecionado no momento da leitura. O problema não é só visual: a estrutura de tokens passa a representar incorretamente o sistema inteiro. Sempre que houver suporte a light e dark, a extração precisa considerar explicitamente todos os modos relevantes.

### Custo de contexto e excesso de dados retornados
Ao referenciar um endereço do Figma, o modelo pode chamar tools que retornam muito mais do que o necessário, como árvore de elementos, metadados e até imagens. Isso consome contexto, aumenta custo em tokens e reduz a precisão da tarefa principal, que era apenas extrair tokens. Quanto mais ruído entra na janela de contexto, maior a chance de o modelo misturar inspeção estrutural com decisões de implementação. Em fluxos grandes, esse desperdício compromete tanto desempenho quanto qualidade.

### Skills orientam o uso correto das tool calls
Lembra da distinção entre MCP e skill já estabelecida: a skill existe para encapsular estratégia, não apenas para disparar chamadas. Com muitas tool calls disponíveis, o modelo pode escolher combinações inadequadas se não receber orientação explícita. A skill `Implement Design` reduz parte dessa ambiguidade, mas ainda não resolve automaticamente o problema específico de extrair tokens completos e auditáveis. Por isso, a automação precisa ser ensinada a usar as tools certas para cada objetivo, em vez de tratar qualquer leitura do Figma como equivalente.

### `useFigma` como alternativa mais ampla
A tool `useFigma` tem escopo mais amplo: pode servir para consulta, escrita e debug, concentrando operações que outras tools cobrem de forma fragmentada. Essa flexibilidade aumenta a carga cognitiva da ferramenta, mas também permite recuperar informações mais completas, incluindo variáveis de múltiplos temas e estilos associados. Em troca, ela exige instruções melhores e um workflow mais disciplinado. Ferramenta poderosa sem direcionamento claro tende a ampliar erro, não a reduzir.

### Auditoria antes de confiar na sincronização
Sincronizar tokens sem auditoria produz uma falsa sensação de automação bem-sucedida. O modelo pode extrair apenas parte das variáveis, ignorar cores não usadas no frame atual ou escrever uma estrutura aparentemente válida, porém incompleta. A validação precisa responder perguntas objetivas: todos os temas foram cobertos, todos os tokens esperados existem e os valores foram escritos no lugar certo? Sem essa checagem, a base de estilos vira uma aproximação instável do design system.

### Controle humano sobre o workflow
Ferramentas com MCP não eliminam a necessidade de decisão técnica; elas deslocam essa decisão para o desenho do workflow. O desenvolvedor continua responsável por definir etapas, restringir escopo, escolher tools e revisar saída antes de propagar mudanças pelo projeto. Em front-end, isso é especialmente importante porque erros em tokens se multiplicam por componentes, páginas e temas. O controle humano não é um detalhe operacional: é o mecanismo que impede a automação de consolidar inconsistências em escala.

## Transcrição

**[00:00]** Nesta aula, nós vamos fazer um primeiro teste de puxar os tokens do Design System para dentro do nosso projeto. É importante entender como nós poderíamos fazer a implementação das telas ou até mesmo dos componentes. Nós já entendemos que esse frame pode ser selecionado completo. Pegamos esse endereço, passamos no prompt e usamos a skill de Implement Design do Figma. Ele vai fazer toda a implementação. Ok. Mas como nós estamos utilizando o Tailwind, e o Tailwind é muito flexível, ele não tem apenas essas classes, vamos supor que eu tivesse uma cor de texto, ele poderia colocar aqui um text, olha só essa sintaxe, abrindo colchetes, e eu teria aqui uma cor preta, por exemplo.

**[00:59]** Essa classe não existe, mas eu tenho essas classes dinâmicas que eu posso passar um prefixo mais o hexadecimal ou outro valor, então ele vai acabar colocando a propriedade color com esse valor hexadecimal que está aqui. Mas não é para combinar as classes, isso não está certo, a questão é que um valor como esse deveria estar no globals.css. que é onde nós estamos concentrando as variáveis para que elas sejam reusáveis ao longo das classes, facilitando assim a manutenção e o manuseio dos nossos estilos. Se é para usar dessa forma aqui, vai complicar, porque quando esse sistema estiver pronto com muitas páginas, quando acontecer uma refatoração, com certeza ele vai deixar.

**[01:59]** de fazer a modificação em algum lugar, ou vai fazer modificações incorretas. Então, se eu utilizo o Implement Design, ele pode inferir que ele tem que colocar, ele tem que chegar ali nas variáveis, que nós já vimos aqui, ele pode chegar nas variáveis e colocar esses valores no globals.css, mas a questão também é que os valores que já estavam colocados numa interação anterior. Teve mudança? Não teve? Quais são os novos valores? Ele pode simplesmente desconsiderar. São muitas situações para a gente usar diretamente o Implement Design e fazer com que os nossos estilos, as páginas, não tenham essa padronização. E aí, no momento que eu não tiver, sempre quando ele vai fazer a implementação, ele vai usar o código, a forma como está sendo feito e vai fazendo essas coisas erradas ao longo das páginas.

**[03:01]** Então, um processo que vai permitir que a gente não cometa esses erros é fazer uma separação, vou até colocar aqui em texto, é fazer uma separação de puxar os tokens de implementar o design. Porque... Uma vez que eu faço isso, eu tenho condições aqui de fazer revisões e tomar decisões que às vezes, certas coisas que estão no Figma, nós vamos precisar ter um padrão, tomar certas decisões de como que isso vai ficar lá no CSS.

**[03:52]** Então, com isso feito, a implementação do design vai se importar em... criar os elementos, a utilizar as classes correspondentes do globals .ss, em organizar as bibliotecas correlacionadas do design, enfim, nós vamos ter uma oportunidade para ter um guard -rails em relação a essa fidelidade do design. Portanto, vamos fazer aqui, eu vou pegar, pode ser esse endereço. Não tem nada selecionado. Então, vamos aqui para o Cloud Code. Vou selecionar o modelo Opus.

**[04:44]** Então, aqui, repetindo mais uma vez o que nós já conversamos. Utilize o seu melhor modelo com o reforço mais alto para permitir que ele faça uma boa inferência. dessa implementação, tanto aqui na questão de puxar os tokens quanto na hora de implementar o design. Então, eu vou colocar aqui para ele que quero puxar os tokens de design, pode ser assim, do Figma para o globals .css. No caso, se o seu projeto estiver diluído em vários arquivos, é bom que você sempre concentre...

**[05:31]** o tema no arquivo, ou certas decisões em alguns arquivos, e você explica para ele, pode colocar isso no CloudMD, para que não se tenha surpresas na hora de fazer essa implementação. Então, eu quero puxar os tokens de design do Figma para o globals .css. O link do Figma é este. Então, na verdade, eu acabei copiando. aquele trecho quando eu passei o mouse, vamos pegar o endereço novamente e passá -lo aqui. Então pronto. Ele começou a fazer a implementação, eu coloquei aqui o modo do expandido para mostrar a chamada de MCP que ele fez.

**[06:19]** Então ele fez o uso da tool call getVariableDefs, que pega... as definições das variáveis e depois dos metadados, porque também como nós temos ali o endereço, ele vai acabar olhando as páginas, né? Então veja só como que é retornado. Esse aqui é o resultado da tool call. Então nós temos aqui um XML com os elementos, tem ali o user login, que é o frame, aí tem a parte do login, logo e etc. Então, ele retornou bastante coisa, por isso que acaba consumindo muito token, porque são muitas informações retornadas. E ainda, às vezes, vai ter imagens ali. Tudo isso é retornado junto com as outras informações. Então, vamos pegar aqui do topo de novo. Então, ele fez a chamada, mostrou todos esses detalhes. Eu até acredito que ele já fez a modificação. Descendo.

**[07:26]** Aqui então ele tem a paleta, que ele identificou algumas coisas, questão de espaço, radius e o typography. Tudo exposto via tema inline, então o Tailwind versão 4, que é o que nós estamos utilizando, gera as utilitárias automaticamente para o background cart e outros aqui. Observação, substitui o tema light padrão pelo tema dark do design. O Figma é dark only. Se você quiser suporte a light e dark, podemos adicionar um override depois. O design usa a fonte inter, Mas mantive o font-sense utilizando aqui essa outra fonte que ele provavelmente Já tinha aqui no projeto. Será que ele mudou esse arquivo também?

**[08:16]** De arquivos modificados só tem o globals mesmo. Então, Vamos dar uma olhada em relação ao que ele fez aqui. Deixa eu tentar. Abrir um pouco mais sem fechar o Cloud Code. Então, ele pegou esse root aqui, que é o marcador global, Ele se refere ao HTML. Então, o que eu definir aqui já atingiria o HTML. Então, ele definiu esses tokens, colocou aqui no inline, esse tema inline, Ele vai atingir tanto os temas dark, light, se eu tiver N temas. Atinge todos eles. Então, são variáveis reutilizadas através dos temas. Então, ele acabou colocando todas essas questões de espaço, radius, texto, isso é único, a não ser que a gente tenha uma variação por temas, mas normalmente vai ser idêntico.

**[09:21]** Aqui nós já temos um erro gravíssimo, porque ele subentendeu que deveria... Onde que ele está falando aqui? Substituiu o tema Light padrão pelo Dark. Exatamente por quê? Porque nós estamos com o tema Dark selecionado, mas ele nem cogitou que eu tinha o Light. Vamos conversar com ele. Mas lá no Figma eu tenho os temas Light e Dark. Vamos colocar assim. Na verdade, não só isso. Porque... você fez essa implementação sem considerar outros temas.

**[10:19]** Aí vem a IA pedindo desculpa. Isso aqui com certeza você já passou, a gente passa sempre. A ferramenta getVariableDevs retorna apenas os valores resolvidos no modo ativo das variáveis do Figma. Então, significa que essa tool call que ele utilizou... só vai pegar as variáveis com o tema que está ativo no momento, ou seja, só vai pegar, Na verdade, aqui agora está com light, mas antes estava com dark, ele só iria pegar essas variáveis de dark aqui. E, claro, que ele acabou pegando os primitivos também. Vamos até confirmar se as cores, por exemplo, no caso aqui de um vermelho, Ele não chegou nem a pegar todas as cores, ele pegou apenas o que estava sendo utilizado.

**[11:23]** Então, deixa eu fechar de novo, que aí agora fica bem renderizado. Ele teve esse problema, ele não conseguiu pegar todas as informações. Aí ele está me dando a opção, você troca o modo do Figma, e aqui seria, isso aqui não está errado. Porque às vezes o design pode ser tão grande que... E dependendo do modelo que você tem, ou da janela de contexto restante, você não vai implementar tudo de uma vez. Então você poderia alternar o modo e pedir para ele fazer atualização, fazer algumas revisões. Então essa aqui seria a primeira opção. E ele extrai novamente.

**[12:13]** A opção 2 eu já preparo a estrutura agora, já refatoro, enfim. A questão é que eu tenho várias, vamos colocar aqui o MCP e verificar as tools. Nós temos aqui, são 14, na verdade 15, 16, 17, é bem mais, são 19 tool calls. Quem decide quais tool calls vão ser chamadas é o modelo. Ele chamou o GetMeraData, que vai pegar os metadados dos elementos, mostra aquela árvore inteira, que na verdade nem era necessário, e o getVariableDefs, que serve em determinados momentos, mas tem essa limitação.

**[13:00]** Então, você consegue perceber por que existe um implement design, uma skill, porque ela vai orientar como usar as tool calls do servidor MCP de forma correta. Porque eu tendo essas 19... eu tenho uma chance imensa de as coisas não serem feitas da forma correta. Então também, aqui nesse processo de que nós estamos fazendo a separação entre puxar os tokens e implementar o design, nós devemos ensinar para o modelo como ele deve fazer isso de forma correta.

**[13:50]** Se eu quero fazer isso, nós deveríamos utilizar o useFigma, que é a tool call que ela... Ela serve para vários propósitos, ela serve para debug, ela serve para escrever e serve também para consultar coisas. Na verdade ela faz tudo, ela tem uma carga cognitiva muito grande. Nós deveríamos utilizá-la, porque aí sim ele conseguiria pegar as variáveis de vários temas, pegar tudo, pegar estilos, enfim, a gente amplifica o que poderia ser feito. Então por isso que existem várias dessas skills aqui do Figma para que elas direcionem o trabalho de forma correta. Aí ela fala, olha, você vai usar essa tool call para isso, depois você pega isso aqui e usa essa outra tool call, usa essa tool call dessa forma para que você obtenha tais informações e vá fazendo o processo.

**[14:51]** E esses são os perigos da inteligência artificial. Como eu tenho essas 19 tool calls, a Leliane pode sair experimentando, desperdiçando token, ou achar, não, peraí, acho que eu cheguei aqui no resultado. E ela te fala assim, tá aqui. Mas aí quando você vai olhar, não está nada correto. E ela simplesmente fala, me desculpe. Você está certo, me desculpe. A gente tem que ser macaco velho com a IA. Não dá pra gente... achar que somente porque temos um servidor MCP as coisas Vão acontecer em pasta de mágica e há sempre a ferramenta. Nós que damos o direcionamento. Então, eu queria mostrar, deixar esse vislumbre para sempre reforçar essa ideia que você precisa ter o controle sobre o que ela está fazendo, como nós já fizemos aqui com o nosso projeto.

**[15:50]** Criando várias skills para ter esse workflow. Então, quando nós estamos falando de front-end, de conectar com essas ferramentas, é a mesma ideia. Nós vamos ter o controle da situação. Nós sabemos o que precisa ser feito. Então, nós precisamos dar este guia, este direcionamento para a inteligência artificial não fazer isso aqui. É muito fácil de você fazer uma sincronização como essa. Você até pensou assim, ah, vou fazer os tokens, a questão de puxar os tokens de forma separada. Mas aí vai estar faltando variáveis, daqui a pouco ele puxa algumas e está faltando outras. Você não tem uma auditoria, você não sabe exatamente se o que foi colocado aqui está correto.

**[16:42]** E é isso que nós vamos fazer nas próximas aulas.

---

← [Configuração remota do Figma MCP](../m09-projeto-pratico-workflow-base-design/fc08-m09-a12-configuracao-remota-do-figma-mcp.md) · [Visão sobre a sincronização dos tokens do Figma](../m09-projeto-pratico-workflow-base-design/fc08-m09-a14-visao-sobre-a-sincronizacao-dos-tokens-do-figma.md) →
