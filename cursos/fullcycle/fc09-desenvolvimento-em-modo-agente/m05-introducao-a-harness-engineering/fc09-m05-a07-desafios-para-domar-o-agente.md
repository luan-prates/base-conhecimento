---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Introdução a Harness Engineering"
aula: 7
titulo: "Desafios para domar o Agente"
duracao: "08:29"
status: transcrita
conteudo_id: 17883
video_id: "1560db3c-7288-430f-9cc7-8e642e7ce7c3"
temas: []
---

# Desafios para domar o Agente

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Introdução a Harness Engineering](fc09-m05-introducao-a-harness-engineering.md)

← [Parenteses para artigos importantes](../m05-introducao-a-harness-engineering/fc09-m05-a06-parenteses-para-artigos-importantes.md) · [Context anexiety e Self-evaluation](../m05-introducao-a-harness-engineering/fc09-m05-a08-context-anexiety-e-self-evaluation.md) →

## Resumo da plataforma

### Limites do harness documental
Arquivos como `cloud.md`, `agents.md` e registros de decisão ajudam a orientar o agente, mas não conseguem carregar toda a complexidade real de um codebase maduro. Regras de negócio, exceções históricas, motivos de falha e decisões arquiteturais se acumulam mais rápido do que esses artefatos conseguem representar. Além disso, esse tipo de documentação envelhece com facilidade quando módulos mudam, pull requests são mergeadas e o comportamento esperado do sistema evolui. Domar o agente exige reconhecer que instruções estáticas são úteis como base, mas insuficientes como mecanismo único de controle.

### Estruturas iniciais como apoio temporário
Retomando o harness específico de projeto já estabelecido, uma árvore de diretórios explícita pode servir como guia inicial para reduzir ambiguidade. Isso é especialmente útil no começo de um projeto ou ao entrar em um codebase grande já existente, quando o agente ainda não tem pistas suficientes para navegar com segurança. O problema é que a própria estrutura do sistema muda, e qualquer representação rígida dessa organização tende a ficar obsoleta. Por isso, esse tipo de apoio funciona melhor como instrumento transitório do que como fonte permanente de verdade.

### Confiabilidade sob alta velocidade de entrega
A velocidade de produção com agentes pode ultrapassar a capacidade humana de validação, e esse descompasso vira um problema operacional. Quando várias features críticas avançam ao mesmo tempo, surgem pull requests grandes, interfaces alteradas e conflitos frequentes entre mudanças concorrentes. O gargalo deixa de ser escrever código e passa a ser revisar, integrar e garantir que tudo continua funcionando após o merge. Harness Engineering precisa tratar confiabilidade como disciplina de contenção de fluxo, não apenas como instrução de comportamento do modelo.

### Escala de PRs e limite do code review humano
Receber dezenas de PRs por dia muda a natureza do desenvolvimento: o risco principal passa a ser integração incorreta, não falta de produtividade. Revisões com milhares de linhas alteradas têm baixa auditabilidade, porque nenhum humano consegue validar com profundidade cada impacto estrutural, cada regressão potencial e cada interação entre mudanças paralelas. Nesse cenário, confiar apenas em revisão manual é insuficiente. O harness precisa criar condições para que o código já chegue com um nível mínimo de funcionamento e qualidade antes de depender do olhar humano.

### Desvio gradual da arquitetura
Lembra da arquitetura definida anteriormente como parte do ambiente do agente: ela não se perde de uma vez, mas por pequenas violações acumuladas. Um DTO fora do padrão, um `if` acessando algo indevido, uma dependência colocada no lugar errado parecem desvios locais, porém viram exemplos observáveis para a IA repetir. Como o agente é muito bom em detectar e propagar padrões, ele amplia essas exceções até que elas se tornem o novo normal do codebase. O resultado é deriva arquitetural: repositórios aparecem em services, regras de negócio escorrem para controllers e a estrutura original se degrada sem ruptura explícita.

### Pressão por entrega acelera a degradação
Quanto maior a pressão por velocidade, menor tende a ser a tolerância para correções estruturais que não entregam feature imediatamente. Isso favorece a aceitação de desvios pequenos, porque cada um parece barato no curto prazo. O acúmulo, porém, cobra depois em forma de caos local, dificuldade de manutenção e perda de previsibilidade do agente. Organizar o harness passa a ser uma estratégia para impedir que a urgência operacional redefina a arquitetura por erosão.

