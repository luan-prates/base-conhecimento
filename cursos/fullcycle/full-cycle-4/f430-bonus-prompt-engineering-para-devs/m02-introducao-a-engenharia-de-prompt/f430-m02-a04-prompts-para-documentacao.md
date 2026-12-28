---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "{Bônus} Prompt Engineering para Devs"
modulo: "Introdução a Engenharia de Prompt"
aula: 4
titulo: "Prompts para documentação"
duracao: "07:35"
status: transcrita
conteudo_id: 15943
video_id: "ab31e0df-41ce-4ac6-bd8a-302b095bda55"
temas: []
---

# Prompts para documentação

[Full Cycle 4.0](../../00-full-cycle-4.md) › [{Bônus} Prompt Engineering para Devs](../f430-bonus-prompt-engineering-para-devs.md) › [Introdução a Engenharia de Prompt](f430-m02-introducao-a-engenharia-de-prompt.md)

← [Utilização](../m02-introducao-a-engenharia-de-prompt/f430-m02-a03-utilizacao.md) · [Exemplo Pratico de um ADR Generator](../m02-introducao-a-engenharia-de-prompt/f430-m02-a05-exemplo-pratico-de-um-adr-generator.md) →

## Resumo da plataforma

### Documentação como memória operacional do projeto
Documentação funciona como memória persistente de um sistema. No início do desenvolvimento, decisões, restrições e motivações ainda estão frescas; com o tempo, esse contexto se perde e o código sozinho raramente explica por que algo foi feito de determinada forma. Por isso, documentação vira um ativo de engenharia semelhante aos testes: ela reduz retrabalho, preserva raciocínio técnico e sustenta manutenção ao longo do tempo.

### Documentação como insumo para IA
Retomando clareza, contexto e intenção já estabelecidos, a documentação melhora exatamente esses três pontos quando é entregue para a IA. Um modelo que lê requisitos, decisões e arquitetura deixa de responder de forma genérica e passa a operar com mais aderência ao domínio, às restrições e ao objetivo real do sistema. O ganho não é apenas escrever documentos mais rápido, mas transformar esses artefatos em contexto reutilizável para implementação, análise e revisão.

### Geração de documentação com prompts e assistentes
Produzir documentação manualmente costuma ser caro, o que explica por que tantos projetos ficam sem registros ou com artefatos desatualizados. Prompts bem estruturados permitem gerar versões iniciais muito mais fortes, com linguagem técnica, formato consistente e foco no público correto. Esse mesmo princípio permite criar assistentes especializados para documentos recorrentes, como registros de decisão técnica.

### TRD: especificação técnica orientada ao produto
TRD, ou Technical Reference Document, registra detalhes técnicos que ainda pertencem ao comportamento e à integração do produto. Ele costuma concentrar contratos de integração, sistemas envolvidos, formatos de dados e pontos de comunicação entre partes da solução. Esse documento existe para reduzir ambiguidade em interfaces e fluxos externos, o que também ajuda a IA a raciocinar sobre integrações sem inferir estruturas inexistentes.

### PRD: requisitos de alto nível do sistema
PRD, ou Product Requirement Document, define o que o sistema deve fazer em nível mais amplo. Ele reúne requisitos funcionais, requisitos não funcionais e restrições relevantes, formando uma visão de produto antes da decomposição técnica detalhada. Quando a IA recebe um PRD, ela passa a responder considerando escopo, limites e expectativas de comportamento, em vez de propor soluções desconectadas do objetivo do software.

### FRD: detalhamento funcional do comportamento esperado
FRD, ou Functional Requirement Document, aprofunda o que no PRD ainda está em nível mais alto. Seu papel é detalhar funcionalidades com mais precisão, reduzindo lacunas entre intenção de produto e implementação. Esse refinamento é especialmente útil para prompts de implementação e validação, porque a IA consegue mapear comportamentos esperados com menos espaço para interpretação livre.

### User Stories e Epics como representação da jornada do usuário
User Stories e Epics organizam o sistema a partir da perspectiva de uso. Elas descrevem situações, ações e resultados esperados, o que ajuda a explicitar intenção em termos de valor entregue ao usuário. Quando esse tipo de artefato entra no contexto da IA, o modelo entende melhor por que uma funcionalidade existe e quais resultados precisam ser preservados durante design, implementação ou review.

### Documentos de arquitetura e design
Além de requisitos de produto, o projeto precisa de artefatos voltados à arquitetura. System design registra a estrutura geral da solução; high level implementation descreve a implementação em nível mais amplo; low level design detalha componentes internos, responsabilidades e interações mais finas. Em conjunto, esses documentos permitem que a IA raciocine não só sobre o que construir, mas sobre onde cada parte deve existir e com quais dependências.

