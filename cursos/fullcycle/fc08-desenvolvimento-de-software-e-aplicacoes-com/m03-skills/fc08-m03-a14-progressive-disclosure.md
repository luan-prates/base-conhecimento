---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Skills"
aula: 14
titulo: "Progressive disclosure"
duracao: "07:20"
status: transcrita
conteudo_id: 17542
video_id: "1b00ce3d-c4a2-483e-b019-69875f040deb"
temas: []
---

# Progressive disclosure

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Skills](fc08-m03-skills.md)

← [Página gerada com a Skill da Full Cycle](../m03-skills/fc08-m03-a13-pagina-gerada-com-a-skill-da-full-cycle.md) · [Conditional details](../m03-skills/fc08-m03-a15-conditional-details.md) →

## Resumo da plataforma

### Progressive Disclosure
Progressive Disclosure é a estratégia de fazer o agente ler apenas o que precisa no momento em vez de carregar toda a documentação de uma vez. Em Skills, isso reduz consumo de tokens, evita ruído de contexto e melhora a precisão da leitura. A ideia central já aparecia no uso de `skill.md` com referências sob demanda; aqui o foco está em como estruturar esse comportamento como padrão explícito de organização.

### High-Level Guide com referências
Um High-Level Guide concentra no `skill.md` uma visão geral curta e aponta para arquivos especializados quando o agente precisa se aprofundar. Retomando o cenário do design system já usado antes, o arquivo principal não tenta conter toda a especificação de layout, states ou models; ele funciona como índice operacional. Essa divisão preserva o contexto principal enxuto e transfere detalhes para referências carregadas apenas quando a tarefa exige.

### Carregamento em camadas da Skill
A Skill opera em camadas: primeiro entra o front matter com descrição resumida, depois o conteúdo principal, e só então os arquivos complementares relevantes. Esse fluxo é importante porque transforma a documentação em uma estrutura navegável, não em um bloco monolítico de texto. O agente começa com sinais suficientes para decidir se a Skill se aplica e aprofunda a leitura apenas após a ativação.

### Skills orientadas a múltiplos domínios
Nem toda Skill representa apenas uma área técnica específica, como um design system. Em contextos corporativos, uma única Skill pode servir como ponto de entrada para vários domínios, como billing, CRM, certificados e vendas. Nesse formato, o arquivo principal funciona quase como um catálogo de regras de negócio e regras técnicas, encaminhando o agente para o documento correto conforme o domínio envolvido na solicitação.

### Referências por domínio como mecanismo de roteamento
Quando a Skill lista seções como `billing`, `CRM`, `Student Certificates` e `Sales`, ela está implementando roteamento de contexto. O agente não precisa inspecionar toda a base documental para descobrir onde estão as regras aplicáveis; a própria Skill informa onde procurar. Isso torna a navegação mais determinística e reduz chamadas exploratórias desnecessárias a arquivos e ferramentas.

### Uso de pseudocódigo e comandos para localizar contexto
Além de linguagem natural, a Skill pode incluir pseudocódigo ou comandos concretos para acelerar a busca por arquivos relevantes. Um exemplo é instruir o agente a executar `grep -i billing` para localizar rapidamente documentos relacionados a billing dentro da plataforma. Esse recurso é útil quando a estrutura do repositório é grande ou quando a descoberta por tentativa e erro geraria muitas operações intermediárias.

### Dosagem entre linguagem natural e instruções operacionais
Comandos e pseudocódigo ajudam, mas não devem transformar a Skill em um fluxo rígido de `if-else` escrito em texto. A Skill continua sendo um artefato de orientação para modelos, então precisa equilibrar clareza semântica com instruções acionáveis. O ponto de equilíbrio é usar comandos onde eles reduzem ambiguidade ou custo operacional, mantendo a maior parte da intenção descrita em linguagem natural.

