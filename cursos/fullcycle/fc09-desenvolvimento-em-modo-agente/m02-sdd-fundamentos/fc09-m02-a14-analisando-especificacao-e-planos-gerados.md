---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD - Fundamentos"
aula: 14
titulo: "Analisando especificação e planos gerados"
duracao: "07:30"
status: transcrita
conteudo_id: 17778
video_id: "f27575eb-f332-47e3-93af-75a9eea94787"
temas: []
---

# Analisando especificação e planos gerados

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD - Fundamentos](fc09-m02-sdd-fundamentos.md)

← [Criando especificação e plano](../m02-sdd-fundamentos/fc09-m02-a13-criando-especificacao-e-plano.md) · [Iniciando desenvolvimento](../m03-sdd-em-um-projeto-pratico/fc09-m03-a01-iniciando-desenvolvimento.md) →

## Resumo da plataforma

### Leitura operacional da especificação da feature
A especificação técnica da landing page define a feature como parte do core scope, com complexidade simples e escopo completo dentro do que ela precisa entregar. Isso não serve apenas para descrever a tela: serve para delimitar responsabilidade, dependências e pontos de integração antes da implementação. Retomando o PRD e o `spec.md` já vistos anteriormente, o valor novo aqui está em ler a especificação como um mapa de acoplamento controlado entre features. A feature deixa de ser apenas “uma página” e passa a ser um nó conectado ao restante do sistema.

### Escopo explícito e exclusões intencionais
Uma feature bem especificada declara tanto o que implementa quanto o que deliberadamente não implementa. No caso da landing page, links para `/register`, `/login` e `/app` aparecem na interface, mas a responsabilidade funcional dessas rotas pertence a outras features. Essa separação evita que a Feature 01 absorva autenticação, sessão, banco ou analytics por conveniência. O resultado é uma implementação menor, mais estável e menos sujeita a retrabalho quando as features dependentes forem construídas.

### O “grude” entre features como problema central
O ponto mais difícil em SDD não é gerar documentos, e sim fazer com que features implementadas separadamente se encaixem sem fricção. Retomando aquele problema de integração entre features já discutido, aqui ele aparece de forma concreta nas rotas, nos contratos mínimos e nas expectativas de navegação. A landing page precisa apontar para capacidades que ainda não existem completamente, sem quebrar a coerência do sistema. Por isso, a especificação precisa registrar onde a feature termina e como ela se conecta às próximas.

### Uso de stub para antecipar integração
O `getSession` em forma de stub é um mecanismo de integração provisória. Ele simula um contrato que a Feature 2 entregará depois, permitindo que a Feature 1 seja implementada agora sem bloquear o fluxo da aplicação. Isso reduz dependência temporal entre equipes ou execuções de agentes, porque a interface de integração já fica estabilizada antes da implementação real. Em SDD, esse tipo de placeholder é útil quando a conexão entre features importa mais do que a lógica definitiva naquele momento.

### Arquitetura orientada por arquivos e fluxo de execução
A especificação não fica em abstrações genéricas: ela aponta arquivos afetados, como `page.tsx`, `globals.css` e componentes da pasta `app/components`. Esse nível de detalhe transforma arquitetura em ação implementável, porque o agente ou desenvolvedor sabe onde tocar e por quê. O fluxo descrito — acesso à rota, leitura de `getSession`, renderização da página e exposição dos CTAs — funciona como um contrato de comportamento da feature. Mesmo sem API ou data model, ainda existe arquitetura, porque há estrutura, dependências e sequência de execução.

### Decisões técnicas com alternativa e trade-off
Uma decisão técnica útil não registra apenas a escolha final; ela também explicita a alternativa considerada e o trade-off aceito. Isso importa porque várias decisões da feature nascem da etapa de clarificação com a IA e podem ser revisitadas depois. Quando a especificação documenta por que um design minimalista foi adotado, por que uma stub foi usada ou por que certos elementos ficaram fora do escopo, ela preserva contexto decisório. Sem isso, mudanças futuras tendem a parecer arbitrárias e a integração entre features perde consistência.

