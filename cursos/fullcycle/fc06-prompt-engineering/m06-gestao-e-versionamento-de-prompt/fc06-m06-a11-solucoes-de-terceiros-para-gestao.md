---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Prompt Engineering"
modulo: "Gestão e versionamento de prompt"
aula: 11
titulo: "Soluções de terceiros para gestão"
duracao: "07:16"
status: transcrita
conteudo_id: 16725
video_id: "5f655e0c-2c36-4859-9cb6-940636d26ac3"
temas: []
---

# Soluções de terceiros para gestão

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Prompt Engineering](../fc06-prompt-engineering.md) › [Gestão e versionamento de prompt](fc06-m06-gestao-e-versionamento-de-prompt.md)

← [Exemplo com PR e outras considerações](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a10-exemplo-com-pr-e-outras-consideracoes.md) · [Langsmith Prompt Hub](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a12-langsmith-prompt-hub.md) →

## Resumo da plataforma

### Separação de responsabilidades na gestão de prompts
Quando o prompt deixa de ser alterado apenas por desenvolvedores, ele passa a circular entre áreas com objetivos diferentes. Produto, prompt engineering e operação precisam revisar custo, qualidade, aderência ao modelo e comportamento esperado sem necessariamente atuar no repositório da aplicação. Isso muda a fronteira de responsabilidade: o código continua com desenvolvimento, mas a evolução do comportamento textual pode passar a ser operada por outros papéis. Retomando a organização local com registry e versionamento já vista, o ponto novo aqui é a governança organizacional sobre o prompt.

### Gestão de prompts como CMS
Em plataformas externas, o prompt deixa de ser apenas um arquivo no projeto e passa a ser tratado como conteúdo gerenciado em um sistema central. A lógica se aproxima de um CMS: uma pessoa edita, outra revisa, outra valida e outra promove entre ambientes como desenvolvimento, homologação e produção. Esse modelo existe porque o prompt precisa de fluxo operacional próprio, com colaboração controlada e permissões específicas. O resultado é um ciclo de publicação mais próximo de conteúdo governado do que de edição direta em Git.

### Por que Git pode não ser a interface adequada para todas as áreas
Dar acesso ao repositório para todas as pessoas envolvidas é possível, mas nem sempre é a melhor solução. Muitas funções precisam entender, testar e ajustar prompts sem lidar com clone, branch, merge e estrutura interna da aplicação. Quando a necessidade principal é avaliar resultado, custo e compatibilidade com modelos, uma interface especializada reduz atrito e aproxima o trabalho do problema real. O repositório continua importante para a aplicação, mas deixa de ser o único ponto de gestão do prompt.

### Versionamento e promoção por ambientes em plataformas externas
Essas plataformas mantêm controle de versões, mas acoplado a estados operacionais do prompt. A mesma definição lógica pode passar por desenvolvimento, homologação e produção com revisão explícita e rastreabilidade de mudança. Isso é diferente de apenas guardar histórico: a plataforma organiza qual versão está apta para cada ambiente e quem autorizou essa transição. Em contexto organizacional, versionar significa também controlar publicação e consumo.

### Teste A/B de prompts
Teste A/B em plataformas de prompt compara variantes do mesmo artefato sob condições semelhantes para descobrir qual produz melhor resultado. Em vez de substituir uma versão diretamente, a equipe publica duas alternativas e observa métricas como qualidade percebida, custo, taxa de acerto ou aderência ao objetivo. Esse mecanismo é útil quando a melhor formulação não é óbvia e precisa ser validada empiricamente. O prompt passa a ser otimizado como componente operacional, não apenas editado por tentativa informal.

### Consumo remoto via SDK
Quando o prompt é gerido fora do repositório, a aplicação precisa de uma forma programática de buscá-lo. É aí que entra o SDK da plataforma: o sistema consulta o serviço externo, baixa a versão publicada e a utiliza no runtime. Retomando o padrão já visto de carregar prompts por ID e versão, a diferença agora é que a fonte deixa de ser o filesystem local e passa a ser um registry remoto. Isso permite desacoplar a operação do prompt da entrega do código, desde que o contrato de consumo permaneça estável.

