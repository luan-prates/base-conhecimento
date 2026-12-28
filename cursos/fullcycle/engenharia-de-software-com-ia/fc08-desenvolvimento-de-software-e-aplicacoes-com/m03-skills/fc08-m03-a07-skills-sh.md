---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Skills"
aula: 7
titulo: "Skills.sh"
duracao: "08:35"
status: transcrita
conteudo_id: 17526
video_id: "529c07c1-25af-4954-a524-60194f2d0122"
temas: []
---

# Skills.sh

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Skills](fc08-m03-skills.md)

← [Skills oficiais da Anthropic](../m03-skills/fc08-m03-a06-skills-oficiais-da-anthropic.md) · [Skills em workflows](../m03-skills/fc08-m03-a08-skills-em-workflows.md) →

## Resumo da plataforma

### skills.sh como diretório instalável de Skills
`skills.sh` organiza Skills em um diretório consumível por diferentes agentes e IDEs, em vez de deixá-las presas a uma única ferramenta. Isso importa porque padroniza descoberta, instalação e reaproveitamento de Skills em ambientes como Cursor, Codex e outros clientes compatíveis. A utilidade prática está em transformar Skills em artefatos distribuíveis: você encontra, instala e aplica instruções especializadas sem reescrever o mesmo contexto em cada agente.

### Descoberta e popularidade das Skills
O diretório expõe mecanismos de busca e ranking, incluindo o comando `findSkills` e leaderboards com tendências e itens mais usados. Esses indicadores não definem qualidade por si só, mas ajudam a localizar Skills relevantes e a perceber quais padrões de uso estão ganhando adoção. Em um ecossistema com muitas opções, descoberta eficiente reduz o custo de seleção e acelera experimentação.

### “Quando aplicar” como parte central da Skill
Retomando a ideia de Skills como instruções carregadas sob demanda, o campo de aplicação explicita os gatilhos que justificam o carregamento da Skill. Em uma Skill de React ou Next.js, esses gatilhos podem incluir criação de componentes, páginas, data fetching client-side, revisão de performance, refatoração e otimização de bundles ou load times. Essa seção é crítica porque delimita contexto de uso e evita ativação genérica demais, que desperdiça contexto e reduz assertividade.

### Regras e referências anexadas à Skill
Uma Skill pode incorporar regras operacionais e também apontar referências documentais que o agente consulta quando necessário. No exemplo de React, aparecem tópicos como waterfall, bundle size, server-side performance, client-side data fetching e rerender optimization, que funcionam como critérios de decisão e foco técnico. A combinação entre instrução resumida e documentação complementar permite manter a Skill enxuta sem perder profundidade.

### Skills grandes, Skills pequenas e mudança de comportamento
Nem toda Skill precisa ser extensa para ser útil. Algumas concentram bastante conteúdo e cobrem uma metodologia inteira; outras são pequenas e ainda assim alteram o comportamento do agente apenas por serem carregadas. A diferença relevante não é o tamanho em si, mas o quanto a Skill consegue orientar decisões recorrentes com precisão suficiente para aquele contexto.

### Skill de TDD como codificação de metodologia
A Skill de TDD encapsula práticas como criar primeiro um teste que falha, respeitar exceções explícitas e seguir o ciclo red-green-refactor. Em vez de repetir instruções manuais a cada tarefa, o agente passa a operar com a metodologia já codificada em Markdown. Isso reduz ambiguidade operacional e torna o uso de TDD mais consistente em criação de features, bug fixes, refactorings e mudanças de comportamento.

### `skill.md` como arquivo mínimo da Skill
O arquivo `skill.md` é a unidade principal e mínima para uma Skill existir. Ele não é apenas uma descrição externa do recurso: é o conteúdo que o agente efetivamente carrega e lê para orientar sua execução. Quando a Skill é simples, esse único arquivo pode conter toda a instrução necessária.