### Diagrama C4 e PlantUML
O diagrama C4 organiza a arquitetura em camadas de abstração, do nível mais alto ao mais detalhado, o que o torna útil para comunicar estrutura sem misturar todos os detalhes de uma vez. PlantUML permite representar esses diagramas como código, o que combina muito bem com IA porque o modelo pode gerar a descrição textual do diagrama diretamente. Isso muda o workflow: em vez de desenhar tudo manualmente, o desenvolvedor pode pedir a geração inicial do código do diagrama e depois revisar o resultado.

### RFC e ADR na gestão de decisões técnicas
RFC, ou Request for Comments, é um documento de proposta técnica submetido à discussão do time. Ele registra a solução proposta, a justificativa e a forma de implementação para receber comentários antes da decisão final. Quando a discussão se encerra, o resultado frequentemente é consolidado em uma ADR, ou Architecture Decision Record, que preserva a decisão tomada, seus motivos, riscos, vantagens e desvantagens.

### Engineering Guidelines e padronização técnica
Engineering Guidelines definem como o software deve ser desenvolvido de forma consistente. Elas podem cobrir code review, testes, fluxo de CI/CD e práticas de segurança, funcionando como regra operacional compartilhada. Para IA, esse tipo de documento é valioso porque transforma preferências implícitas do time em critérios explícitos que podem ser usados em geração, revisão e validação.

### Playbooks, runbooks e post-mortem
Playbooks descrevem como reagir a situações operacionais, especialmente incidentes ou cenários recorrentes de suporte. Runbooks registram procedimentos executáveis, como subir serviços, operar infraestrutura ou seguir passos de recuperação. Relatórios de post-mortem consolidam análise posterior a falhas, preservando causas, impacto e aprendizado para evitar recorrência.

### Aplicação prática com IA
Retomando o uso de IA no desenvolvimento já mapeado, a camada nova aqui é transformar artefatos persistentes em entrada de trabalho para o modelo. Um fluxo simples consiste em gerar ou revisar PRD, FRD, user stories, documentos de arquitetura e registros de decisão; depois, esses documentos voltam para a IA como contexto em prompts de implementação, análise e documentação complementar. Esse ciclo cria memória de projeto: a IA ajuda a produzir os artefatos e, em seguida, passa a trabalhar melhor porque esses artefatos existem.

## Transcrição

**[00:00]** Bom pessoal, como eu falei pra vocês quando a gente tá trabalhando com Prompt Engineering, a gente tem uma série de possibilidades que mudam o jogo na hora que você trabalha com o IA uma dessas possibilidades é trabalhar com documentação e design docs o porquê que eu tô dizendo isso não é apenas pra gente ter documentação em tese, todo software que a gente desenvolve, a gente precisa de documentação. O grande problema é que, na maioria deles, a gente não tem ou está desatualizada. E a gente só vê essa necessidade da documentação porque tudo no desenvolvimento de um software é pensado numa linha do tempo. Quando você começa a desenvolver, as coisas estão frescas na sua cabeça. Conforme o tempo vai passando, você vai caindo no esquecimento, você não consegue nem lembrar o porquê você tomou uma determinada decisão.

**[00:56]** Quando você documenta esses tipos de documentação ao longo dos anos, do tempo, ele vai conseguir te ajudar da mesma forma que um teste acaba te ajudando. Vira um ativo para o seu projeto. Você não precisa ficar criando toda hora tudo novamente. Ou você, toda vez que você desenvolve um software, você sabe que aquela parte do software está testada. E quando você tem documentação, é exatamente a mesma coisa. E o mais importante ainda hoje em dia é que, além de você ter a documentação, é exatamente a mesma coisa. E o mais importante ainda, hoje em dia, é que, além de você ter a documentação para você, você consegue dar a documentação para a IA. E quando ela lê essa documentação, ela melhora o contexto, ela melhora a especificidade e entende a intenção do usuário. E por isso que documentação é algo importante.

**[01:43]** Agora, trabalhar de forma tradicional, fazendo as documentações, toma muito tempo. Então, se você consegue trabalhar com técnicas de engenharia de prompt, você vai perceber que o nível de documentação que você vai gerar é extremamente forte e você vai perceber também que até mesmo você consegue criar agentes e assistentes de A para fazer a geração da documentação para você. Agora, quais são esses tipos de documentação, galera? Tem diversos tipos, eu vou colocar apenas alguns aqui para vocês, mas somente para você entender que eu não estou dizendo uma documentação genérica, eu estou falando de documentações que realmente fazem parte do processo de engenharia de software. E nesse caso, a gente pensa em documentações referentes a requisitos de produto, porque uma coisa é a implementação, são as decisões técnicas, e outra coisa é o que o software que você faz.

