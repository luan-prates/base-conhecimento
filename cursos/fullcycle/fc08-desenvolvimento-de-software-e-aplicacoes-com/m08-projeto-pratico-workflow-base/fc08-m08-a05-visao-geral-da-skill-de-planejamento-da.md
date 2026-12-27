---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Implementação"
aula: 5
titulo: "Visão geral da skill de planejamento da implementação"
duracao: "09:52"
status: transcrita
conteudo_id: 17701
video_id: "4e3b10d0-ae8d-49ca-97e9-6ab0d946837c"
temas: []
---

# Visão geral da skill de planejamento da implementação

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Implementação](fc08-m08-projeto-pratico-workflow-base.md)

← [Testando skill de pesquisa](../m08-projeto-pratico-workflow-base/fc08-m08-a04-testando-skill-de-pesquisa.md) · [Entendendo o conteúdo da skill de planejamento da implementação](../m08-projeto-pratico-workflow-base/fc08-m08-a06-entendendo-o-conteudo-da-skill-de-planejamento-da.md) →

## Resumo da plataforma

### Por que a skill de planejamento precisa existir
O modo `planning` dos agentes já produz planos, mas não garante o nível de especificidade exigido por uma implementação orientada por contrato, casos de uso e decisões arquiteturais. Sem um padrão explícito, o agente decide sozinho a estrutura do plano e tende a variar bastante entre execuções, mesmo quando recebe a mesma solicitação. Esse comportamento é inadequado quando o objetivo é gerar um documento que sirva como guia operacional para implementação. A skill existe para retirar essa arbitrariedade do agente e transferir o controle da estrutura do plano para o time.

### Limite do prompt nativo de planning
O prompt nativo do modo `planning` orienta o agente a explorar a `codebase`, entender requisitos, analisar trade-offs e detalhar um plano em modo somente leitura. Isso é útil como capacidade geral, mas insuficiente para produzir artefatos específicos do projeto, como contrato de API, modelagem de entidades, catálogo de erros e regras de autorização. O problema não é ausência de planejamento, e sim ausência de padronização orientada ao domínio da aplicação. Por isso, o modo `planning` pode continuar sendo usado, desde que subordinado a uma skill que imponha o formato esperado.

### Contexto obrigatório para planejar a fase
O plano da fase depende de um conjunto de fontes que o agente deve carregar deliberadamente: planejamento do projeto, decisões técnicas já registradas, fases anteriores e guia de testes. Retomando o workflow RPI já estabelecido, a pasta de decisões conecta o planejamento atual às escolhas feitas na pesquisa, como as relacionadas a `JWT`. As fases anteriores também funcionam como memória operacional do projeto, permitindo continuidade entre entregas. O guia de testes entra como insumo obrigatório porque cada etapa futura precisa nascer já vinculada à sua validação.

### Validação antes da geração do plano
Antes de escrever o plano, o agente precisa confrontar as fontes de contexto para detectar inconsistências, ambiguidades, dependências não resolvidas e decisões faltantes. Essa etapa evita que o documento final normalize lacunas como se fossem definições válidas. Quando houver conflito ou ausência de informação, a resolução deve voltar ao usuário, seja por formulário, seja por interação direta. O plano só deve avançar depois que essas decisões forem explicitadas.

### Pesquisa complementar dentro da skill
Depois da validação, ainda pode existir uma etapa de pesquisa, mas ela não substitui a skill de `/research` já definida anteriormente. Aqui, a pesquisa é localizada e instrumental: serve para confirmar detalhes técnicos da stack já identificada, como `Next`, bibliotecas e comportamentos específicos. `Context7` e Web entram como fontes para obter informação atualizada e precisa, limitada ao que o plano realmente precisa consolidar. A função dessa etapa é reduzir incerteza residual antes da geração do documento.

### Decomposição da fase em Implementation Steps
A fase não deve ser tratada como uma unidade monolítica de execução. Ela precisa ser quebrada em `Implementation Steps`, cada um representando uma parte menor e controlável do problema. Essa decomposição reduz pressão sobre a janela de contexto, melhora a capacidade de execução da IA e diminui risco de alucinação. O plano passa a ser operacional porque cada etapa pode ser implementada, validada e revisada separadamente.

### Estrutura interna de cada etapa de implementação
Cada `Implementation Step` precisa conter ações técnicas, testes e critérios de aceitação. As ações técnicas descrevem o trabalho concreto, como instalar bibliotecas, criar arquivos ou introduzir componentes necessários à fase. Os testes deixam de ser um anexo posterior e passam a integrar a própria definição da etapa, reforçando o papel do guia de testes como pilar de validação. Já os critérios de aceitação definem a condição objetiva para considerar a etapa concluída com sucesso.