### Referências adicionais carregadas on-demand
Quando a Skill cresce em especialização, `skill.md` passa a funcionar como núcleo resumido, enquanto documentos auxiliares ficam disponíveis como referência complementar. O agente consulta esses materiais sob demanda, apenas quando a tarefa exige mais detalhe. Essa estrutura preserva economia de contexto e evita inflar o arquivo principal com conteúdo que nem sempre será necessário.

### Especialização por variação de domínio
A presença de variantes como TDD Workflow, Laravel TDD e Django TDD mostra que uma mesma prática pode ser refinada por stack ou framework. O padrão geral de TDD permanece, mas a Skill adapta convenções, fluxo e decisões ao ambiente técnico específico. Isso reforça o princípio já discutido de que Skills ganham valor quando aproximam orientação abstrata de contexto real de execução.

## Transcrição

**[00:01]** Bom pessoal, um outro camarada que eu recomendo demais que vocês deem uma olhada é esse projeto aqui. Esse projeto chama skills.sh. E ele tá muito ligado, principalmente, com a galera ali da Vercel, tá? Então, a ideia é ter um cara que te ajuda a gerenciar Skills. Ou seja, ele é um diretório de Skills, onde você pode, através de um comando, instalar as Skills no seu computador, independente da IDE ou do agente. Então, se você olhar aqui, tem Cursor, tem Cloud, tem o...

**[00:46]** o AntiGravity, tem o GitHub Compilers, tem o Codex, tem um monte de caras aqui, né? Então, a ideia principal é como que eu consigo fazer com que essas skills sejam aplicadas nesses caras. Agora, é bacana porque existe essa iniciativa, tá? Mas o que eu acho mais interessante é que Existe uma skill que você pode utilizar no próprio comando onde você consegue buscar as skills também, que é o findSkills. Mas o que acontece aqui se você perceber é o seguinte, eles têm alguns leaderboards, ou seja, basicamente eles têm uma forma de... eles têm aqui 49 mil caras aqui, ele coloca os trendings de 24 horas ou hot, que são as que mais estão sendo chamadas e coisas desse tipo. Provavelmente na hora que você acessar esse vídeo, talvez esses números ou até o design do site esteja diferente, etc. Mas o que eu acho que é importante aqui é o conceito, tá? Por que eu estou dizendo isso? Porque aqui você vai perceber que existem diversas skills e aí grande parte dessas skills que você vai encontrar aqui, eu acredito que é muito para a parte de desenvolvimento também, tá? Então, por exemplo, cara, eu quero trabalhar com boas práticas aqui com React, tá? Sendo da Versal, por exemplo. Então, quando eu clico aqui, olha que ele traz, que interessante, quantidade de instalações essa semana e aqui, ele vai trazer aqui quando esse cara deve ser aplicado. E guarde bem esse nome, tá? Quando esse cara vai ser aplicado. Quando aplicar. Porque é um ponto crítico na hora que a gente for criar as nossas skills. A gente vai ver isso de uma forma bem profunda hoje, inclusive, tá? Então, o que acontece?

**[02:41]** Quando que a IA tende a aplicar essa skill? Quando você está escrevendo um novo componente do React ou Next.js, uma página do Next.js, quando você está implementando um data fetching, client-side, revisando código com problemas de performance, refatorando uma aplicação React ou Next.js, ou otimizando bundles ou load times. E aqui, ele traz, basicamente, quais são regras que acabam impactando, que a skill vai ter que utilizar, quais são as referências que a skill está dando aqui para a gente. Então, eliminar waterfall, bundle size, isso aqui é crítico, aqui o server-side performance, client-side data fetching, rerender optimization, Rerendering, Performance Medium, JavaScript, etc. Como, quando usar. E aqui tem...

**[03:40]** documentos que são feitos como referência, que a IA pode ler na hora que ela está trabalhando melhor com essa skill. Então, o que acontece? Isso aqui que você está vendo é uma skill, mas você vai perceber que nós temos skills que são grandes, Certo? E às vezes a gente tem Skills que são super pequenas, que fazem também que o comportamento do agente mude só pelo fato de ele ter carregado esse cara aqui, tá? Então, aqui é um exemplo aqui de Skills pra gente trabalhar. Vou pegar outro cara aqui que é interessante, que eu tinha visto, pera um pouquinho... Ah, em perceba você consegue ver, tá vendo o docx da Antropic que a gente acabou colocando, a Debugging, que é também um outro repositório que eu vou mostrar aqui pra vocês, mas por exemplo...