### Plataformas de terceiros como infraestrutura de governança
Ferramentas como LangSmith, LangFuse e PromptLayer ilustram a mesma categoria de solução: plataformas que combinam gestão de prompts com capacidades adjacentes. Além de edição e colaboração, elas podem incluir evaluation, observabilidade e tracing, o que aproxima a gestão de prompts da operação real de aplicações com IA. A ferramenta específica importa menos do que o padrão arquitetural que ela representa. O ponto central é reconhecer quando o prompt exige infraestrutura própria de governança fora do repositório local.

### Evolução do exemplo para um contexto organizacional
Retomando o cenário em que o prompt já era tratado como artefato versionado da aplicação, agora ele ganha uma camada nova: circulação entre pessoas, revisão, ambientes e publicação. O desenvolvedor deixa de ser o único agente de mudança e passa a consumir um prompt que pode ter sido preparado, testado e aprovado por outras áreas. Isso viabiliza colaboração mais ampla, mas exige mecanismos claros de versão, permissão e distribuição. O prompt continua sendo parte do comportamento da aplicação, só que agora com operação compartilhada.

## Transcrição

**[00:01]** Bom, pessoal, até agora, o que eu mostrei aqui pra você, de forma geral, foi uma ideia básica de como que você pode organizar os seus prompts ali dentro do seu projeto, com controle de versão e tudo mais. Mas, uma coisa também que é comum, tá? E de diversas formas você vai acabar verificando que muitos projetos vão começar a utilizar, é que são repositórios de prompts, ou CMSs de prompts, ou outros nomes que você queira dar para isso, e eu vou tentar explicar isso aqui para você. O que acontece é o seguinte, da mesma forma que a gente pode armazenar esses prompts dentro do nosso projeto, a gente tem algumas situações que acabam sendo um pouco mais complexas. Por que eu estou dizendo isso?

**[00:55]** Porque, imagina que existe dois mundos aqui, tá? Deixa eu separar esses dois mundos pra deixar bem claro aqui pra você. O primeiro mundo... ao mundo de nós desenvolvedores, tá? Então, nós somos desenvolvedores e nós estamos aqui nesse nosso mundo onde a gente cria as nossas aplicações, a gente gerencia os prompts, muitas vezes quem criou os próprios prompts que a gente estava querendo eram nós mesmos desenvolvedores e tá tudo ok, tudo de boas aqui pra mim. Mas, eu também posso ter, e cada dia vai ficar mais comum, tá? Do que pessoas da área de produto, da área de prompt engineering, que virou cargo, de uma forma geral, dentro dessa profissão de trabalhar com prompts ou gerar os resultados finais que a gente precisa, você vai perceber que quem vai trabalhar muito com esses prompts, não vai ser mais nós desenvolvedores. Vão ser outras pessoas, outros colegas de trabalho. E aí, a coisa muda de figura. Por quê? Se não sou eu o desenvolvedor que está fazendo a alteração dos meus prompts, o que vai acontecer? Eu posso ter alguns caminhos. Quais são esses caminhos? Eu posso dar acesso ao Git para essa galera, elas fazem o clone do repositório, E daí, altera e beleza. Eu acredito que em muitos desses contextos, isso aqui pode não funcionar e também não fazer sentido. Porque muitas dessas pessoas aqui, elas só estão procurando uma coisa, é entender