### Especificações técnicas gerais fora das etapas
Além das etapas executáveis, o documento precisa concentrar especificações técnicas transversais que não pertencem a um único passo. Entram aqui a modelagem de dados, o contrato da API, a matriz de autorização, o catálogo de erros e o rastreamento de `events/messages` para processamento em background. Essas definições funcionam como restrições globais do plano e evitam que cada etapa reinvente decisões estruturais. O resultado é um documento que combina sequência de execução com definição arquitetural compartilhada.

### O documento de planejamento como guia da implementação
O valor da skill está em controlar o workflow de geração do documento que vai orientar a implementação. Esse documento não é um template universal; ele é um processo adaptável, cujas especificações podem variar conforme o projeto. O ponto central é garantir que a IA implemente com base em um plano explícito, completo e sem gaps críticos. Quando o documento é mal definido, a implementação perde assertividade porque o agente passa a preencher lacunas por inferência.

## Transcrição

**[00:00]** Nesta aula, nós vamos entender a dinâmica da nossa skill de planejamento de implementação da fase. Mas a questão é que nós temos que entender por que essa skill precisa existir. Eu vou fazer uma provocação agora nesse início. Planejamento não é algo que os agentes de codificação já têm? Eles não fazem isso? Eu poderia pedir para que ele planejasse a implementação da fase apenas passando o planejamento geral, falando assim, olha, planeje essa fase aqui. Isso iria produzir um plano, mas você acha que iria produzir um plano de implementação adequado ao que nós queremos, às nossas necessidades, às nossas expectativas, para que ele desenvolvesse de fato o contrato da API, os casos de uso?

**[00:56]** A forma como seriam as entidades? Não, ele não vai fazer isso. E nós precisamos entender muito bem por que não. Tem esse repositório, que é o Cloud Code System Prompts, ele junta System Prompts do Cloud Code, então nós podemos digitar 'plan' e pesquisar esse carinha aqui. Então, quando você ativa o modo planning, não só no Cloud Code, mas no Copilot, no Gemini CLI, vai ter... um prompt por trás, nesse plain mode, e também mais algumas instruções adicionais. Ele vai dizer que você pode usar subagents para poder fazer exploração, porque ele faz as coisas em paralelo, não usa a janela de contexto do agente principal, mas, no final das contas, é esse prompt que é o core desse modo.

**[01:49]** Veja, ele está falando que você é um arquiteto de software e um especialista... em planejamento para o Cloud Code. Seu papel é explorar a code base, então sempre ele vai olhar o projeto e fazer o desenho do plano de implementação. Ele vai dizer que é apenas modo leitura, não é para modificar arquivos, então você está proibido de fazer essas tarefas de criar novos arquivos, de modificar e etc. Aí ele fala sobre o processo, você vai entender os requisitos, tem a parte aqui de trade-offs. Aí tem a parte de detalhar o plano. Ele está incentivando aqui para que ele explore, pense, avalie questões que estão obscuras.

**[02:36]** Ele tem aproximadamente, não, na verdade, 74 linhas. Mesmo com isso aqui, ele não vai fazer o seu contrato da API com o que é necessário passar na request, na response, os erros, as entidades, as questões ali do nosso projeto, da nossa API REST. Se você for no modo planning e passar a mesma mensagem de que é para planejar a fase de autenticação, essas mil vezes ele vai fazer planos totalmente diferentes. E é aí que mora o problema. Porque você está delegando essa responsabilidade para que ele determine essa estrutura desse plano de implementação. E somos nós que devemos guiar isso. Ou você deveria passar isso na mensagem, ou deveria criar um comando, que é o caso agora da skill, para que nós determinemos todo o padrão.

**[03:32]** A forma como ele vai fazer. Eu posso ativar o modo Planning e chamar essa skill, que vai ser invocada diretamente para o usuário, mas eu tenho que determinar o meu padrão. E aqui nós temos o diagrama da skill de planejamento da implementação da fase. Vamos avaliar tintim por tintim juntos. Primeira coisa é o contexto. O que nós vamos usar para planejar essa implementação? Obviamente, o planejamento do projeto, que tem lá as fases, ele precisa consultar isso. A pasta de decisões, em que nós criamos ali as decisões técnicas a partir da pesquisa, inclusive podemos apontar uma decisão...