### Critérios de aceitação convertidos em cobertura verificável
Os critérios de aceitação do PRD reaparecem na especificação como condições que a feature precisa satisfazer. Lembra da conversão de critérios em testes já estabelecida anteriormente: aqui ela se manifesta na estratégia de teste e, potencialmente, nos arquivos de test function associados. O objetivo não é apenas “ter testes”, mas garantir rastreabilidade entre requisito, implementação e validação. Quando um critério não foi totalmente definido, a especificação também registra suposições e perguntas em aberto, evitando que lacunas virem comportamento implícito.

### Rastreabilidade entre features
Rastreabilidade é a capacidade de apontar de onde uma obrigação veio e para onde ela se conecta. Na landing page, isso aparece quando a feature referencia autenticação, sessão e rota `/app` como dependências externas, sem assumir a implementação delas. Esse vínculo explícito reduz ambiguidade durante o desenvolvimento paralelo, porque cada feature sabe o que consome e o que apenas referencia. Em projetos guiados por agentes, rastreabilidade também ajuda a evitar que uma execução invente comportamento fora do combinado.

### Leitura do `plan.md` como sequência executável
O `plan.md` complementa o `spec.md` ao decompor a implementação em fases e steps. Em vez de apenas dizer “construa a landing page”, ele organiza pré-requisitos de stack, diretrizes visuais fundamentais, composição da página e etapas de verificação em uma sequência de oito passos. Isso transforma intenção arquitetural em ordem operacional, o que é especialmente útil para agentes que executam trabalho incremental. O plano não substitui a especificação: ele operacionaliza a especificação.

### Limite do plano sem controle de estado
Um plano com steps ainda não resolve, por si só, o problema de continuidade da execução. Se não existe um documento de tarefas ou outro mecanismo para marcar o que foi concluído, o agente não mantém memória operacional confiável sobre onde parou e de onde deve retomar. Esse limite já havia aparecido na discussão sobre estado de desenvolvimento; aqui ele fica evidente ao analisar um `plan.md` que organiza a execução, mas não persiste progresso. Planejamento e gerenciamento de estado são artefatos diferentes e cumprem papéis complementares.

## Transcrição

**[00:01]** E bom, pessoal, o seguinte, olha só que interessante agora, tá? A gente teve a geração da nossa feature 01, que é a nossa landing page, tá? Então, eu vou mostrar esse documento aqui e depois a gente vai fazer a implementação ali dessa feature. Depois eu vou mostrar para vocês como que a gente pode fazer uma implementação mais sem guidance. Ou como a gente pode usar uma outra skill que dá mais guidance para a IA na hora dela fazer a criação. Então, basicamente, aqui dentro da landing page, você vai perceber que eu tenho um arquivo de spec. Deixa eu fechar o Cloud Code aqui enquanto isso vai, para ficar melhor para a gente ler.

**[00:48]** Então, eu tenho aqui uma especificação. Então, ele fala o seguinte, landing page, technical specification. É um full scope, faz parte da parte core da aplicação. A complexidade dela é simples, tem um technical overview explicando o que tem que acontecer, vai aparecer VideoMax MBA, vai ter um CTA apontando para a barra register, um login apontando para a barra login, uma barra app, ele vai usar o Create Next App. vai ter um design minimalista parecendo com o HubSpot, o HubSpot é um CRM e etc. E perceba que eu não fui fundo no front-end, depois a gente vai fazer uma parte só pensada em front-end, porque merece uma atenção completamente distinta, tá? Mas se você perceber, perceba que essa barra login, barra app, barra register, ela cai exatamente no quê?

**[01:47]** naquele grude das funcionalidades. Então, esse aí é o ponto importante antes de a gente desenvolver. Daí ele traz o porquê, a Feature 1, ele está falando, vai trabalhar com o app Global CSS, o app Components, e ele vai gerar aqui para ele, vai evitar para fazer com que a Feature 2 de autenticação tenha que trabalhar, e sabe que a Feature 2 precisa de sessões, ele vai... entregar um getSession pronto como uma stub, ou seja, como um módulo fake, somente para que essa parte desse grude entre a autenticação e a landing page funcione. Então, isso aí é um ponto interessante. O que está incluso no escopo?

