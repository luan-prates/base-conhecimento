---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Fundamentos"
aula: 13
titulo: "Dicas de curadoria de skills no projeto"
duracao: "10:45"
status: transcrita
conteudo_id: 17656
video_id: "a0406cda-21c0-4d5d-97eb-bd060f9d720c"
temas: []
---

# Dicas de curadoria de skills no projeto

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Fundamentos](fc08-m07-projeto-pratico-workflow-base.md)

← [Criando as rules](../m07-projeto-pratico-workflow-base/fc08-m07-a12-criando-as-rules.md) · [Curadoria da skill de boas práticas do Nest.js](../m07-projeto-pratico-workflow-base/fc08-m07-a14-curadoria-da-skill-de-boas-praticas-do-nest-js.md) →

## Resumo da plataforma

### Regras inegociáveis versus guias sob demanda
Rules e arquivos de contexto global continuam sendo o lugar das decisões inegociáveis do projeto, como padrões e convenções que precisam estar sempre presentes na janela de contexto. Skills cumprem outro papel: encapsulam guias de boas práticas, alertas, recomendações de performance e armadilhas específicas de uma tecnologia. Essa separação reduz ruído no contexto permanente e deixa o conhecimento mais pesado disponível apenas quando necessário. O ganho não está em acumular Skills, mas em distribuir corretamente o que deve ser sempre carregado e o que deve ser ativado sob demanda.

### O risco de instalar Skills prontas sem curadoria
Repositórios públicos de Skills facilitam a adoção, mas também aumentam a chance de importar artefatos mal projetados. Uma Skill popular não é automaticamente uma Skill bem construída, porque o padrão ainda é novo e muita coisa foi produzida sem critérios sólidos de arquitetura, modularidade e acionamento. O problema aparece quando o projeto passa a depender de instruções genéricas, descrições imprecisas ou arquivos grandes demais para o benefício que entregam. Curadoria deixa de ser opcional quando a Skill passa a influenciar diretamente o comportamento do agente.

### Tamanho e impacto na janela de contexto
Uma Skill autocontida com centenas de linhas pode parecer aceitável isoladamente, mas o custo real surge no acúmulo com outras Skills, Rules e arquivos sempre carregados. Retomando a fundação já definida, o problema não é apenas armazenamento: é competição por atenção dentro da janela de contexto. Quanto mais conteúdo irrelevante ou mal segmentado entra, maior a chance de o agente perder foco, deixar de acionar instruções úteis ou degradar a qualidade das respostas. Por isso, o impacto precisa ser avaliado no conjunto do projeto, não apenas no arquivo individual.

### Índice leve e referências lazy
Uma Skill grande deve ser modularizada para que a IA leia primeiro um índice leve e carregue detalhes apenas quando necessário. Esse desenho aplica lazy loading dentro da própria Skill, não só no momento de ativá-la. Em vez de concentrar configuração, entidades, relacionamentos e exemplos no mesmo arquivo, a Skill pode apontar para subarquivos especializados e reduzir o custo inicial de leitura. O efeito prático é preservar contexto para a tarefa atual sem perder acesso ao conhecimento completo.

### Description precisa e acionamento correto
A description da Skill funciona como um gatilho semântico para o agente decidir quando usá-la. Se ela for genérica demais, a Skill pode não ser disparada em tarefas que deveriam acioná-la, gerando falsos negativos; se for ampla ou ambígua, pode ser ativada fora de contexto, gerando falsos positivos. Uma boa description descreve com precisão o escopo, os sinais de uso e o tipo de tarefa que justifica o carregamento. Esse campo é parte da arquitetura da Skill, não um detalhe cosmético.

### Validação em cenários reais
A qualidade de uma Skill só aparece de verdade quando ela é usada em planejamento e implementação de features reais do projeto. Avaliar exige observar o histórico da sessão, verificar se a Skill foi carregada quando deveria e medir o efeito dela sobre a janela de contexto e sobre a qualidade da resposta. Testar em mais de um modelo também é relevante, porque o comportamento de acionamento e interpretação pode variar entre provedores. Skill boa em teoria, mas inconsistente em uso real, ainda é um risco operacional.

### Segurança e confiabilidade do artefato
Uma Skill de terceiros precisa ser lida integralmente, incluindo `SKILL.md` e arquivos auxiliares, para detectar instruções suspeitas, prompt injection e chamadas externas estranhas. Como o padrão é fácil de produzir, não há garantia de que o autor aplicou critérios mínimos de segurança, manutenção e qualidade. Também é necessário verificar autoria, licença e continuidade do projeto, porque uma Skill abandonada pode virar dependência sem dono dentro do seu fluxo. Confiar sem inspeção transfere para o projeto um risco que deveria ter sido eliminado na entrada.

