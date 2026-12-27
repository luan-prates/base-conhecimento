---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD - Fundamentos"
aula: 9
titulo: "Detalhes finais da Skill"
duracao: "03:22"
status: transcrita
conteudo_id: 17773
video_id: "de617cbb-0608-4f3c-aeb9-e4f91c942fa3"
temas: []
---

# Detalhes finais da Skill

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD - Fundamentos](fc09-m02-sdd-fundamentos.md)

← [Desafio de Integração entre Features](../m02-sdd-fundamentos/fc09-m02-a08-desafio-de-integracao-entre-features.md) · [Interagindo com a Skill](../m02-sdd-fundamentos/fc09-m02-a10-interagindo-com-a-skill.md) →

## Resumo da plataforma

### Core scope e adições ao core
Core scope é o conjunto de features que sustenta o restante da especificação. Retomando a estrutura de PRD e de features já estabelecida, a skill agora explicita quais funcionalidades são base e quais entram depois como extensões. Essa separação reduz ambiguidade na implementação porque impede tratar dependências estruturais como se fossem incrementos opcionais. Em SDD, essa distinção melhora a ordem de construção e evita que o agente planeje o sistema como um bloco indiferenciado.

### Tratamento de erro e restrições negativas
A especificação precisa dizer o que acontece quando algo falha, não apenas o fluxo ideal. Isso existe porque agentes tendem a preencher lacunas com inferência; se o comportamento de erro não estiver delimitado, a solução pode ficar genérica ou inconsistente. A seção de regras gerais reforça esse controle ao exigir precisão, enquanto o out of scope delimita explicitamente o que não pertence à feature. Esse limite negativo é importante para evitar desvio de escopo durante a geração.

### Tabela de dependências e foundation features
A tabela de dependências transforma relações implícitas entre features em uma ordem explícita de desenvolvimento. Lembra da relação entre features e dependências já vista antes; aqui ela ganha uma camada operacional com as foundation features, que são as funcionalidades que precisam existir antes de qualquer outra. Isso é especialmente crítico em projetos Greenfield, nos quais ainda não há código nem infraestrutura prévia para sustentar paralelismo amplo. Sem essa base, desenvolver várias features ao mesmo tempo tende a gerar conflitos de integração em cascata.

### Execution Waves
Execution Waves agrupam o que pode ser executado em paralelo sem violar dependências. Em vez de apenas listar precedências, a skill organiza fases paralelizáveis, o que ajuda a transformar a especificação em plano de execução. Esse mecanismo é útil quando algumas features já têm base suficiente para avançar juntas, enquanto outras ainda dependem da conclusão do núcleo. O resultado é um fluxo menos caótico e mais compatível com desenvolvimento assistido por agentes.

### Diagrama Mermaid das dependências
O diagrama Mermaid representa visualmente a malha de dependências entre features e waves. Ele não substitui a tabela, mas complementa a leitura ao tornar visíveis gargalos, encadeamentos longos e pontos de paralelismo. Em especificações maiores, essa visualização reduz erro de interpretação porque mostra a estrutura global de forma imediata. A utilidade prática está em validar se a ordem planejada faz sentido antes da implementação começar.

### Checklist de validação interna
A autovalidação da skill verifica consistência entre seções, correção das dependências, coerência do gráfico e alinhamento das waves. Retomando a ideia de validação interna já apresentada, o ponto novo aqui é o uso desse checklist para a própria IA revisar o artefato que acabou de gerar. Isso reduz falhas estruturais comuns, como dependências contraditórias ou fases paralelas impossíveis. Em SDD, gerar a especificação é insuficiente; é preciso forçar uma checagem interna antes de aceitar o documento.

### Foundation do SDD na skill
A geração estruturada de especificação é uma base prática do SDD porque concentra contexto, ordem de construção, restrições e critérios de coerência em um artefato reutilizável. O valor da skill não está apenas no texto produzido, mas no entendimento das estruturas por trás dela: autovalidação, integração entre features, delimitação de escopo e planejamento por dependências. Isso permite tanto usar a skill existente quanto adaptar o padrão para soluções próprias ou de terceiros sem perder rigor.

## Transcrição

**[00:00]** Bom pessoal, voltando e chegando quase que ao final aqui, a gente vai ter também na skill, vai falar quais são os caras que têm o core scope, ou seja, quais são features que a gente vai ter que desenvolver, que elas são a base de tudo para que as outras possam ser desenvolvidas, ou seja, qual é o core e o que é aquilo que vem depois do core, ou seja, são adições ao core da nossa feature. Então, esse aí é um ponto importante. Outra coisa é como que a gente vai trabalhar com erro durante esse processo. Ou seja, o que acontece quando alguma situação falha. E aqui tem algumas regras gerais, nunca seja genérico e etc.

**[00:46]** E aqui tem uma seção de out of scope para reforçar para o nosso agente na hora de gerar o que não vai estar incluso. Dentro dessa feature para ficar mais específico, para não ter perigo do agente desviar as nossas features. Ele vai gerar uma tabela de dependências e também ele vai gerar algo que nessas tabelas que é a foundation features, basicamente, ou seja, aquelas features que têm que ser desenvolvidas antes de qualquer coisa. Principalmente se o projeto for Greenfield, ou seja, o projeto não existe, não tem código nenhum ali. Ou seja, ele é um Greenfield, a gente não tem funcionalidades. Então, quando acontece esse tipo aqui para a gente, a gente tem que ter algumas features base para construir em cima da outra, porque senão a gente só vai ter conflito em cima do conflito, porque fazer features simultâneas nesse caso vai dar ruim.

**[01:41]** E também nós vamos ter pontos que são execuções, a gente chama Execution Waves, ou seja, quais fases a gente consegue fazer em paralelo. E também um gráfico, usando um diagrama Mermaid, por exemplo, de como é que ficam essas dependências ali no final da história. E depois tem um checklist de validação interna, que eu falei para vocês, onde ele vai verificar se todas as sessões estão consistentes, se a dependência do gráfico está correta, se as waves estão corretas, as regras internas para eu fazer com que a IA autoavalide o que ela acabou de estar gerando. E feito isso... ele vai salvar aqui para a gente. Então, essa aqui é a ideia da skill, você vai ter acesso a isso, vai ler com calma, mas eu queria pelo menos passar isso aqui, porque assim, por mais que a gente esteja vendo um monte de texto, é exatamente isso que é a foundation do SDD, a possibilidade de você gerar especificação.

**[02:40]** Então, o meu objetivo aqui é que você entenda estruturas para que você possa... fazer isso ou utilizar isso que eu fiz, utilizar de terceiros, mas que você tenha aquele entendimento por trás das grandes pegadinhas como se autovalidar, a integração entre as próprias features e tem um monte de detalhes no meio de toda essa história, beleza? No próximo vídeo, a gente vai executar essa skill, a gente vai começar a ter algumas experiências aqui Em relação à entrevista e tudo mais, Mas obviamente vai ter um momento onde eu vou dar uma pausa no vídeo e a gente já vai entrar com o PRD gerado. Porque senão a gente vai ficar uma hora de vídeo somente Respondendo perguntas para dar um exemplo do nosso projeto. Fechou? Então vamos lá.

---

← [Desafio de Integração entre Features](../m02-sdd-fundamentos/fc09-m02-a08-desafio-de-integracao-entre-features.md) · [Interagindo com a Skill](../m02-sdd-fundamentos/fc09-m02-a10-interagindo-com-a-skill.md) →
