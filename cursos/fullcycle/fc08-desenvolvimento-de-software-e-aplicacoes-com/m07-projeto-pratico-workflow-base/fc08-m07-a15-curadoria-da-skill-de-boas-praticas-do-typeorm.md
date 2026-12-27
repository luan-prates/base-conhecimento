---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Fundamentos"
aula: 15
titulo: "Curadoria da skill de boas práticas do TypeORM"
duracao: "08:49"
status: transcrita
conteudo_id: 17658
video_id: "e6d95763-f90d-4b3a-9924-ababc75c516e"
temas: []
---

# Curadoria da skill de boas práticas do TypeORM

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Fundamentos](fc08-m07-projeto-pratico-workflow-base.md)

← [Curadoria da skill de boas práticas do Nest.js](../m07-projeto-pratico-workflow-base/fc08-m07-a14-curadoria-da-skill-de-boas-praticas-do-nest-js.md) · [Confrontando rules e skills](../m07-projeto-pratico-workflow-base/fc08-m07-a16-confrontando-rules-e-skills.md) →

## Resumo da plataforma

### Instalação local e curadoria da Skill
Uma Skill de terceiros pode ser instalada por clonagem local, sem uso de link simbólico, para permitir curadoria e refatoração dentro do repositório. Nesse fluxo, o conteúdo relevante é mantido em `.claude`, enquanto pastas auxiliares como `.agents` podem ser descartadas se não fizerem parte da convenção adotada. O ponto central não é apenas “instalar”, mas transformar a Skill em um artefato compatível com a fundação de contexto do projeto.

### Problema de uma Skill monolítica
Uma Skill autocontida em um único `SKILL.md` com cerca de 600 linhas funciona, mas degrada a eficiência de uso porque concentra instruções, exemplos e regras em um bloco grande demais. Retomando os critérios de curadoria já definidos, o problema aqui não é qualidade do conteúdo técnico, e sim formato inadequado para carregamento seletivo. Quando a Skill não tem modularização, índice leve e referências lazy, ela tende a consumir contexto desnecessário e dificulta o disparo preciso.

### Description orientada ao disparo correto
A `description` precisa declarar com precisão quando a Skill deve ser ativada e quando não deve. Neste caso, o gatilho correto é planejamento ou implementação de features que envolvam banco de dados, entidades, repositórios e migrations; termos genéricos como “banco” reduzem a precisão semântica. Limitar a descrição a cerca de 100 tokens força concisão e melhora a capacidade do sistema de decidir se aquela Skill é realmente pertinente.

### Modularização com índice leve e referências lazy
A refatoração ideal reduz o `SKILL.md` a um arquivo curto, responsável por descrição, princípios e índice das regras, enquanto o conteúdo detalhado é distribuído em subarquivos. Esse arranjo permite que a IA carregue apenas os tópicos necessários, como `data source`, padrões de entidade, primary keys ou migrations, em vez de absorver tudo de uma vez. O ganho prático é menor pressão sobre a janela de contexto sem perder cobertura técnica.

### Organização interna dos subarquivos
Os subarquivos podem ficar em uma pasta como `rules`, sem obrigação de usar `references`, desde que a estrutura seja consistente. Cada arquivo pode declarar `front matter` com título, impacto e tags, o que melhora o matching entre a necessidade atual e o conteúdo disponível. Além disso, exemplos de padrões corretos e incorretos tornam a Skill mais acionável durante planejamento e implementação.

### Isolamento entre Skills
Uma Skill não deve depender de documentos localizados em outra Skill, mesmo que os temas sejam complementares, como NestJS e TypeORM. Esse isolamento evita acoplamento entre pastas, reduz fragilidade estrutural e garante portabilidade do artefato. Se uma Skill precisa de contexto externo para funcionar, ela deixa de ser autocontida e passa a falhar quando reutilizada em outro projeto ou reorganizada no repositório.

### Redução de contexto sem perda de cobertura
Ao converter um `SKILL.md` de 600 linhas em um arquivo principal com 72 linhas e delegar o restante para 16 regras especializadas, a Skill mantém o conteúdo, mas muda radicalmente o custo de carregamento. O índice leve orienta a navegação, e as referências lazy evitam leitura forçada de todos os arquivos. Isso preserva profundidade técnica ao mesmo tempo em que melhora eficiência operacional.

