---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Fundamentos"
aula: 10
titulo: "Criando arquivo CLAUDE.md global"
duracao: "08:58"
status: transcrita
conteudo_id: 17651
video_id: "45cde807-c62a-4bf0-98b3-e71408980bb5"
temas: []
---

# Criando arquivo CLAUDE.md global

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Fundamentos](fc08-m07-projeto-pratico-workflow-base.md)

← [A fundação de IA que vamos implementar](../m07-projeto-pratico-workflow-base/fc08-m07-a09-a-fundacao-de-ia-que-vamos-implementar.md) · [Criando o sub CLAUDE.md do Nest.js](../m07-projeto-pratico-workflow-base/fc08-m07-a11-criando-o-sub-claude-md-do-nest-js.md) →

## Resumo da plataforma

### Escopo do `CLAUDE.md` global
Em monorepos, o `CLAUDE.md` global deve conter apenas regras, convenções e referências que valem para todos os subprojetos. O objetivo é evitar que o arquivo central absorva detalhes específicos de uma stack, serviço ou aplicação e desperdice janela de contexto com informação que nem sempre será usada. Tudo que for particular de um subprojeto, como NestJS ou front-end, deve ficar no `sub-CLAUDE.md` correspondente.

### Limite prático da geração automática
O `/init` do Claude Code consegue produzir uma base inicial útil, porque inspeciona estrutura, documentação e histórico do repositório. O problema não é começar com esse arquivo, mas aceitar sem revisão o que foi gerado. Em monorepo, a geração automática tende a incluir comandos, estrutura interna de frameworks e detalhes operacionais que parecem corretos, mas deveriam estar em arquivos locais de cada subprojeto.

### O que remover do arquivo global
Estrutura detalhada de projeto NestJS, comandos de desenvolvimento específicos, regras de testes ligadas a uma única aplicação e convenções modulares de um framework não pertencem ao arquivo global. Esses itens aumentam o custo de contexto e introduzem redundância, porque a IA já pode encontrá-los no diretório certo quando precisar atuar naquele subprojeto. O arquivo central fica melhor quando menciona a existência do subprojeto, sem descrever sua implementação interna.

### Estrutura mínima útil
Um `CLAUDE.md` global enxuto pode ter descrição do projeto, referência ao planejamento geral, visão de primeiro nível do repositório e artefatos arquiteturais compartilhados, como o diagrama C4 já definido anteriormente. Na estrutura do repositório, basta listar as pastas principais e sinalizar o estado de cada uma, como um front-end ainda não inicializado. Isso orienta priorização sem poluir o contexto com detalhes prematuros.

### Princípios transversais do monorepo
O arquivo global é o lugar certo para padrões que atravessam todo o repositório, como single responsibility, uso de TypeScript em modo `strict`, ênfase na pirâmide de testes e ferramentas de qualidade aplicáveis em mais de um subprojeto. Esses princípios funcionam como restrições permanentes para qualquer geração ou alteração de código. Se o monorepo passar a incluir tecnologias incompatíveis com alguma dessas decisões, o arquivo deve ser revisado.

### Convenções de Git e escopo de trabalho
Regras de branch, estratégia de integração e estilo de commit são globais porque afetam qualquer mudança feita no repositório. Definir `main` como branch estável, `dev` como branch de integração, além de categorias como `feature`, `bugfix`, `hotfix` e `docs`, reduz ambiguidade operacional. Também faz sentido registrar limites de escopo, como trabalhar em uma única feature, fix ou refactoring por vez e separar mudanças cosméticas de mudanças funcionais.

### Testes e documentação como exigência global
Quando a regra é “toda mudança precisa de testes”, ela pertence ao nível global porque independe do subprojeto específico. O mesmo vale para a exigência de documentação, desde que formulada como diretriz geral e não como instrução detalhada de uma stack. Esse tipo de orientação melhora consistência entre times, agentes e automações.

### `CLAUDE.md` como artefato mutável
Retomando a fundação de contexto já estabelecida, o `CLAUDE.md` não é um documento definitivo: ele deve ser refatorado conforme o projeto evolui e conforme os resultados obtidos com a IA ficam mais claros. Acrescentar, remover e reorganizar instruções faz parte do processo normal de manutenção. Tratar arquivos de contexto como código-fonte evita apego a versões “perfeitas” e favorece melhoria contínua baseada em uso real.