**[04:36]** Olha só que interessante! Test Driven Development, ou seja, TDD. Então, se eu clicar aqui, imagina que você quer programar e fazer com que o agente siga práticas de TDD. Então, quando você vai usar? Quando você vai criar uma nova feature? Quando você vai fazer um bug fix? Quando você vai fazer um refactoring? Quando você vai ter uma mudança de comportamento? Exceções. e etc. E aqui ele tem as iron laws, né? No production code without a failing test first. Então, ou seja, se eu estou trabalhando ali, eu não vou criar nenhum código antes de eu começar a fazer um teste falhar. E aqui tem as exceções e aqui ele começa a trazer aquele conceito do red-green refactor do TDD, né? Aqui ele criou um diagrama mermaid que não está obviamente renderizando aqui, e aqui ele está explicando como é que funciona o REG, quais são os requirements, como é que isso aqui funciona, como é que o código passou... Então, basicamente, ele está trazendo aqui a metodologia de forma para você trabalhar com TDD. Então, imagina que você trabalha com TDD, você desenvolve sua aplicação utilizando TDD, Mas, imagina o tempo todo você tendo que ficar falando pra IA. Ah, cria esse teste primeiro, depois você criar esse teste, vê se ele passa, ou use o TDD dessa forma, mas, cara, isso é extremamente abrangente e, às vezes, ambíguo. Então, o que acontece aqui é...

**[06:11]** Quando você tem uma skill que tem esses tipos de conteúdo, checklist, quando você está emperrado aqui, quando você está stuck, o que você tem que fazer, informação com debug, rules, isso aqui, galera, é o arquivo de uma skill, é um markdown somente para você saber. Então, você pode olhar aqui que esse cara aqui é o skill.md. é o arquivo principal e mínimo para existir uma skill, tá? Então, o que eu estou lendo aqui não é uma descrição sobre o que é essa skill. Isso aqui é a skill que eu estou falando aqui para vocês, tá? Então, é isso que o agente, quando ele sentir que vai trabalhar com TDD, ele vai carregar e vai ler esse markdown aqui. Então, isso aqui é uma skill de um arquivo. Basicamente, esse cara aqui para vocês. Agora, por exemplo, quando, se eu não me engano, foi o React Best Eu tenho o skill.md, mas, se eu não me engano, ele tinha outras referências que foram feitas aqui. Por quê? Porque esse arquivo inicial de skills.md tem que ser o resumo da skill ou a própria skill. Mas conforme a gente vai, como se diz, especializando cada vez mais skill, o que acontece?

**[07:29]** você vai passando conteúdos a mais de referência que a IA também pode ler on-demand somente quando ela precisar ali pra gente, tá? Então, isso aí é importante ali pra você saber. Então, esse agents skills.sh vale a pena você dar uma olhada e a gente vai instalar também uma skill em relação a isso somente pra você ver como é que é a experiência aqui no computador e tudo mais. Mas, somente para a gente lembrar, provavelmente eu vou querer botar aqui a do TDD. Eu vou deixá-la até aqui selecionada para a gente. Tem TDD Workflow, tem um monte aqui, tá vendo? Laravel TDD. A gente começa a olhar TDD Guide, Django TDD. Como é que eu trabalho com TDD usando Django? Então, se você olhar aqui, tem muita coisa referente a TDD e, obviamente, mostra a quantidade de instalações. Então, aí você também vai olhando como é que essas coisas funcionam. Então, no próximo vídeo, a gente vai olhar outro repositório, daí a gente vai para a minha IDE e daí a gente vai começar a brincar, ver os arquivos e tudo mais.

---

← [Skills oficiais da Anthropic](../m03-skills/fc08-m03-a06-skills-oficiais-da-anthropic.md) · [Skills em workflows](../m03-skills/fc08-m03-a08-skills-em-workflows.md) →