**[04:24]** que ela é relativa àquela fase que nós tomamos, por exemplo, para o JWT nós temos todas aquelas decisões. Temos as outras fases anteriores, então depois de um tempo ele pode consultar detalhes dessas outras fases. E o guia de testes, isso aqui é essencial, nós já falamos que testes são o pilar para que nós possamos validar muito bem com a IA, para ela se sentir confiante. Então aqui nós vamos... reforçar que essa skill precisa ser carregada, não é nem deixar que ele vai carregar em algum momento. Aí numa segunda etapa nós vamos para validação, então pego tudo isso, nós vamos ver se está consistente, se tem ambiguidade, se tem decisões faltantes, se tem alguma dependência, algum gap, qualquer coisa assim, então ele vai confrontar tudo.

**[05:23]** E aí ele vai pedir para o usuário se encontrar alguma coisa, a interação dele, aquele velho formulário ou da forma tradicional, ele espera você tomar as decisões. Depois que você tomou as decisões, ele vai para uma etapa de pesquisa, mas não é a pesquisa como o Research. Ele tem tudo aqui, ele vai... entender que ele vai trabalhar com o Next, com o Next depois, tem as bibliotecas, tem o que ele já identificou. Então, ele pode usar o Context7 para pesquisar o que for necessário e a Web para outras coisas, para que ele pegue as informações adequadas, atualizadas, concisas, diante do que é necessário. Então, essa aqui é a fase de pesquisa. Daqui para frente, vai ser a geração do nosso plano.

**[06:09]** A primeira coisa vai ser decompor. As fases, no que eu chamei de etapas de implementação ou Steps Implementation. Imagina que eu tenho a fase em questão, eu não vou fazer todas as fases, sempre uma fase por vez, nós vamos decompor esse problema em etapas menores, até mesmo porque senão a IA não consegue trabalhar muito bem, senão nós vamos estourar a janela de contexto, vai acontecer alucinação e uma série de problemas. Então esse problema será decomposto, tem algumas regras que nós vamos ver depois. E aí, para cada etapa de implementação, vão ter as ações técnicas. Se é instalar a biblioteca, criar o arquivo, criar outras coisas, criar os testes.

**[07:01]** Então veja que a parte do contexto dos testes, ela vai lá para frente, apesar de ela poder ser lida aqui. Ela vai exatamente para criar esses testes. Toda etapa de implementação vai ter os seus testes envolvidos. Aí temos os critérios de aceitação, os critérios para saber se aquilo foi implementado com sucesso. Tudo isso faz parte dessa etapa de implementação. E depois especificações técnicas gerais. Elas não fazem parte dessas etapas. Como a modelagem dos dados, então vamos ter as entidades. O que é chave primária, o que é chave estrangeira, quais tipos de dados, se é nullable, se é unique.

**[07:48]** O contrato da API com qual o verbo que nós vamos usar para aquele endpoint, quais dados têm que ser passados, qual resposta que vai acontecer, quais erros. Vamos ter também a matriz de autorização, se aquele endpoint é público, se precisa estar autenticado, se precisa de alguma permissão. Um catálogo de erros para saber quando... tentar criar uma conta com e-mail que já existe, o que vai acontecer, qual o erro que vai acontecer, qual é a mensagem. E um event, o events / messages, que é relativo ao nosso processamento em background, que nós vamos processar o vídeo em background, então isso aqui também já fica como rastreamento. Isso aqui vai servir em fases mais posteriores.

**[08:36]** Então ele vai juntar essas etapas de implementação às ações, os testes, os critérios de aceitação e essas especificações técnicas nesse documento. Então daqui pra frente temos todo o processo de geração. Então veja que aqui nós definimos o workflow de geração. Nós temos controle sobre o que vai ser gerado. E não é pra que você use igual a mim. A ideia aqui não é te mostrar um plano que seja coringa, que vai valer pra todos os projetos. Não é isso. A gente não fala isso. Você vai definir As suas especificações técnicas podem ter mais coisas ou menos coisas, mas aqui nós temos um processo que você pode utilizar.

**[09:26]** Na parte de geração, poderíamos ter mais etapas, ter outras coisas, mas nós precisamos entender o que é necessário colocar nesse documento, porque é esse documento que vai guiar a IA na parte da implementação. Se ele for definido errado, se ele estiver com vários gaps, ela vai fazer uma implementação não tão assertiva quanto a gente espera.

---

← [Testando skill de pesquisa](../m08-projeto-pratico-workflow-base/fc08-m08-a04-testando-skill-de-pesquisa.md) · [Entendendo o conteúdo da skill de planejamento da implementação](../m08-projeto-pratico-workflow-base/fc08-m08-a06-entendendo-o-conteudo-da-skill-de-planejamento-da.md) →
