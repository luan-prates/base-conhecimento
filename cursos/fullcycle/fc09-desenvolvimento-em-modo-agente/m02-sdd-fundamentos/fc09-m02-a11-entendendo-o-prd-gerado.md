---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD - Fundamentos"
aula: 11
titulo: "Entendendo o PRD gerado"
duracao: "09:16"
status: transcrita
conteudo_id: 17775
video_id: "6938dc36-17a1-4220-969e-7aed6224b8be"
temas: []
---

# Entendendo o PRD gerado

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD - Fundamentos](fc09-m02-sdd-fundamentos.md)

← [Interagindo com a Skill](../m02-sdd-fundamentos/fc09-m02-a10-interagindo-com-a-skill.md) · [Spec-writer](../m02-sdd-fundamentos/fc09-m02-a12-spec-writer.md) →

## Resumo da plataforma

### PRD como leitura operacional do produto
Um PRD útil não serve apenas para descrever uma ideia de produto; ele organiza o sistema em partes que podem ser implementadas e validadas. Retomando a estrutura já vista do PRD, o ponto central aqui é aprender a ler o documento como um mapa de comportamento do produto. No caso do Videomax, o PRD define uma plataforma web privada, em single-user mode, com contas isoladas, upload de vídeos, transcrição por IA, sumarização e busca no conteúdo transcrito. Essa leitura já delimita escopo, fluxo principal e responsabilidades do sistema sem entrar ainda em decisões técnicas detalhadas.

### Escopo funcional do Videomax
O produto atende usuários que querem armazenar vídeos próprios e extrair valor deles por meio de transcrição e resumo. O fluxo principal começa no upload por drag and drop, passa por processamento em background com validação, uso do OpenAI Whisper para transcrição e GPT-4 Nano para sumarização, e termina na disponibilização do resultado ao usuário. Há também uma área administrativa separada, o que introduz um segundo eixo funcional além da jornada do usuário comum. Esse tipo de descrição importa porque define o que o sistema precisa entregar antes de qualquer decomposição em tarefas.

### Personas e perfil de uso como restrições de produto
As personas não aparecem no PRD apenas como marketing; elas impõem restrições concretas à experiência. Quando o documento diz que o uso será por desktop ou laptop, sem prioridade para mobile, e que a interface deve ser clean e minimalista, ele está reduzindo ambiguidade de implementação. O mesmo vale para a expectativa de esperar alguns minutos pela transcrição: isso informa que o processamento é assíncrono e que a experiência precisa acomodar latência real. Essas definições evitam que a implementação otimize o aspecto errado.

### User stories como descrição da interação
As user stories registram o sistema do ponto de vista de quem o usa ou do próprio sistema quando a ação é automática. Retomando a relação entre stories e features já estabelecida, o avanço aqui é perceber que as stories descrevem a sequência de interação: ver a landing page, criar conta, fazer login, enviar vídeo, acompanhar processamento, organizar biblioteca e consumir o resultado. Quando a formulação muda de “como usuário” para “como sistema”, o PRD está marcando explicitamente uma automação de backend, como validação, transcrição, sumarização e retry. Essa distinção ajuda a separar interface visível de comportamento interno obrigatório.

### Features e capacidades não são a mesma coisa que stories
A story expressa intenção e experiência; a feature agrupa capacidades necessárias para tornar essa intenção executável. Por isso, uma landing page pode exigir rota pública, nome do produto, supporting paragraph, CTA e link de login, mesmo que a story do usuário pareça simples. O valor dessa separação é impedir que a implementação trate uma necessidade de produto como um bloco vago. A feature transforma a expectativa em capacidades observáveis, sem ainda cair em especificação técnica de baixo nível.

### Experiência esperada e tratamento de erro
A experiência esperada complementa a feature ao explicitar o que o usuário deve conseguir perceber durante o uso. No fluxo de autenticação, por exemplo, não basta existir login; o sistema precisa responder com erros adequados para credenciais inválidas, conta duplicada e senha fraca. Isso eleva o PRD de uma lista de telas para um contrato de comportamento. Em produtos guiados por IA, essa clareza é especialmente importante porque respostas genéricas tendem a omitir bordas e falhas operacionais.

### Dependências entre features no fluxo de upload
Retomando o problema de integração entre features já discutido, o upload de vídeo mostra por que dependência não é detalhe secundário. O path do vídeo produzido por uma feature precisa ser consumido por outras etapas do pipeline, como processamento, transcrição e exibição posterior na library. Se essa ligação não estiver explícita, cada parte pode ser implementada isoladamente e ainda assim o sistema falhar como produto integrado. O PRD precisa, portanto, registrar não só o que cada feature faz, mas o que ela fornece para as demais.