## Transcrição

**[00:00]** Nesta aula, nós vamos criar o CloudMD global do nosso projeto. E aqui nós vamos ter um devido cuidado, porque não é um CloudMD comum. Como nós temos um monorepo, ele deve ser um CloudMD capaz de absorver apenas o que é geral para todos os subprojetos que nós temos nesse monorepo. porque senão ele vai incorporar tanta responsabilidade que vai acabar impactando na nossa janela de contexto. Quaisquer detalhes nós vamos acrescentar nos subclouds MDs, como nós vamos ter um ali no NestJS. Eu fiz um experimento, como nós temos um projeto Greenfield, de usar o bar-init do Cloud Code para ele criar esse cloud.md.

**[00:53]** Ele não tem muita coisa, até mesmo aquela funcionalidade de ALF foi totalmente limada para que nós dessemos continuidade. Então ele vai tentar ver o que tem, ele vai analisar o que tem, ver o histórico de commits, ver documentação, mas ele acaba criando. Veja só, nós temos as sessões que foram inseridas, uma descrição do projeto no Project Overview, estrutura do repositório, Comandos de Desenvolvimento, Arquitetura e Patterns, Workflow de Desenvolvimento e Common Tasks. A princípio está ok, ele sempre vai acabar trabalhando dessa forma. Mas quando nós olhamos para esse arquivo, Ele começa bem falando do projeto, fala das stacks, ok, tem Docker Compose no meio, fala das features chave, mas aí já começa a acrescentar coisas desnecessárias, como a estrutura do NestJS Project. Isso aqui não deveria estar aqui, eu deveria apenas mencionar NestJS Project. Essa estrutura mais específica pode ficar no subcloud MD.

**[02:02]** Ele faria isso para o front-end, mas nós não temos front-end no momento. Aí ele vai colocar comandos. Todos esses comandos não deveriam estar aqui, porque eles vão impactar mais a janela de contexto. Eles deveriam estar dentro do subcloud.md, porque quando a IA precisar, ela vai lá no projeto e lê o subcloud.md. Aí tem questões aqui de Docker. Tudo isso aqui, em relação ao NestJS, poderia estar dentro do arquivo. Tudo. Testes... isso aqui também é questão do nest aí agora ele começa a colocar algumas coisas gerais a gente tem aqui a estrutura de um monorepo Tem a parte modular, isso aqui também é do nest, não deveria estar aqui, porque a forma como o nest trabalha pode também estar no subcloud md Banco de dados não tem problema, variável de ambiente também não deveria estar aqui Enfim, nós vemos que é um arquivo que parece que está bem construído, mas Tendo um olhar mais crítico, ele não está. Então nós devemos ter esse cuidado. Esse arquivo deve ser o menor possível. 200 linhas não é que seja muito, mas agregado ao outro CloudMD que nós vamos ter aqui, mais o do FrontEnd, depois outros projetos sendo adicionados. Imagina que você está iniciando a sua janela de contexto, agrega tudo isso. Às vezes tem informação redundante, informação desnecessária.

**[03:31]** Aqui, nesse monorepo, eu só posso ter nesse arquivo... Melhor, só posso, não é obrigatório. Mas a recomendação é que eu tenha o que é global. E aqui vai uma recomendação que às vezes eu vejo os desenvolvedores com dúvida ou inseguros. Ah, vou copiar o CloudMD desse outro projeto. Cuidado! Você só precisa colocar aqui o que é necessário para o seu projeto, para o seu workflow. Quer ver só como que a gente poderia configurar isso de uma maneira bem legal? O CloudMD que eu criei é muito menor. Ele tem apenas 58 linhas. Vamos acompanhar juntos o que ele tem. Ele vai ter a descrição, o apontamento para Na verdade, aqui é plan e aqui é plan também, que é o nosso planejamento geral. Quando eu vou falar da estrutura de repositórios, eu só menciono as pastas que estão no primeiro nível. Então, tem o sgs-project, que é a API com as tecnologias em questão.