### Dívida técnica e código morto em codebases agênticos
O crescimento do codebase aumenta a complexidade independentemente de usar IA, mas agentes aceleram a taxa de expansão e, com isso, a taxa de acúmulo de resíduos. Se novas features são adicionadas sem refatoração contínua e intencional, partes antigas deixam de fazer sentido e permanecem no sistema sem utilidade real. Código morto inclui fluxos abandonados, recursos substituídos e trechos que deveriam ter sido removidos quando a feature mudou. Esse excesso aumenta fricção, eleva risco de regressão e dificulta futuras decisões do próprio agente, que passa a enxergar exemplos inválidos como se fossem válidos.

### Garbage collection de agente e revisão assistida por IA
Quando o volume de mudanças torna a revisão humana insuficiente, a remoção ativa de código morto deixa de ser higiene opcional e vira rotina operacional. A referência a um “garbage collector de agente” ilustra exatamente isso: usar processos recorrentes para localizar resíduos que sobraram após sucessivas iterações automáticas. O mesmo raciocínio vale para code review: humanos continuam importantes, mas não são necessariamente os melhores revisores em escala. Uma IA bem contida por um harness robusto pode atuar como revisora eficaz, desde que o ambiente imponha critérios claros de qualidade e consistência.

## Transcrição

**[00:01]** Bom, pessoal, agora a gente vai começar a chegar em alguns pontos mais tangíveis, já que a gente falou bastante sobre Harness Engineer e etc. Mas a gente entra num ponto aqui de domar o agente. O que isso significa? Bom, a primeira coisa que a gente vai começar a perceber é que a gente começa a ter desafios para a gente conseguir fazer o controle do agente. No final das contas, isso é a parte de Harness Engineer. Então, o que acontece é o seguinte. Quando a gente tem ali um conhecimento aprofundado do Codebase, mesmo com os modelos extremamente avançados, você pode ter um super modelo, super avançado, a gente vai perceber que, mesmo que você tenha um CloudMD, um AgentsMD, eles não vão conseguir comportar todas as regras do seu sistema, todas as Architecture Decision Records, todos os motivos de falha ali do seu sistema.

**[00:53]** Uma outra coisa que é super comum é que as regras vão ficar... desatualizadas de uma forma muito fácil ao longo do tempo. O grande problema é que a gente não consegue verificar se essas regras estão desatualizadas o tempo todo. Conforme módulos vão entrando, por requests vão sendo mergeados, comportamentos dos agentes vão sendo mudados, a gente começa a ter esses desvios. Então, o que acontece? Mesmo que a gente coloque uma estrutura básica de diretórios e que muitas vezes é muito útil, tem gente que é contra colocar uma estrutura de diretórios. E eu muitas vezes sou a favor no início de um determinado projeto ou num projeto que já tem um codebase grande e eu estou chegando lá naquele momento e eu quero dar uma guiada no agente.

**[01:49]** Muitas vezes eu coloco e aí, ao longo do projeto, eu removo a árvore de diretórios. Mas, por exemplo, o que acontece no meio dessa história? Essa estrutura vai mudar também. Então, é muito fácil de o seu CloudMD, esse AgentsMD e etc., esses caras começarem a mudar. Fora que ele não vai comportar, esses arquivos não podem ser muito grandes. Então, esse é um problema e faz parte dos desafios que a gente acaba tendo. Outro ponto é confiabilidade. Ou seja, um dos grandes problemas hoje em dia é que a velocidade que a gente entrega acaba sendo muito maior do que nós humanos podemos validar.

**[02:37]** Quando a gente tem... uma quantidade enorme de entregas ali de milhares de linhas alteradas. A gente tem interface modificada, a gente tem um monte de features que são mega críticas sendo implementadas ali naquele momento. O que acontece é que nós vamos ter o quê? Um monte de pull requests criadas e a gente vai ter uma quantidade enorme de conflitos. Eu não sei até que ponto hoje em dia você está desenvolvendo diversas features simultaneamente e eu não sei o quanto você já se enrolou com conflitos porque você teve várias features sendo desenvolvidas ao mesmo tempo. Agora, quando você começa a ter lá 20, 30, 40 PRs por dia, Fazer o merge de tudo isso e garantir que está tudo funcionando, Cada vez vai se virando um desafio maior. Então, às vezes, Tudo que a gente quer é desenvolver mais rápido, mas nós mesmos, Às vezes, a gente não consegue dar vazão. E você, Inclusive, tem um artigo da própria OpenAI falando exatamente sobre Esse desafio que eles acabaram tendo ao longo do tempo.

