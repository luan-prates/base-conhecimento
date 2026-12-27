---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Projeto prático"
aula: 2
titulo: "SKILL.md e Referencias"
duracao: "05:03"
status: transcrita
conteudo_id: 17967
video_id: "27d58fe4-7b6d-4194-ace0-ed68a200cbf7"
temas: []
---

# SKILL.md e Referencias

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Projeto prático](fc09-m07-projeto-pratico.md)

← [Criação da Skill e Entrevista](../m07-projeto-pratico/fc09-m07-a01-criacao-da-skill-e-entrevista.md) · [Scaffolding e scripts na skill](../m07-projeto-pratico/fc09-m07-a03-scaffolding-e-scripts-na-skill.md) →

## Resumo da plataforma

## Escopo da skill no back-end
Uma `skill.md` pode ser deliberadamente limitada a uma parte do sistema quando o projeto é maior que um único componente. Aqui, o foco fica restrito ao back-end, mesmo que a aplicação também tenha front-end e esteja organizada em monorepo. Essa delimitação reduz ambiguidade para o agente e evita que regras arquiteturais de um contexto contaminem outro. Em vez de tentar governar o sistema inteiro com um único documento, a skill passa a orientar com precisão o espaço onde ela realmente precisa atuar.

## Arquitetura tática como instrução operacional
Retomando a base de `skill.md` já definida anteriormente, o valor novo aqui está em transformar Clean Architecture com DDD tático em instruções acionáveis para geração de código. A skill não fica no nível conceitual; ela explicita camadas como domínio, aplicação/use cases, infra e `composition root`, além do papel de cada uma no fluxo da requisição. Isso dá ao agente um mapa operacional para decidir onde criar arquivos, onde resolver dependências e onde conectar o mundo externo. Quanto mais concreta for essa organização, menor a chance de a IA improvisar uma estrutura incompatível com o projeto.

## Regras de importação entre camadas
As dependências entre camadas precisam ser escritas como restrições explícitas, não apenas assumidas. O domínio não pode importar `use case`, `infra` ou `config`, e a camada de aplicação importa somente do domínio; regras desse tipo impedem inversões indevidas de dependência durante a geração. Em uma skill, essas restrições funcionam como guardrails arquiteturais: elas orientam o agente antes do erro, em vez de apenas documentar a arquitetura depois. O efeito prático é preservar isolamento de responsabilidades e manter o desenho coerente ao longo da evolução do código.

## Esqueleto de pastas e fluxo de criação
Um esqueleto claro de pastas e arquivos reduz o custo de decisão do agente em cada tarefa. Quando a skill mostra o fluxo da requisição e também apresenta a estrutura física do projeto, ela conecta arquitetura lógica com organização concreta do repositório. Isso facilita a criação incremental porque o agente deixa de inferir onde cada artefato deveria nascer. A estrutura vira parte da execução, não apenas da documentação.

## Regras invioláveis como contrato do projeto
Um conjunto de regras invioláveis transforma preferências em contrato. Em vez de depender de interpretação contextual a cada geração, o agente recebe um bloco fechado de decisões que define como as coisas devem funcionar no projeto. Esse formato é útil quando há convenções que não podem ser flexibilizadas, como responsabilidades por camada, nomenclatura e limites de acoplamento. A consequência é uma produção mais previsível e menos sujeita a deriva arquitetural.

## Exemplos curtos e referências profundas
Exemplos pequenos dentro da `skill.md` servem para ancorar a aplicação das regras sem inflar o documento principal. Uma entidade rica, o uso de `value objects`, a forma de um `use case`, a estrutura de um `handler` e os sufixos de arquivos aparecem como amostras suficientes para orientar a geração inicial. O aprofundamento não fica no arquivo principal: ele é deslocado para referências específicas. Essa separação mantém a skill legível e, ao mesmo tempo, preserva acesso a detalhes quando eles forem necessários.

## Responsabilidade de validação por camada
A validação precisa ser distribuída conforme a responsabilidade arquitetural de cada camada. Em vez de tratar validação como uma regra genérica, a skill indica quem valida o quê e em qual ponto do fluxo isso acontece. Essa definição evita duplicação, omissão e mistura de regras de negócio com checagens de borda. Para o agente, isso reduz decisões implícitas e melhora a consistência entre `queries`, `use cases` e componentes de entrada.

## Índice de referências e Progressive Disclosure
O índice de referências organiza conhecimento complementar para consulta sob demanda. Em vez de concentrar toda a modelagem de domínio, tratamento de erro, hierarquia e demais detalhes em um único `skill.md`, o documento principal aponta para arquivos especializados que a IA acessa conforme a necessidade. Esse uso de Progressive Disclosure melhora custo de contexto: o agente carrega primeiro as regras gerais e só expande para documentos profundos quando a tarefa exigir. O resultado é um núcleo curto, com cerca de 400 linhas, mas conectado a uma base de conhecimento mais ampla.

## Skill curta, base extensa
Uma `skill.md` curta não significa pouca orientação; significa que a orientação principal foi separada do conteúdo de referência. O documento central concentra regras gerais e um índice navegável para os demais arquivos, o que equilibra clareza e profundidade. Esse desenho é mais sustentável do que um arquivo único e gigantesco, porque facilita manutenção e consulta seletiva. Para o agente, a combinação de resumo operacional com referências modulares tende a produzir decisões mais consistentes.