**[02:35]** O que está excluído? Porque vai ser lidado por outras features, ou seja, o register e o login vão ser feitos pela feature 2. A criação da sessão vai ser pela feature 2. O barra app vai ser na feature 4. O database, o RM, etc., vai ser na feature 02. Internacionalização e marketing analytics, por exemplo. Então, essas coisas estão excluídas porque eu quero focar somente no que tem. E aqui tem a arquitetura e o impacto aqui. Componentes afetados, o nome dos arquivos que ele vai gerar, aqui para mim. E o fluxo. de como que funciona essa minha landing page. Então, o visitante acessa essa barra, vai cair no page.tsx, vai pegar um getSession aqui, que vai ser uma stub, ele vai fazer o render da landing page, vai ter a chamada, A proposição da página, o register, que vai ser feito pela feature 2 de autenticação, o logo, o barra login, que também é dono dela, a...

**[03:38]** a feature 2. Então, se você perceber, o que eu acho que é mais importante antes de a gente começar a rodar código aqui, é que você entenda essas relações e como uma feature gruda na outra. O que eu diria para você é que todas as vezes que você pensar em SDD, fazer especificação sendo gerada, é difícil, é, ter um bom prompt, criar uma skill bem feita, é. Mas, mais difícil ainda é conseguir fazer com que... as features, elas consigam estar entrelaçadas, tá? E aí tem decisões técnicas. Essas decisões técnicas, galera, elas foram feitas baseadas na entrevista que eu tive ali com a IA. Então, ó, decisão, como que foi escolhido, qual que é a alternativa que foi considerada, qual o trade-off. Então, ele traz isso para as principais decisões que acabou trazendo.

**[04:32]** Daí o overview do componente, a página, global .css, e etc, e etc, e etc, assets estáticos, onde ele vai poder trabalhar, e aqui, o back-end não tem nada de API, API contratos basicamente é o page só, não tem data model, e a estratégia de teste, e também, se eu quiser, os arquivos de test function, como é que isso vai ser feito, e etc, aqui para a gente. Então, Basicamente, ele traz aqui tudo que é critério que está no PRD de aceitação para garantir que essa feature consiga cobrir todos esses critérios.

**[05:18]** E o que ele vai tomar como ele acredita que deve ser e que durante uma discussão não foi feita. Então, basicamente, são algumas perguntas aqui que ele acaba trazendo ali para a gente. Então... Essa é a base e ele fala aqui a rastreabilidade entre as features. Então, se você perceber, galera, eu acho que grande diferencial, inclusive no que você está vendo agora, apesar de ser... É difícil falar que é teórico ou é prático, porque gerar e rodar uma skill é algo prático, mas que gera documento que acaba sendo teórico. Mas você vai ver que o principal entendimento que você tem que ter é...

**[06:05]** Como você estrutura e como que você gruda uma coisa na outra. Esse aí eu acho que é o grande ponto. O outro passo aqui é o nosso plano .md, tá? Esse plano aqui, ele já é diferente, né? Porque aqui ele traz os pré-requisitos com a minha stack, tá? Daí foundational visual guidelines, ou seja, cada stage desse é uma fase. E cada item desse aqui é um step. Então, step 1, step 2, step 3. Aí passo 2, landing page composition. Step 4, step 5, step 6. Verificação e setup. Step 3 aqui, quer dizer, step 7 e step 8.

**[06:54]** Então, em oito passos, ele vai criar esse cara aqui. Se você perceber, eu não tenho aqui nenhum documento de tarefas para Ele marcar o que está feito ou não. Então, eu não estou falando ainda em armazenamento de estado, de onde que o meu agente parou, de onde que o meu agente continuou. Então, esse aí é um aspecto aqui importante para vocês. No próximo vídeo, eu vou pedir para isso ser executado finalmente, para a gente brincar e ver como é que... tudo isso aí acaba funcionando. Vamos nessa.

---

← [Criando especificação e plano](../m02-sdd-fundamentos/fc09-m02-a13-criando-especificacao-e-plano.md) · [Iniciando desenvolvimento](../m03-sdd-em-um-projeto-pratico/fc09-m03-a01-iniciando-desenvolvimento.md) →
