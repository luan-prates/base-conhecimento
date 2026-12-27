---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento de Software e Aplicações com IA"
modulo: "Projeto prático - Workflow base - Implementação"
aula: 2
titulo: "Introdução ao RPI (Research, Plan e Implement)"
duracao: "05:14"
status: transcrita
conteudo_id: 17698
video_id: "37759d3d-78de-4089-8767-f1f324785db9"
temas: []
---

# Introdução ao RPI (Research, Plan e Implement)

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento de Software e Aplicações com IA](../fc08-desenvolvimento-de-software-e-aplicacoes-com.md) › [Projeto prático - Workflow base - Implementação](fc08-m08-projeto-pratico-workflow-base.md)

← [Introdução ao workflow de desenvolvimento](../m08-projeto-pratico-workflow-base/fc08-m08-a01-introducao-ao-workflow-de-desenvolvimento.md) · [Criando skill de research](../m08-projeto-pratico-workflow-base/fc08-m08-a03-criando-skill-de-research.md) →

## Resumo da plataforma

### RPI como fluxo de trabalho para orientar a IA
RPI significa Research, Plan, Implement. Esse fluxo organiza o uso da IA em três momentos distintos: investigar o que ainda está indefinido, transformar decisões em um plano de fase e só então executar a implementação. A separação existe porque nem todo problema de software está suficientemente claro no planejamento inicial. Quando a IA recebe contexto técnico e de negócio mais estruturado, ela produz tarefas mais precisas e menos superficiais.

### Zoom in no planejamento por fase
O planejamento do projeto define as fases em nível mais amplo, mas cada fase ainda pode conter decisões técnicas relevantes que não foram resolvidas antecipadamente. Esse refinamento é um zoom in: em vez de sair implementando diretamente, a fase é analisada com mais granularidade antes da execução. Isso evita que decisões arquiteturais importantes fiquem misturadas com a decomposição de tarefas. O resultado é um plano mais confiável para orientar a implementação.

### Research como etapa opcional e orientada por incerteza
A etapa de research não é obrigatória em todas as fases. Ela só entra quando existem dúvidas técnicas críticas que afetam a solução, como escolhas de arquitetura, segurança ou persistência. Quando não há esse tipo de incerteza, a fase pode seguir direto para o planejamento. O critério de uso, portanto, não é formalidade, e sim necessidade real de decisão.

### Exemplo: autenticação e decisões sobre tokens
Retomando a fase de autenticação, decisões sobre Access Token e Refresh Token mudam diretamente a implementação. Um modelo Stateless simplifica a solução porque evita armazenamento em banco de dados ou cache, enquanto um modelo Stateful pode exigir persistência, controle de sessão e estratégias de rotação. A escolha não é apenas técnica; ela altera segurança, complexidade operacional e desenho da fase. Por isso, esse tipo de definição deve ser resolvido antes de quebrar a fase em tarefas.

### Pesquisa com web e Context7 para avaliar trade-offs
A pesquisa técnica usa fontes como web e Context7 para levantar alternativas e comparar trade-offs. O objetivo não é acumular informação, mas reduzir ambiguidade suficiente para tomar decisões críticas com critério. Trade-off, nesse contexto, significa entender o que se ganha e o que se perde em cada opção, como simplicidade versus segurança ou menor infraestrutura versus maior controle. Essa análise transforma incerteza em decisão registrada.

### Arquivo de decisões técnicas como memória do projeto
As conclusões da pesquisa são consolidadas em um arquivo de decisões técnicas. Esse arquivo registra as escolhas feitas e serve como contexto explícito para as próximas etapas, em vez de deixar decisões importantes apenas na memória do time. Como ele fica versionado junto com o restante do projeto, passa a fazer parte do histórico técnico da aplicação. Isso permite continuidade e consistência entre fases diferentes.

### Planejamento de fase guiado por contexto acumulado
A skill de Planejar Fase usa tanto o planejamento geral do projeto quanto as decisões técnicas já documentadas. Com esse contexto acumulado, a IA consegue gerar um plano mais aderente ao domínio e às restrições da solução. Isso melhora a qualidade das tarefas porque reduz contradições entre o que foi decidido e o que será implementado. O planejamento deixa de ser genérico e passa a refletir escolhas reais do projeto.

### Saída do planejamento: MD da fase e divisão em casos de uso
O resultado dessa etapa é um MD da fase, usado para controle e organização do trabalho. Nele, a fase é quebrada em tarefas mais claras e o que será construído é dividido em casos de uso, o que facilita enxergar escopo, dependências e ordem de execução. Essa estrutura torna a implementação mais assertiva porque reduz interpretações vagas sobre o que precisa ser entregue. Implementar passa a ser consequência de um raciocínio já consolidado, não o ponto de partida.