### Aplicação em monorepos e sistemas segmentados
Domínio, nesse contexto, não significa apenas domínio de negócio. Também pode representar áreas distintas de um sistema, módulos independentes ou partes de um monorepo com pouca sobreposição entre si. Nesses casos, Progressive Disclosure permite que a Skill carregue contexto apenas da fatia arquitetural relevante para a tarefa atual, em vez de contaminar a janela de contexto com documentação de áreas não relacionadas.

### Filtragem prévia para reduzir tool calls
Uma Skill bem estruturada pode orientar o agente a gerar filtros antes de começar a ler arquivos individualmente. Em vez de encadear `ls`, `cat`, `grep` e `read` de forma exploratória, o agente executa um comando mais direcionado e já obtém a lista de documentos relevantes. Isso reduz tool calls, economiza tokens e encurta o caminho entre a intenção da tarefa e o contexto realmente necessário.

### Estruturar Skill é uma decisão de arquitetura
Criar uma Skill não é apenas escrever um `skill.md`; é decidir como o conhecimento será particionado, descoberto e carregado. A qualidade dessa estrutura afeta diretamente custo, reutilização e assertividade do agente. Quando a Skill separa visão geral, referências especializadas e mecanismos de busca contextual, ela deixa de ser documentação passiva e passa a funcionar como interface de navegação para o conhecimento do projeto.

## Transcrição

**[00:01]** Bom, pessoal, e agora, ainda falando, obviamente, sobre Skills, mas você vai ver que isso tem um pouco a ver, inclusive, com outros aspectos que a gente tem na hora que a gente está trabalhando com o desenvolvimento com o IA, em relação a algo chamado de Progressive Disclosure, tá? O que isso significa, no final das contas? é, basicamente, o seu modelo, o seu agente começar a ler os arquivos conforme ele precisa, ao invés de ele ler tudo de uma vez. E, basicamente, essa é a principal essência que nós temos em relação às nossas skills. E muito disso também pode ser aplicado o AgentsMD, o Cloud.md, mas eu vou separar uma parte só para falar sobre isso daqui a pouco aqui também, tá? Quando a gente está falando sobre Progressive Disclosure Patterns aqui, na documentação da Antropic, eles são bem enfáticos sobre três padrões claros para que você consiga organizar a forma de como você vai criar suas Skills. Então, basicamente, eles separam em três partes. A primeira parte é chamada de High-Level Guide com Referências. Então, o que isso significa? A gente usou isso na hora que a gente estava falando do Full Cycle Design System. Então, basicamente, eu tenho o meu arquivo skill.md, E dentro do meu Skill MD, eu tenho ali uma parte, uma seção falando, olha, para layout de página, veja essa especificação nesse arquivo aqui. Para states, model, veja esse arquivo aqui. Então, de forma geral, o que acontece? A sua skill vai dar uma visão geral de tudo que tem ali, ou seja, dentro ali das

**[01:53]** do conteúdo que ela tem no arquivo principal de Skill MD, e conforme o agente precisa e vê que ele precisa explorar mais, ele vai automaticamente ler. A grande sacada, na realidade, de trabalhar com Skills é exatamente essa, porque a Skill tem um mecanismo estruturado para fazer com que esse fluxo funcione de uma forma mais organizada, porque a skill realmente é carregada, ela tem realmente aquelas partes, ela tem o front matter que é carregado um pouquinho só na descrição. Quando é feita a chamada em cima dela, aí sim ela começa a ler as partes que fazem sentido e ela vai se aprofundando.