### Teste da Skill em modo planning
A validação real acontece quando a Skill é usada em um cenário que exige múltiplos contextos, como uma tarefa que envolve NestJS e TypeORM ao mesmo tempo. Retomando o padrão de teste de Skills já estabelecido, o ponto novo aqui é observar se ambas são carregadas juntas e se a IA seleciona apenas regras pertinentes, como definição de entidade, setup inicial e migrations. Quando isso ocorre, a modularização cumpriu seu objetivo: enriquecer o planejamento sem inflar a leitura total.

### Controle de exploração desnecessária
Durante o teste, vale restringir leituras irrelevantes, como outras branches do Git usadas apenas como referência histórica ou experimental. Sem essa restrição, a IA pode desperdiçar tempo e contexto explorando implementações antigas ou paralelas, o que contamina o planejamento atual. Curadoria de Skill e curadoria de escopo de leitura são complementares: uma organiza o conhecimento, a outra impede ruído.

### Convivência entre Skills e Rules
As Skills ampliam o repertório sob demanda, enquanto as Rules continuam definindo convenções permanentes do projeto. Quando a IA planeja ou implementa algo relacionado a persistência, ela pode carregar a Skill de TypeORM para detalhes especializados e, ao mesmo tempo, obedecer às Rules já definidas para arquitetura, estilo e testes. O resultado é uma combinação de contexto seletivo com governança estável.

## Transcrição

**[00:00]** Nesta aula, nós vamos instalar uma skill de boas práticas do type URM, inclusive aquela que nós falamos que está autocontida, tudo no arquivo só. É mais uma coradoria que nós vamos fazer, mas agora nós já entendemos muito bem como lidar com essas skills de terceiros. Então, vamos aqui no skills.sh, capturar essa skill. Nós vamos instalá-la da mesma forma que a anterior, não usando o link simbólico. Então ele vai clonar o repositório, eu vou copiar. para todos os agentes, até tomando cuidado que ele vai ficar com essa pasta .agents, você pode manter ou não, mas eu não vou mantê-la, vou deixar apenas a pasta .cloud, então nós temos a nossa skill aqui, no caso não vem nenhum outro arquivo novo, não tem o que remover, mas nós temos problemas dessas que ela está bem construído com os exemplos poderíamos fazer até uma revisão acrescentar alguns detalhes mais granulares de acordo como que nós queremos que a modelagem das entidades sejam feitas isso também pode ser feito mas eu quero melhorar a descrição e a estrutura dela porque ela tem aqui as 600 linhas e ela não está com essa estrutura modular. Então, nós vamos interagir com o Cloud Code para fazer essa organização. Vamos fazer esse prompt para fazer a correção nessa skill. Então, estou dizendo que a skill de TypeRM não está seguindo as boas práticas do padrão de skills. Do guia de skills da Anthropic, que foi lançado tem um tempo, que é um bom guia sobre como criar uma skill. Ela tem 600 linhas, não tem estrutura modular, referências lazy, nem índice leve.

**[01:53]** Na description precisamos reforçar o que está sendo dito na outra skill que nós já construímos, sobre o que queremos que seja disparada quando estivermos planejando e ou implementando features que envolvem banco. Na verdade, eu vou colocar aqui banco de dados, não. Banco muito genérico. E a description deve ter 100 tokens. Modo planejamento. E OK. Vamos aguardar o resultado. Então ela vai pegar isso aqui e vai começar a quebrar em Assuntos. vai quebrar em arquivos, vai deixar o skill.md bem pequeno, fazendo com que ela fique adequada ao nosso padrão. Na verdade não só o nosso padrão, mas quais são os nossos objetivos com ela. Pronto, ele criou aqui o plano Então nós vamos ter muitos sub-arquivos, ele se inspirou inclusive na DynestJS que tem esse, isso é muito comum em skills que ficam maiores, você tem impacto, qual o tipo de impacto, se é crítico, alto, médio, enfim A pasta pode ser qualquer coisa, pode ser rules, não somente references, que é opcional. Então nós vamos ter essa description aqui, que são padrões TypeRM que servem como guias para desenvolvimento. Então quando eu estiver planejando e implementando features que envolvem banco de dados, entidades, repositórios, migrations, e apenas quando eu estiver lidando com banco de dados. Enfim, isso aqui poderia ser até removido, mas não tem problema.