### Out of scope como mecanismo de contenção
A seção de out of scope não é decorativa; ela restringe o espaço de decisão da implementação. Quando o documento declara o que o sistema não terá, ele reduz deriva de escopo e evita que a IA ou a equipe adicionem comportamentos não solicitados. Isso é particularmente importante em geração assistida, onde o modelo tende a completar lacunas com suposições plausíveis, mas indevidas. Delimitar ausências é tão importante quanto listar funcionalidades.

### Diagrama de dependências e prioridade
O gráfico de dependências transforma relações textuais em uma visão de execução. Ele mostra o que pode ser feito em paralelo, o que precisa vir antes e qual é a prioridade relativa entre as features, conectando diretamente com o planejamento incremental já tratado em outras partes do capítulo. Essa visualização reduz risco de desenvolvimento fora de ordem e ajuda a identificar foundations implícitas. Em projetos com múltiplos agentes ou frentes paralelas, esse mapa é um artefato de coordenação, não apenas de documentação.

### Critérios de aceitação por feature e entre features
Critério de aceitação é o contrato mínimo que permite afirmar que uma feature funciona de fato. Aqui, o ponto novo é que os critérios não se limitam à validação isolada de cada feature; eles também cobrem cross-feature integration, isto é, verificam se uma feature se conecta corretamente à outra. Isso fecha a lacuna comum em que landing page, autenticação, upload e library existem separadamente, mas não formam uma jornada contínua. Em SDD, essa camada de validação é o que transforma especificação em referência operacional para desenvolvimento e verificação.

## Transcrição

**[00:00]** Bom, pessoal, o PRD gerado aqui para a gente. Então, olha só, o PRD Videomax, ele está trabalhando. O Videomax é uma plataforma web que deixa usuários individuais fazer upload de vídeos pessoais e automaticamente recebe um timestamp, ou seja, a transcrição. Gerada por IA com um resumo do conteúdo e também o cara pode fazer a busca nas transcrições, no próprio material, pode ser para estudantes, para profissionais que querem consumir horas de aulas gravadas, reuniões, etc. O produto é organizado na área de uma forma privada, single user mode. As contas são de forma isolada, tem um processo de drag and drop para o vídeo e o background, o processo de transcrição de background que vai acontecer, vai validar as regras, vai chamar o OpenAI Whisper, vai fazer a transcrição, vai gerar o sumário, vai utilizar o GPT-4 Nano.

**[01:04]** Quando processar o processo completo, o usuário consegue ver ali. Então, basicamente... Tem uma parte de administração, ou seja, quem é administrador vai ter ali um ex-admin para ele. Daí tem problema, oportunidade, eu não vou ficar passando por muitos desses aspectos, mas aqui tem interessante que eu falei na hora da geração, quem que vai ser? São criadores de conteúdo, profissionais, estudantes e usuários comuns que querem ter arquivos dos vídeos deles e etc. Então, eu coloquei esses três tipos de persona. E aqui tem o profile, ou seja, o perfil dessas pessoas normalmente como que elas trabalhariam dentro desse nosso sistema. Ou seja, tem que ter uma forma simples de fazer um drag and drop nas interfaces, não esperando compatibilidade mobile nesse momento.

**[01:57]** Tem que priorizar uma forma clean, minimalista de experiência. Tem que esperar alguns minutos para fazer a transcrição, e acessar a plataforma através de um desktop, um laptop, com login e senha ali trabalhando. Coisas importantes aqui são objetivos. Então, o objetivo principal é entregar, prover, organizar e manter e vai habilitar uma área de admin onde a gente pode administrar os usuários. Métricas de sucesso e as user stories. Galera, aqui que eu acho que é uma das partes mais importantes desse nosso PRD. Porque a partir dessas user stories, na realidade, elas foram mapeadas através das features que ela acaba utilizando.

**[02:45]** Então, a landing page, como um visitante, eu quero ver uma landing page minimalista, com um clear value proposition, que eu consiga entender o que a plataforma faz. Como visitante, eu quero poder criar uma conta, ou seja, ter uma call to action para criar uma conta, ali, sem eu ter que ficar procurando muito, e retornar ao visitante um link de login no topo ali para ele. Ali é, como sistema de autenticação, Eu, como visitante, quero me registrar com e-mail e senha, Então, eu posso iniciar o uso da plataforma. Eu, como usuário, Eu quero poder fazer o login com as minhas Credenciais para acessar a minha private library. Eu, como usuário, Eu quero poder fazer o logout. Então, se você perceber, são as histórias de usuário. Ou seja, Aqui, eu estou contando basicamente passo a passo tudo que o sistema vai poder.