### Compatibilidade com Rules e com outras Skills
Retomando a separação já estabelecida entre Rules e Skills, a combinação só funciona quando os dois lados são coerentes. Uma Skill pode recomendar práticas que contradizem convenções definidas como inegociáveis, ou duas Skills ativas podem competir entre si e orientar o agente em direções opostas. Esse conflito pode ser auditado manualmente ou com ajuda da própria LLM, pedindo um cruzamento entre Rules, Skills e convenções do projeto. O objetivo não é maximizar a quantidade de artefatos, mas manter uma fundação consistente.

### Refatorar em vez de descartar automaticamente
Encontrar problemas em uma Skill não obriga a descartá-la por completo. Se o conteúdo for útil, mas a description estiver ruim ou a estrutura estiver monolítica, a resposta mais eficiente pode ser refatorar o artefato para adequá-lo ao projeto. Isso inclui reescrever o gatilho semântico, modularizar o conteúdo e alinhar a Skill às convenções já definidas. A curadoria madura evita tanto a aceitação ingênua quanto a rejeição automática.

## Transcrição

**[00:00]** Nesta aula, eu quero fazer um alerta e, na verdade, são dicas e um alerta de como trabalhar de uma forma mais assertiva com as Skills. É um conceito muito legal, que agrega muito valor para a nossa fundação de IA, mas que, se usado de forma incorreta, você vai ter uma série de consequências e experiências ruins com o seu dia a dia de trabalhar com os agentes de IA. Nós falamos que vão ser acrescentados três Skills no nosso projeto, como a Skill de Boas Práticas do Neste, Aqui vai ter um guia de boas práticas, também guia de boas práticas do TypeRM e outro guia de boas práticas para os nossos testes, no caso vai ser uma para o back-end e outra para o front. Veja isso que eu estou falando, guia de boas práticas, analisando isso nós temos um paradigma ao determinar essa fundação de A. Porque no CloudMD, nas rules, nós colocamos o que é inegociável. Ou seja, eu quero que isso seja sempre carregado na minha janela de contexto. São os padrões, são as convenções de código que nós determinamos.

**[01:30]** Agora, questões de performance, boas práticas, ciladas, podemos deixar para as skills. Como elas são um artefato de domínio específico da IA, elas podem ser carregadas sob demanda. Então, esse modelo de colocar o que é inegociável nas rules e colocar esses guias, usar a skill como guias, É muito interessante para o projeto. Mas aí nós temos uma questão, porque com o nascimento das Skills, nasceram vários repositórios de Skills. O Skills.sh é apenas um deles, é o mais famoso que é mantido ali pela Vercel. Se eu chegar aqui e digitar nest, veja quantos não vão aparecer.

**[02:30]** se eu digitar também type urm eu tenho aqui pelo menos uns seis para escolher então nós podemos ser compelidos atraídos com a ideia de usar alguma coisa que eu já preciso pronta instalando uma skill e isso pode representar um problema grande para o seu projeto quer ver só essa aqui de type urm Ela é a que é mais instalada em relação a esse assunto. Podemos ver de cara que é uma skill grande. Vamos dar uma olhada aqui no código-fonte. Eu prefiro sempre acessar como está, como tem várias. Tem aqui type url. Nós já vemos que é uma skill autocontida, porque tudo está no mesmo arquivo. Vamos colocar em code para ver quantas linhas. Ela tem 668 linhas.

**[03:29]** Podemos ver que há aqui um princípio básico. Questões de configuração, definição de entidade, relacionamentos aqui pra baixo, enfim. Então, essa skill poderia ser melhor definida. Se você coloca uma skill como essa e é apenas uma skill, está gastando 668 linhas. Pode parecer pouco, mas, agregado a outras skills que você vai instalando. Mas, os arquivos que são sempre carregados, tudo isso pode impactar na sua janela de contexto. É muito comum perder o fio da miada e sair digitando tudo o que eu quero e fazer NPX e você tem lá aquela malha de Skills. Nós precisamos entender que Skills é um padrão novo.