**[03:31]** O ponto que ele colocou aqui embaixo não está claro, porque ele está referenciando a skill de boas práticas do Nest, então vou colocar isso aqui que não podemos referenciar documentos em outras pastas que não sejam dentro da própria skill. Não use nada da skill de boas práticas. Pronto, então deixa ele refatorar aqui novamente. Dá pra ver o plano que ele criou ainda. Nós vamos ter parte de configuração, data source que é o objeto que vai conectar com o banco de dados, padrão de entidade, primary keys, aí fica interessante porque ele só carrega o que for necessário e aí nós vamos ter um índice leve provavelmente aí umas 100 linhas ou algo do tipo então vamos aguardar na verdade ele já fez né então ele vai reduzir 5% do contexto e fazer a implementação. Pronto, demorou um pouco mas ele conseguiu fazer toda a implementação. Então nós temos o arquivo skill.md de 600 linhas para 72 A descrição cobrindo quando ativar e quando não ativar. A pasta de rules que vão ter 16 regras mais a parte de seção e template que serve para poder adicionar outras. Temos front matter em todos isso que é muito legal também porque em cada

**[05:24]** Subarquivo, temos título, impacto, tags presentes, isso também ajuda a ir a fazer o match, padrões incorretos e corretos. Enfim, vamos fazer um barra skills. Nós temos 87 tokens para descrição, excelente. Então vamos dar uma olhada como que ficou. a nossa skill. Então temos aqui o arquivo que ele fala que tem 72 linhas, então temos aquela descrição que nós já tínhamos visto. O guia inicial, os princípios, aqui tem o índice das regras sempre com referências lazy, nunca com link. Ótimo. Não temos nenhum link forçando, podendo forçar a leitura e os sub-arquivos. Então, cada arquivo vai ter o seu front-manager também. Ele decide carregar o que for necessário. Pode ser que ele necessite carregar tudo ou não, mas nós usamos as boas práticas. Vamos abrir novamente o cloud. Chegou a hora da gente testar. Modo planning.

**[06:46]** Aí eu quero fazer aquele mesmo prompting, então ele vai ter que carregar a skill de nestjs e type rm que vai envolver os dois. Eu vou colocar aqui outra coisa para ele não leia outras branches do git porque ele fica lendo a crua, o branch da crua que tem implementação lá para se basear e fica um tempão lendo um monte de coisas. Então vamos ver como vai ser, sempre ele inicia com essa parte aqui de exploração, daqui a pouco nós vamos ver se ele vai carregar as skills. E veja só, temos as duas skills carregadas, ele já está começando a ler algumas regras pertinentes, então nós já podemos ver, inclusive, o que ele está lendo. Ele está lendo a definição aqui da entidade, ótimo, integração do netgear setup, alguma configuração inicial que tem, questões de migração. Então, ele está lendo algumas coisas. Há uma probabilidade bem grande dele não ler todos os arquivos. Então, no final das contas, um tem 77, outro tem 91. Quando a gente vai vendo aqui, isso aqui já está aí na faixa dos 500 ou passou de 500. Então, temos que tomar cuidado. A skill ajuda demais nesse ponto.

**[08:11]** Antes de skills isso acabaria virando rules e aí ficaria aquela coisa sobrecarregada em cima da janela de contexto. Voltando pra cá ele está continuando a analisar toda essa fase de implementação. Então veja agora a riqueza que nós temos na hora de planejar, imagine ainda na hora da implementação ele carregar skills novamente e às vezes pode ser até outros documentos carregados daquela skill para ele tirar alguma dúvida ou seguir algum padrão. Tudo isso alinhado com as regras que nós já definimos.

---

← [Curadoria da skill de boas práticas do Nest.js](../m07-projeto-pratico-workflow-base/fc08-m07-a14-curadoria-da-skill-de-boas-praticas-do-nest-js.md) · [Confrontando rules e skills](../m07-projeto-pratico-workflow-base/fc08-m07-a16-confrontando-rules-e-skills.md) →