## Limite da skill dentro do Harness Engineering
Retomando a ideia de que a skill é a camada operacional de orientação, ela resolve uma parte importante do problema, mas não garante tudo sozinha. Há falhas que surgem da própria inferência da IA e exigem mecanismos complementares, como `gates` e `scaffolding`, já introduzidos anteriormente no capítulo. A skill orienta; os `gates` verificam; o `scaffolding` restringe e acelera a criação dentro de trilhos já preparados. O sistema de controle fica mais robusto quando esses elementos trabalham em conjunto.

## Transcrição

**[00:01]** Bom, pessoal, seguinte, partindo dali, eu tenho essa minha skill que eu criei e eu queria só passar aqui com vocês rapidamente para vocês terem uma ideia de como que, o que ela tem e como é que ela foi criada e etc. Basicamente, eu pedi para ela criar uma arquitetura meio que focada na parte de Clean Architecture com DDD na parte mais tática, não naquela parte mais de definições. E o ponto importante aqui é que essa skill vai tomar conta apenas do back-end da minha aplicação. A nossa aplicação vai ser uma aplicação que vai ter um back-end, um front-end e um mono-repo, na realidade. E aqui eu só queria, eu fiz com que a minha skill focasse especificamente aqui no nosso back-end.

**[00:49]** Então, o que acontece aqui? Aqui eu estou trazendo, pedi para ela trazer... a ideia das camadas de como que funciona, tem as regras de negócio, eu tenho a minha camada de aplicação e use cases, aí eu tenho o mundo externo que eu consigo falar, com os protocolos, bancos de dados e tudo mais, e eu tenho o meu composition root, que no final das contas é onde que inicia as chamadas, as resoluções principais das dependências e etc. E aí eu mostro qual que basicamente são os apontamentos, para as minhas pastas, para as minhas camadas, principalmente. Então, eu falo que o domínio nunca pode importar nada de um use case, infra e config.

**[01:36]** O use case, ele importa somente do domínio, nunca disso aqui. A infra nunca importa... Aqui eu criei algumas regras de apontamento para as camadas. Então, eu mostro meio que o fluxo da requisição. Aqui é uma outra forma, aqui também, para que você consiga entender qual que é a ideia... de como que vai ficar as pastas, os arquivos. Quando a sua aplicação acaba tendo um esqueleto, fica muito mais fácil para ele entender como que vai ser o processo de criação ali. E aqui tem regras de estrutura de pastas e aqui tem 19 regras invioláveis. Então ele tem aqui 19 regras que foram criadas de como que as coisas vão funcionar. Então, tem detalhes aqui que eles vão ajudar.

**[02:22]** E tudo isso foi feito baseado em uma entrevista, baseado em um projeto que eu já tinha. Então, eu não quero que você, nesse momento, gaste tempo tentando entender isso. Você vai ter acesso ao código-fonte, você pode brincar, melhorar e tudo mais. E aqui, ele dá pequenos exemplos de como que funciona, por exemplo, uma entidade rica, sem ficar precisando de getter, setter e etc. E aqui já fala, tudo que você quiser saber mais, você vai em referências. Então, eu dou alguns exemplos, value objects. Em um use case, como é que funciona? Como é que é um handler? E aqui é como que fica o sufixo e os nomes dos arquivos. E aqui é como que funcionam as validações, ou seja, de quem que é a responsabilidade de validar o quê em qual camada.

**[03:11]** Então, queries e como que eu faço daí para... o agente se auto-auditar. A gente vai falar isso depois, eu não quero falar disso agora aqui com vocês. E depois, aqui tem o índice de referências. Esse índice de referências, basicamente, tá aqui, ó. Então, tudo isso aqui são caras que a IA, ela pode acessar conforme ela vai desenvolvendo ali Progressive Disclosure, que vai ajudar ela a carregar conforme ela precisa. Ah, eu quero saber mais de modelagem de domínio. Então, tá aqui, ó. Modelagem de domínio, como é que funciona. Aí sim, é um arquivão com tudo sobre como que eu trabalho aqui com a modelagem e etc. Tratamento de erro, hierarquia, traz um monte de detalhe aqui. Mas perceba, isso aí ela vai poder consultar on demand. Por isso que o meu skill .md, ele é curto aqui, ele tem 400 linhas aqui de forma geral. Então, se você perceber, eu trago as regras gerais e depois faço um índice de referências, apontando para todos os arquivos ali para você conseguir dar uma olhada.

**[04:17]** Então, isso aqui já vai ajudar você muito, mas assim, muito, muito mesmo, na hora que o agente vai seguir no seu processo de desenvolvimento. Agora, novamente, isso aqui resolve muita coisa, mas a gente vai entender que conforme a gente vai entrando e vai se aprofundando mais em Harness Engineering, não é apenas uma skill que vai conseguir garantir, né? Ou simplesmente resolver alguns problemas que simplesmente a IA infere. Por isso que a gente vai depois entrar em gates, a gente vai entrar na parte de scaffolding e a gente vai seguindo a partir dali. Fechou? Então, vamos nessa.

---

← [Criação da Skill e Entrevista](../m07-projeto-pratico/fc09-m07-a01-criacao-da-skill-e-entrevista.md) · [Scaffolding e scripts na skill](../m07-projeto-pratico/fc09-m07-a03-scaffolding-e-scripts-na-skill.md) →