**[02:38]** Por outro lado, o que acontece? Muitas vezes a gente acaba tendo skills num contexto um pouco diferente, porque aqui, se você pensar bem, é um high level. Eu estou falando de uma documentação específica de um design system de uma parte aqui do meu sistema. Por outro lado, A gente pode ter Skills que acumulem mais conteúdo, mas esse tipo de conteúdo são de outros domínios, ou seja, tem múltiplos domínios dentro da mesma Skill. Então, eu vou dar um exemplo aqui, por exemplo, uma Skill na Full Cycle. Então, eu tenho aqui, Full Cycle Domain Rules. Então, na skill principal, o que acontece? Simplesmente, é basicamente quase que fosse uma referência, tá? Então, tem ali, ó, Available Business Rules and Technical Rules. O que isso significa? Que eu vou falar, olha, para billing, ou seja, para pagamento de process payment, billing, invoices, gateway integration, payment methods, você vai ver esse documento aqui. Para CRM, você vai ver esse. Para Student Certificates, você vai ver esse. Para Sales, você vai ver esse. E é uma pegadinha, uma parada muito bacana que a Antropica acaba inclusive colocando, mas depois eu vou dar uma outra dica inclusive em relação a...

**[04:00]** o ponto de exclamação e backtick, tá? Mas, basicamente, você pode dar para ela o pseudo-código ou, inclusive, o código de como ela consegue achar isso mais rapidamente. Ou seja, ele dá um grep "-i", billing, e aí ele vai trazer exatamente qual é o arquivo que está lá dentro da plataforma com esse nome de billing para ficar mais fácil esse tipo de leitura, tá? Muitas vezes, é muito comum a gente fazer, inclusive, a IA executar comandos ou, inclusive, você colocar ali pseudocódigos para que ela consiga ter uma compreensão melhor, ao invés de você colocar ali utilizando sempre linguagem natural. É importante, muito importante, você conseguir dosar isso, porque senão a sua skill acaba virando também um monte de if-else e já não tem mais linguagem natural, basicamente, o que você está fazendo é programando em inglês, programando em português, tá? Mas aqui é uma forma de o quê? A skill vai agir diferente, ela vai agir em diferentes tipos de domínio dentro de uma mesma organização.

**[05:13]** E o ponto mais importante aqui é que isso aí é compartilhável, ou seja, eu posso acabar utilizando em diversos tipos de projetos. E somente para dar uma dica aqui para você é, às vezes, quando a gente está falando em domínio específico, eu não estou falando somente em domínios da empresa em relação aos domínios de negócio. Eventualmente, eu posso ter domínios referentes a áreas diferentes do meu sistema. Ou, às vezes, eu tenho um monohapping gigante com momentos e pedaços totalmente separados do meu sistema e, eventualmente, eu quero fazer com que a skill vá fazendo a leitura do contexto baseado naquela parte que ela está precisando naquele momento. Isso é muito importante porque evita o consumo de token desnecessário. E uma coisa interessante é, você pode colocar Billing, você faz a referência de Billing, você pode passar os comandos ali e ela já pode gerar um filtro para você, ela mesma gera um filtro, de todos os documentos que têm a ver com Billing. Então, ela mesma já consegue fazer o próprio filtro para evitar com que ela leia, inclusive, arquivos que ela não precisa. Ou a mesma, ou às vezes ela fica fazendo um monte de chamada de ferramenta.

**[06:38]** Então, ela vai lá, dá um ls, depois ela dá um cat, depois ela faz um grep, depois ela faz isso, depois ela dá um read. Eventualmente, você pode passar um comando para ela, ela executa e ela já tem os arquivos ali na mão dela de uma forma muito mais fácil, tá? Então, isso aí vale a pena você conseguir pensar na hora de você estruturar sua skill. Então, perceba, é muito simplório você falar que criar uma skill é simplesmente criar um arquivo skill.md e escrever as coisas. Mas perceba que tem estratégias para você fazer essa criação. Para esse vídeo não ficar muito grande, vou fazer uma continuação em seguida aqui.

---

← [Página gerada com a Skill da Full Cycle](../m03-skills/fc08-m03-a13-pagina-gerada-com-a-skill-da-full-cycle.md) · [Conditional details](../m03-skills/fc08-m03-a15-conditional-details.md) →