**[02:40]** Então, a gente tem documentos de requisitos de produto como TRDs, que são Technical Reference Documents, que são detalhes com algumas especificações mais técnicas como contratos de integração, sistemas, formato de dados, mas ainda tem a ver com o produto em si, porque esse produto de de alguma forma, vai se comunicar, esse produto ele vai gerar informações, ele vai dar resultados. Por outro lado, você também tem documentações do tipo PRDs, que são Product Requirement Documents, ou seja, são documentos que vão definir os requisitos de alto nível do que o sistema vai fazer, tanto dos pontos dos requisitos funcionais quanto dos requisitos não funcionais, inclusive todas as restrições que o software tem.

**[03:32]** A gente tem, por exemplo, FRDs, que são Functional Requirement Documents. São, basicamente, um PRD, um PRD muito mais detalhado no que o software vai fazer. A gente consegue ter lá User Stories, o EPICS, que basicamente é a jornada do usuário que vai utilizar o seu software. Então, enquanto eu estava fazendo isso, naquele momento, naquela situação, eu botei esse resultado. Então, você, baseado nas histórias do usuário, a IA consegue entender também a intenção. E essas documentações são importantes e para gerar essas histórias você também pode trabalhar de uma forma bem ativa utilizando essas técnicas de prompt, mas da mesma forma além de produto você consegue tomar e criar documentos focados na área de arquitetura e design, por exemplo, você consegue hoje em dia trabalhar e criar documentos focados na área de arquitetura e design.

**[04:25]** Por exemplo, você consegue hoje em dia trabalhar e criar um system design, um high level implementation. Você consegue criar um low level design, onde você fala muito mais sobre componentes internos do seu software, por exemplo. Você consegue gerar, inclusive, diagrama C4 utilizando IA, porque diagrama C4 é uma forma fantástica de você ver informações de alto nível até mais baixo nível e o mais interessante de tudo, você tem softwares que você usa por exemplo a PlantUML pra conseguir gerar esses diagramas, mas a IA consegue gerar esse diagrama pra você uma vez que ela consegue gerar o código então isso aí também muda muito a forma de você trabalhar. Também, e são pontos extremamente importantes e os nossos projetos nos dias de hoje, às vezes eles ficam bem carentes disso, são, por exemplo, decisões técnicas.

**[05:21]** ADRs, Architecture Decision Records, ou seja, o porquê uma decisão técnica foi tomada rfc né o RFC request for comment toda vez que você quer tomar uma decisão técnica você cria ali toda sua tese vamos dizer a sua solução o porquê como você tá criando as coisas você manda para o seu time as pessoas comentam em cima tem toda umaão, e daí essa RFC é fechada e muitas vezes ela vira uma ADR, mostrando claramente qual a decisão técnica que foi tomada, o porquê, quais são os seus riscos, quais são as suas vantagens e desvantagens. E também, com o Prompts, a gente consegue trabalhar também com Engineering Guid guidelines, ou seja como o seu software tem que ser desenvolvido, como que a gente vai fazer code review, como que a gente vai testar como que vai ser o fluxo de CICD a parte de segurança, a gente também consegue ter documentações e gerar documentações da área de infraestrutura, da área de operação playbooks o que que acontece quando um problema o que que acontece quando um problema o que acontece quando um problema acontece, runbooks, como que você sobe o seu software, como que você consegue desenhar infraestrutura, relatórios de post-mortem.

**[06:34]** Então, assim, galera, é uma infinidade, nós temos uma infinidade de formatos de documentação e que com a utilização de formatos de documentação e que com a utilização de diversos prompts você consegue ter informações precisas, claras, numa velocidade absurda. No nosso próximo vídeo eu vou dar um exemplo para você de um assistente bem simples que eu uso pra gerar, por exemplo, ADRs, ou Architecture Decision Records. E aí, eu vou interagir com esse assistente e você vai entender mais ou menos a ideia do que eu tô querendo dizer com isso e qual que é o resultado final pra você entender um pouco do poder que trabalhar com prompt, esses inteligentes conseguem fazer com que a IA interaja com você pra gerar aquilo que você precisa, fechou?

**[07:34]** Então vamos nessa.

---

← [Utilização](../m02-introducao-a-engenharia-de-prompt/f430-m02-a03-utilizacao.md) · [Exemplo Pratico de um ADR Generator](../m02-introducao-a-engenharia-de-prompt/f430-m02-a05-exemplo-pratico-de-um-adr-generator.md) →