**[02:53]** Como que esse prompt funciona e como eu consigo melhorar esse prompt? Como que eu consigo avaliar esse prompt? Como que eu consigo garantir que esse prompt não está gastando muito dinheiro? Como que eu consigo garantir que esse prompt está gerando o resultado certo? Como que eu consigo garantir que esse prompt está funcionando para determinado modelo? Então, se você olhar aqui, são mundos diferentes. e com momentos diferentes. Então, pode ser que você caia em projetos que simplesmente existam pessoas que trabalhem nessa área. Agora, da mesma forma como essas pessoas aqui podem estar trabalhando com o Git, existem outras soluções de mercado que nos permitem trabalhar e fazer com essa gestão de Prompts.

**[03:42]** E aí, a coisa muda um pouco de figura. Por que eu estou dizendo isso? Porque são serviços onde esses prompts não são gerenciados no nosso repositório Git. E nós, desenvolvedores, não temos, entre aspas, acesso a esses prompts. Muitas vezes a gente nem tem as permissões para acessar, dependendo da situação, dependendo do contexto. Mas aqui, então, eu posso ter, basicamente, sistemas de terceiro ou soluções em nuvem para fazer essas gestões. Então, nessas gestões remotas, vou colocar aqui como se fosse uma gestão remota, eu posso ter, simplesmente, versionamento, essas ferramentas, tá? Mas, muitas vezes, a forma de como isso é gerenciado é num formato como se fosse um CMS, sabe? Um Content Management System, como se fosse um WordPress da vida. Ou seja, eu posso ter uma equipe de várias pessoas e elas acabam colaborando. Uma edita, outra revisa, outro roda diversos testes para ver se deu muito bom ali, se aquele prompt melhorou.

**[04:59]** Aí outra pessoa fala, ok, isso aqui está em ambiente de desenvolvimento, quando a gente estiver em homologação, está em homologação, quando for para a produção, vai para a produção. A gente quer fazer um teste AB, ou seja, testa uma versão assim, outra versão assim e vê o que funciona melhor. Então, se você perceber, aqui a gente não está falando mais apenas de prompt. A gente está falando aqui em todo um ecossistema controlado para fazer a gestão de prompts e que essa gestão não faz parte da minha função como desenvolvedor. E é por isso que, nesses casos, existem soluções que acabam fazendo esse tipo de coisa. Então, a gente tem soluções como a LangSmith, que é o que eu vou mostrar aqui pra vocês. Basicamente, eles vêm do próprio ecossistema da LangChain. É uma ferramenta proprietária. A maioria dessas são a realidade. Tem a LangFuse, se não me engano, ela é open source. Mas a grande pegada aqui não é a ferramenta que eu quero mostrar para vocês, mas sim para vocês entenderem a ideia. Porque essa ferramenta, por exemplo, como a LangSmith, ela não serve apenas para gestão de prompt.

**[06:14]** Ela serve para uma pancada de outras coisas, inclusive a parte de observabilidade e tudo mais, de tracing, que é super importante, inclusive, para nós desenvolvedores, para ver performance e tudo mais. Mas ela também serve para gestão de prompts. A gente tem também, por exemplo, o prompt layer, que também faz coisas parecidas, desde a parte de evaluation, desde a parte de colaboração e tudo mais. Então, essas ferramentas também têm um SDK, E com esse SDK, o nosso sistema pode chegar e baixar esse prompt e utilizar dentro dos nossos sistemas. Beleza? No próximo vídeo, eu quero percorrer com você rapidamente com o Hub. do Langsmith. E daí a gente vai conseguir entender um pouco melhor como é que isso funciona e depois a gente vai entrar na interface do Langsmith, a gente vai brincar um pouco ali com os Prompts e daí eu vou mostrar pra você como que a gente consegue criar o nosso Prompt, publicar o nosso Prompt, como que a gente consegue baixar o nosso Prompt e utilizar esses nossos Prompts. Beleza? Então vamos nessa!

---

← [Exemplo com PR e outras considerações](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a10-exemplo-com-pr-e-outras-consideracoes.md) · [Langsmith Prompt Hub](../m06-gestao-e-versionamento-de-prompt/fc06-m06-a12-langsmith-prompt-hub.md) →