**[03:38]** Então, ó, vídeo upload. Como usuário, eu quero poder fazer o drag na drag zone. Eu quero ver o progresso do que está sendo feito no background do meu vídeo, né? Quando eu começo a subir. Como usuário, Eu quero poder bloquear e limpar essa mensagem ou... Principalmente quando der ali passado os 2 GB. Como usuário, Eu quero que fique visível o vídeo na minha Library enquanto está sendo feito o upload, Colocando o que está em processamento. Na minha Video Library, eu quero poder fazer isso. Para organizar minhas pastas, eu quero ter isso. Para organizar minhas tags, Eu quero ter isso. Para eu fazer o processo de background, Então, ele fala como sistema, e não mais como usuário, Eu quero automaticamente pegar cada novo upload, Fazer a validação, transcrição, Sumarização e geração para o usuário final poder ver o vídeo.

**[04:29]** Como sistema, eu quero fazer um retry de três vezes. Como usuário, eu quero poder agora aqui ver, validar e transcrever. Então, Olha só que interessante como acaba gerando tudo isso. Então, Aqui, basicamente, são as features que a gente tem. Mas, se você olhar... A gente não está falando necessariamente de feature. Nós estamos falando de stories de usuário, Como que o usuário interage com o sistema. Porque as funcionalidades, elas ficam aqui. Funcionalidade 1, capacidades. Preciso de uma rota pública, nome do produto, Short supporting paragraph, Chamada para ação, login, minimalista.

**[05:18]** A gente não está falando de qualidade front-end. Esse aí é um outro aspecto que a gente vai poder ver utilizando outras ferramentas. Eu não estou focando em zero em qualidade de front-end, Onde a gente poderia sim, completamente, fazer dando outras especificações. A experiência que eu espero, que o usuário consiga acessar, Ver a CTA, o Call to Action, que ele consiga navegar, Ver a barra, que ele consiga criar a conta, Que ele consiga clicar para poder fazer a autenticação no login. A autenticação. O que vai ter as capacidades? Ou seja, Quais são essas funcionalidades? Qual é a experiência que o usuário vai ter? Erro. Quando as credenciais estiverem inválidas. Tem que ter e-mail e password inválido.

**[06:06]** Quando ele duplicar, uma conta já existe. O password está fraco. Então, é uma forma de trabalhar com erro. Video upload. Aqui, a gente vai começar a entrar em relação à dependência entre features. Ou seja, Para eu poder fazer o vídeo upload, Eu tenho que prover o path do vídeo para Diversas outras features. Eu não quero entrar nesse aspecto ainda, porque a gente vai entrar quando a gente for fazer o desenvolvimento em paralelo. Mas basicamente aqui a gente tem as features, todas que vão ser desenvolvidas com todos os detalhes dela. Perceba que os nossos detalhes aqui, eles são extremamente, não são técnicos. Grande parte disso não são técnicos de forma nenhuma.

**[06:52]** A administração, ela tem detalhes muito básicos, principalmente de rotas. E aqui o que não vai ter no nosso sistema de forma específica. Aqui está out of scope para garantir que a IA não tenha que fazer absolutamente nada. E aqui tem o gráfico de dependências das features. O que eu posso fazer junto, o que eu posso fazer em paralelo e tudo mais, e qual o nível de prioridade que ele traz baseado em toda aquela entrevista e ele gera um diagrama dessas dependências aqui para a gente. E aqui a gente entra nos aspectos mais importantes, que é o critério de aceitação. O que significa? É uma forma de eu conseguir validar, é um contrato de validação para garantir se o sistema está funcionando. Para cada feature, eu tenho que conseguir fazer com que isso funcione.

**[07:41]** Isso aqui vem de onde? Vem das nossas histórias de usuário, das features, vem do que está fora de escopo, e da experiência que a gente espera. Para cada feature, esses critérios de aceitação são mínimos que a gente precisa. E aqui eu não estou falando necessariamente só em navegação. Então, aqui tem por feature, mas também você vai ver que eu tenho cross features integration. Ou seja, são critérios de aceitação onde eu garanto que uma feature vai grudar na outra. E essa é a maior parte onde grandes sistemas e frameworks de SDD acabam deixando o passar batido, onde as features não se conversam. Com esses critérios de aceitação dessa forma, eu consigo mostrar a dependência de uma feature na outra, fazendo com que uma fique colada na outra, e para isso eu coloco os critérios de como eu faço essas dependências se encontrarem. Então, a gente vai ver isso aí com calma ali nos nossos, como se diz?

**[08:45]** Nos nossos gráficos ali do PRD. Eu sei que está bastante teórico, mas a gente já vai começar a colocar ali a mão na massa. Mas, novamente, galera, a gente está falando sobre SDD, a gente está falando sobre especificação. Isso aqui é a parte mais importante de tudo que a gente vai desenvolver. Vem a partir de uma especificação, você tem que entender isso aí com clareza. Então, vamos seguir, porque tem bastante coisa aí para a gente ver.

---

← [Interagindo com a Skill](../m02-sdd-fundamentos/fc09-m02-a10-interagindo-com-a-skill.md) · [Spec-writer](../m02-sdd-fundamentos/fc09-m02-a12-spec-writer.md) →