**[04:25]** Ele foi aberto pela Antropic em dezembro de 2025. É um padrão que ainda vem sendo aprimorado e melhorado em todas as ferramentas. Com certeza vai sofrer mais uma série de aprimoramentos. Então, não confie logo de cara que você tem aqui uma skill, que ela está bem construída. Você não sabe se a pessoa sabe os fundamentos e as boas práticas de construção de skill. Você pode chegar em qualquer modelo com Cloud Code, com Copilot e criar uma skill facilmente. Você não sabe se a pessoa pensou, arquitetou essa skill, se ela está usando boas práticas como ter um índice leve, de ter referências loading, melhor, de ter referências lazy para que elas sejam carregadas sob demanda, porque essa skill aqui não está ruim, mas ela poderia ser dividida em sub-arquivos. Aqui seria apenas um índice leve, fazendo com que ela seja lida de forma leve pela IA, e ela vai carregando os arquivos quando é necessário. O lazy loading não é apenas Na verdade o On Demand não é apenas para carregar a Skill em si, mas carregar também o que é necessário dentro da Skill. Então cuidado com isso. Eu criei essa lista que serve como um guia para que você possa fazer essa curadoria. Vamos passar em cada ponto. Isso serve tanto para Skills de terceiros como a sua própria Skill. Eu li o Skill

**[06:07]** .md e todos os arquivos auxiliares por completo, nós precisamos ler de cima a baixo essa skill. A description é precisa? Não vai disparar falsos, positivos ou negativos? Podemos usar como referência essa skill de TypeURM. Ela está se intitulando aqui como um guia para... desenvolvimento com o TypeRM. É possível, como isso aqui está muito genérico, na hora que você estiver planejando ou implementando uma feature dela não ser disparada. Na verdade, eu estou falando isso porque eu testei e tem vários momentos que ela não é disparada. Então, essa description aqui não está legal, não está adequada, então pode ser que a skill esteja bem desenvolvida, mas a description não está.

**[07:02]** A estrutura é modular, no caso se for uma skill pequena não tem necessidade, mas se ela é grande, ela utiliza um índice leve mais referências lazy para ser encarregada sob demanda O impacto na janela de contexto é aceitável Boa parte dessas coisas você só vai saber avaliando. Então você precisa testar, colocar no seu projeto, planejar feature, implementar feature e analisar todo o histórico da seção que você está para ver se ela carregou, analisar também a janela de contexto. Não há também instruções suspeitas, prompt injection ou chamadas externas estranhas? Isso pode acontecer. Alguém pode estar colocando uma skill de forma maliciosa.

**[07:53]** Aí tem a questão de você testar em cenários reais do seu projeto, testou em mais de um modelo, você não sabe se a pessoa que está criando de forma geral sabe esse fundamento, essas boas práticas das skills. Lembre-se, esse padrão é muito fácil. Você não sabe se a pessoa construiu sabendo esses fundamentos, fazendo várias interações com o LLM, testando com os modelos da OpenAI, da Anthropic, enfim. A skill é compatível com a Ministeq convenções, porque aí nós chegamos a um outro ponto, porque você pode ter uma coisa que está sendo definida nos seus arquivos de rules e outra nas skills, de boas práticas, que é esse modelo que nós estamos fazendo essa combinação. Isso é perfeitamente comum, você precisa avaliar isso. Você pode perguntar para a LLM fazer um cruzamento das rules com a skill. Não conflita também com outras skills ativas. Às vezes você instala uma skill do nest e outra específica, aí as duas estão se contradizendo também.

**[09:08]** Sei quem é o autor e se a skill está sendo mantida. Isso é muito importante. Você está usando aqui uma skill instalada diretamente. Ela pode ser abandonada. Você pode estar adicionando isso no seu projeto confiando demais. Depois você vai manter essa skill se ela estiver com a licença aberta. Ou você vai sempre ficar pegando a skill que está sendo construída e ficar atualizando. Então, nós precisamos fazer toda essa curadoria, e aí entra uma dica que eu faço nos meus projetos, que no momento que eu pego uma skill, se eu vejo que ela está ok, analisando tudo aquilo ali, beleza, vambora. Agora, uma skill como essa aqui que não está ok, eu mudaria a description e forçaria as boas práticas modulares. Ou seja, eu refatoraria essa skill. Então, no momento que você viu uma skill que alguma coisa não está correta, não precisa descartá-la totalmente. Não é assim, nem radical de um lado e nem radical do outro. Eu vou mostrar a refatoração dessa skill aqui depois.

**[10:23]** Mas tudo isso é essencial para que a gente não ache que as Skills agora é só ficar fazendo um monte de NPX Skill SH e já está resolvido o nosso problema. Vê como que depende muito dos fundamentos, do seu conhecimento, do que você está aprendendo aqui nessa disciplina.

---

← [Criando as rules](../m07-projeto-pratico-workflow-base/fc08-m07-a12-criando-as-rules.md) · [Curadoria da skill de boas práticas do Nest.js](../m07-projeto-pratico-workflow-base/fc08-m07-a14-curadoria-da-skill-de-boas-praticas-do-nest-js.md) →