**[04:34]** Tenho a pasta de docs e a pasta do front-end que não está inicializada, o que é importante porque a IIA não vai se importar com isso, não vai dar prioridade na hora de trabalhar com o planejamento das funcionalidades. Tenho o diagrama C4 que está presente aqui também. Que eu acabei pegando esse planejamento geral e apenas pedi pro Cloud criar Foi esse que eu mostrei lá na primeira aula Então isso aqui é importante também porque ele pode validar algumas coisas Então eu tenho os fluxos, o nest, o next de SQLFront vai fazer a chamada via REST para o ObjectStorage, enfim, tem todo o fluxo, aquele fluxo que nós tínhamos visto, mas aí eu tenho princípios, padrões, paradigmas únicos para todo mundo? Tenho. Posso trabalhar com single responsibility, cada modo, serviço ou função deveria ser claro e focado na sua responsabilidade Temos que trabalhar sempre no modo strict com TypeScript para trabalhar com o mais fortemente tipado possível, porque nós poderíamos desabilitar isso. Quero ter uma ênfase grande na pirâmide de testes. Qualidade de código com S-Link e Priori, que são duas tecnologias que podem trabalhar em ambos os lados. Se daqui a pouco tiver um outro projeto que é Java ou qualquer outra coisa, aí eu tenho que rever isso aqui. Nós temos que entender que esses arquivos são mutáveis.

**[06:03]** À medida que o projeto vai mudando ou você também vai vendo os resultados, você vê que isso aqui eu preciso acrescentar, isso aqui eu preciso tirar, isso aqui eu preciso refatorar. E tem também a ênfase aqui na parte da documentação. Parte do Git, isso aqui é óbvio, eu preciso de saber qual é a minha branch principal, quais tipos de branch que eu vou abrir para poder criar as minhas tarefas, branch de feature, bug fix, hotfix, docs, isso aqui trabalhando com o git workflow como que eu quero trabalhar com os commits, de forma curta mas descritiva o workflow vai ser git flow trabalhando com o main que é o estável e o dev que é o branch de integração que sempre vai espelhar ali no main, mas nós vamos iniciar todas as funcionalidades neles. Está descrito aqui. Em questão de testes, toda mudança precisa de testes, isso independente do projeto. E em questão de escopo, trabalhe apenas em uma feature ou um fix ou um refactoring de cada vez.

**[07:13]** não inclua essas mudanças cosméticas, formatação, rename, essas coisas no meio dessas features nós podemos fazer O commit depois, podemos focar nisso depois. Então você pode colocar uma série de limitações de scope. Pronto. Deu 50 linhas, 60 linhas. É o que nós precisamos. Toda vez que eu fizer qualquer coisa, ele vai carregar esses princípios. Aí qualquer questão específica fica no subcloud MD. Portanto, o que você deve fazer é seguir aquelas recomendações que o Wesley colocou. Veja que o Wesley fala que o que você deveria colocar, o que você deve colocar, poderíamos usar deveria ou deve, mas não como uma obrigação que você tem que colocar. Por isso, você precisa conhecer muito bem do projeto, de como você trabalha. São esses princípios gerais, mesmo no Monorepo. Você vai colocar nesse arquivo, e ele às vezes não está perfeito. Simplesmente aceite essa ideia que esse processo de perfeição é mais às vezes uma utopia que está na nossa cabeça. Nós vamos melhorando a nossa experiência a cada vez que nós vamos utilizando O ponto é esse, você precisa estar em constante avaliação dos resultados que você está obtendo, fazendo a refatoração nos seus prompts, nos seus arquivos de contexto, como você faz a refatoração também no seu código-fonte. Lembre-se disso, isso aqui também agora é um código-fonte que precisa ser reavaliado de tempos em tempos.

---

← [A fundação de IA que vamos implementar](../m07-projeto-pratico-workflow-base/fc08-m07-a09-a-fundacao-de-ia-que-vamos-implementar.md) · [Criando o sub CLAUDE.md do Nest.js](../m07-projeto-pratico-workflow-base/fc08-m07-a11-criando-o-sub-claude-md-do-nest-js.md) →