**[03:44]** Um outro ponto, que é um outro desafio, Que é o desvio gradual da arquitetura. Então, vamos imaginar que eu comecei a definir claramente a minha arquitetura. Desde os fundamentos ali da minha arquitetura, Vamos dizer que eu quero trabalhar com Solid, Quero trabalhar com Domain-Driven Design, Clean Architecture, Arquitetura Hexagonal, tanto faz, tá? Aí, Ao longo do tempo, a gente vai vendo pequenas violações acontecendo ali. E elas vão se acumulando. No começo, é um DTO ali tendo um negocinho um pouquinho diferente. Outro ali é um IF chamando um repositório, não sei de onde, né? E o que acontece? Conforme esses pequenos desvios vão se acumulando, a IA começa, Ela é mestre em seguir padrões. E o que acontece?

**[04:35]** Esses padrões vão se acumulando e ela vai se desviando, se desviando, Se desviando, até que aquilo que você imaginava que deveria ser no início, Não é mais, tá? Então, de repente, A gente vai ter repositório dentro dos services, Regras de negócio no controller e as coisas vão ali degringolando ao longo do tempo. E o grande ponto é que a gente só percebe isso Quando as coisas já estão entrando no meio do caos. Por quê? Porque são muitas PRs, são muitas coisas para corrigir, São muitas coisas que a gente tem que entregar E eu acredito que daqui para frente... Nós, cada vez mais, a gente vai ser mais pressionado a entregar mais rápido, Porque temos agentes já na nossa mão programando pra gente. Então, Esses desvios, eles vão acontecer. E o ponto é, Mais uma forma de como que a gente Tem que trabalhar e organizar todo esse harness, Desenhar tudo isso para evitar que isso aconteça.

**[05:40]** Outra coisa que acontece demais, isso já aconteceu diversas vezes em projetos que eu Estava trabalhando, desenvolvendo, que é dívida técnica e código morto, Ou chamado de ghost mode. O que isso significa? Conforme a grande quantidade de código cresce, Maior vai ficar sempre a complexidade. Isso aí é regra básica, independente de A. Quanto maior meu codebase, Mais complexidade eu tenho. Quanto mais complexidade eu tenho, Normalmente, eu tenho mais fricção para entregar coisa nova, Porque o risco aumenta e... Aí eu tendo a fazer menos merges, eu tendo a fazer menos releases do meu software, Porque tenho medo de fazer com que o Meu software dê problema ou tenha regressões.

**[06:28]** Outra coisa, Se eu não fizer processos contínuos de refatoração, De forma intencional, o que acontece? Eu vou aumentar ainda mais essas dívidas técnicas e código morto. Quando eu digo código morto, são realmente códigos que ficam ali que não servem mais para nada, uma feature que desapareceu, uma mudança que normalmente acabou mudando uma feature e aquele recurso não deveria mais existir e acabou ficando porque a IA foi programando as novas features e ela não foi removendo coisas que não precisam mais ser usadas. São códigos que realmente não deveriam estar lá, tá? Então, o que acontece? A gente vai acumulando essas tranqueiras, vamos dizer, de código que vão ficando.

**[07:16]** Só para vocês terem uma ideia, a OpenAI, pelo menos em um dos artigos dela, ela coloca que, sei lá, toda sexta-feira eles rodam garbage collector de agente somente para ficar procurando código morto. Olha o ponto que nós estamos pelo fato de que... Eu tenho tanta pull request, e não é uma pull request que o code review é simples. Imagina que você recebe uma pull request com mais de mil linhas alteradas. Como que a gente consegue revisar tudo isso? Eu pedi uma nova feature, veio ali 50 mudanças dentro de um mesmo arquivo, ou entraram ali 3 mil linhas novas, saíram mil linhas. Cara, conseguir fazer esses tipos de revisões é muito difícil. Então... Cada vez mais a gente vai ter que acreditar que o código que vai chegar, ele tem que estar ali minimamente funcionando, mas minimamente com uma qualidade decente.

**[08:15]** E a gente vai começar a perceber que nós não somos, às vezes, os melhores revisores de código. Que a IA pode ser uma ótima revisora de código, desde que essa parte de Harness esteja muito bem feita também.

---

← [Parenteses para artigos importantes](../m05-introducao-a-harness-engineering/fc09-m05-a06-parenteses-para-artigos-importantes.md) · [Context anexiety e Self-evaluation](../m05-introducao-a-harness-engineering/fc09-m05-a08-context-anexiety-e-self-evaluation.md) →