### Planejar antes de implementar
A principal mudança de método está em desacelerar antes de codificar. Planejamento e especificação deixam de ser burocracia e passam a ser mecanismos para explorar possibilidades, entender contexto e decidir melhor. Mesmo fora do RPI, abordagens como SpecDriven seguem a mesma lógica de aumentar a qualidade da execução por meio de preparação mais cuidadosa. O ganho prático é menos improviso durante a implementação e mais clareza sobre o que construir.

## Transcrição

**[00:00]** Nesta aula, nós vamos entender o fluxo do RPI, ou RPI, o Research Plan Implement, que é a base que nós vamos trabalhar, a forma que nós vamos utilizar a IA para determinar as tarefas para ela. Não é a única forma de trabalhar, por exemplo, nós temos outro que é muito conhecido, que é o SDD, o Software Design Document, Development é outra forma de trabalhar. Ela é diferente do RPI. Então, nós vamos entender esse trecho, porque nós estamos expandindo esse planejamento. É como se nós estivéssemos dando um zoom in. Então, ele está aqui. Nós vamos começar pegando o planejamento do projeto.

**[00:51]** Nós já temos todas as fases, tudo bonitinho. Então, imaginando que nós vamos implementar fase a fase, nós teríamos decisões que não estariam claras logo de cara. Mesmo que eu tenha ali a fase que eu vou planejá-la, imaginando que eu estou na primeira fase, acho que na fase 2, porque a primeira fase é de configuração do projeto, que é o que a gente já fez. A fase 2 de autenticação, eu teria questões de como eu vou lidar com o Access Token, como eu vou lidar com o Refresh Token, porque se eu for trabalhar de forma... Stateless é simples, não tem que armazenar nada em banco de dados, sistema de cache, nem nada disso. Agora, se eu quiser trabalhar de forma mais segura, aí eu saio do Stateless, acabo indo mais para o Stateful, aí eu vou precisar trabalhar com banco de dados, ou escolher um cache, escolher também como que eu vou fazer a rotação desses tokens, porque isso torna mais seguro, se eu crio uma família interligada de tokens, enfim.

**[02:01]** Eu posso ter numa fase... várias decisões críticas que precisariam ser tomadas, que acabariam desvirtuando o planejamento em si, que estaria mais focado em definir como vai ser feito. Então, nós vamos ter essa fase de pesquisa que não é obrigatória, que ela faz parte do RP, e a primeira questão é o research. Nós vamos ter a skill de busca para amplificar... O que não está claro para tomar decisões técnicas críticas. Pode acontecer que a fase não tenha nenhuma decisão técnica crítica. Então, não é obrigatório de ser utilizado. Mas aqui nós vamos fazer pesquisas na web, nós vamos fazer pesquisas com o Context7 e pegar as possibilidades e entender os trade-offs e tomar as decisões.

**[02:57]** Então, gera-se um arquivo de decisões técnicas. E esse arquivo vai ser usado na hora de fazer o planejamento da fase. Mas, todas essas decisões técnicas, elas ficam ali no projeto, elas ficam no controle de versão junto com todos os outros arquivos. Então, quando a IA vai planejar fases seguintes, ela pode ler decisões técnicas anteriores, ampliando o conhecimento dela. Isso é fantástico. Então, Eu, como usuário, vou lá e aciono a skill de Planejar Fase. E ela vai fazer o planejamento baseado nas decisões técnicas. Baseado no planejamento do projeto.

**[03:46]** Então, ela tem uma série de contextos técnico e de negócio para poder gerar um plano ainda melhor. Então, é isso que faz a diferença. E aí, essa skill vai gerar um MD da fase em questão, para que nós possamos ter controle. E aqui nós vamos dividir bem as tarefas, dividir o que vai ser construído em casos de uso, deixando muito mais fácil e claro o que vai ser implementado, para que esse resultado seja mais assertivo. Aí sim, nós vamos implementar. Então, nós estamos conversando desse ponto apenas do planejamento. Não falamos nada ainda de dar o Enter. Tudo é aqui.

**[04:35]** Isso aqui muda totalmente a forma que você vai trabalhar. E mesmo que você não esteja implementando o RPI, utilize o SpecDriven também, que tem feito muito sucesso, todas as metodologias estão mudando isso aqui. O planejamento, a especificação, é você colocar o pé no freio um pouco mais, pensar no que precisa ser feito, explorar as possibilidades, ter uma visão mais ampla. Para aí sim entender o contexto e tomar as decisões e fazer a sua implementação.

---

← [Introdução ao workflow de desenvolvimento](../m08-projeto-pratico-workflow-base/fc08-m08-a01-introducao-ao-workflow-de-desenvolvimento.md) · [Criando skill de research](../m08-projeto-pratico-workflow-base/fc08-m08-a03-criando-skill-de-research.md) →
