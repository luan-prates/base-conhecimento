---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD - Fundamentos"
aula: 13
titulo: "Criando especificação e plano"
duracao: "04:07"
status: transcrita
conteudo_id: 17777
video_id: "6b43c6f4-d4d0-456f-89b6-3de2b1605641"
temas: []
---

# Criando especificação e plano

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD - Fundamentos](fc09-m02-sdd-fundamentos.md)

← [Spec-writer](../m02-sdd-fundamentos/fc09-m02-a12-spec-writer.md) · [Analisando especificação e planos gerados](../m02-sdd-fundamentos/fc09-m02-a14-analisando-especificacao-e-planos-gerados.md) →

## Resumo da plataforma

### Da especificação de produto para a especificação técnica
A especificação técnica nasce do PRD, mas muda o foco: sai do que a feature deve entregar e entra em como ela será estruturada para implementação. Como o PRD já definiu escopo, capacidades e dependências, o Spec Writer usa esse artefato como base para produzir decisões mais operacionais. Isso reduz ambiguidade logo no início da execução e transforma requisitos funcionais em decisões de arquitetura, stack e organização da feature.

### Leitura de contexto e estado do projeto
Antes de propor a implementação, a ferramenta inspeciona o diretório e identifica o estado da codebase. Quando o projeto está em `Greenfield only`, com apenas um PRD disponível, a especificação depende quase totalmente desse documento para inferir estrutura inicial e restrições. Essa leitura é importante porque a recomendação técnica muda bastante entre um projeto sem código existente e um projeto que já possui padrões consolidados.

### Feature de foundation como ponto de partida
Retomando a ideia de foundation features já estabelecida, a landing page entra como base porque influencia decisões que podem se propagar para várias features posteriores. Mesmo sendo simples do ponto de vista funcional, ela força escolhas estruturais como framework, roteamento, estilo global e convenções de organização. Por isso, uma feature aparentemente pequena pode ter impacto desproporcional na arquitetura do restante do sistema.

### Sumário técnico inicial da feature
O primeiro resultado útil da geração é um sumário técnico que reconstrói a feature em termos implementáveis. No caso da landing page, isso inclui uma página pública na rota `/`, presença de CTA como `Create Account`, acesso a login e descrição do fluxo esperado. Esse resumo funciona como ponte entre o PRD e a etapa de clarificação técnica, porque delimita o que será detalhado a seguir.

### Entrevista técnica guiada por recomendações
A entrevista técnica não serve apenas para coletar respostas; ela também propõe alternativas concretas para acelerar decisões. Em vez de perguntar genericamente qual stack usar, a ferramenta sugere opções como Next.js, App Router, TypeScript e React 19, permitindo confirmar, ajustar ou substituir cada escolha. Esse formato é valioso porque transforma a especificação em um processo de decisão assistida, e não apenas em preenchimento manual de requisitos.

### Recomendações de stack e liberdade de substituição
As sugestões da ferramenta são recomendações, não imposições. Se ela propõe Next.js 15, por exemplo, ainda é possível responder com Next.js 16, ou até trocar completamente de stack para Go ou Java, desde que isso continue coerente com a feature e com o projeto. A utilidade da recomendação está em oferecer um ponto de partida tecnicamente plausível, reduzindo o custo de decidir do zero.

### Clarificação arquitetural progressiva
À medida que a entrevista avança, as perguntas deixam de ser superficiais e passam a tratar de estrutura real de implementação. Questões sobre `Global CSS`, uso de Tailwind, módulos e padrões de organização ajudam a explicitar decisões que, se ficarem implícitas, costumam gerar inconsistência entre features. O ganho aqui não é apenas documentação melhor; é a redução de espaço para interpretações divergentes durante a execução.

### Edge cases como mecanismo de robustez
Uma parte especialmente valiosa da entrevista é a exploração de edge cases. Quando a ferramenta pergunta o que fazer em situações menos óbvias, ela força a especificação a cobrir comportamentos que normalmente seriam esquecidos em uma primeira passagem. Isso melhora a qualidade da implementação porque a IA passa a operar com regras mais completas e com menos necessidade de improviso durante o desenvolvimento.

### Especificação mais profunda, implementação mais previsível
A profundidade da entrevista define o grau de previsibilidade da implementação. Quanto mais detalhadas forem as respostas sobre arquitetura, comportamento e exceções, mais claro fica o caminho que a IA deve seguir ao desenvolver a feature. Em SDD, esse aprofundamento não é burocracia: é o mecanismo que converte intenção vaga em instrução técnica executável.

## Transcrição

**[00:00]** Bom, pessoal, que nem o vídeo anterior, como eu falei para vocês, vamos nessa aqui para gerar a nossa especificação. O que eu quero fazer aqui, basicamente, é eu vou colocar um spec writer e eu vou falar que eu quero gerar a especificação baseada no meu PRD da feature 01, ok? E aqui eu vou dar um enter agora aqui para a gente e vamos ver como é que o Cloud vai se comportar e como que essa parada vai funcionar aqui também, tá? Então, ó. Ele vai ler o nosso diretório, provavelmente vai tentar entender o nosso projeto, mas principalmente ele vai ter que ler o nosso PRD e baseado nesse PRD ele vai entrar naquele momento onde a gente faz as entrevistas técnicas, tá?

**[00:48]** E daí na hora que ele começar muito a entrevista técnica, eu vou parar e vou trazer para vocês olharem como é que ficou esse nosso primeiro arquivo, tá? Esse arquivo é o mais simples porque é uma landing page que não tem praticamente nada ali para a gente, então acaba sendo ele mais tranquilo ali na hora dele ser gerado. Então vamos só aguardar ele pensar aqui para a gente poder trabalhar. E olha só o que ele gerou aqui de cara, olha só que interessante. Baseado na minha análise, isso aqui é uma landing page, que é uma feature de foundation, e o sumário técnico aqui é... É uma página pública que não tem indicação, que ao acessar um barra, ele vai ter uma CTA, Create Account, vai ter um login, como que funciona e tudo mais.

**[01:43]** O Codebase State é um Greenfield only, somente com um PRD. O PRD foi carregado com as capacidades, experiências e etc. E aqui ele começa com a entrevista já de cara, entendeu? E ele vai sugerir aqui, por exemplo, o Next .js. Esse projeto pode afetar todos os layers das features. eu posso ter uma recomendação de usar o Next. Eu poderia falar, eu quero usar Go, posso querer usar o Next .js, eu quero poder usar Java, não tem problema nenhum. E eu quero utilizar com App Router, com esse padrão, usando TypeScript, com React 19 e etc. Outras alternativas consideradas. E pergunta, você confirma que pode ser um Next .js 15? Eu vou colocar, eu quero o Next .js, sei lá, 16, tá? e etc.

**[02:33]** E aí, ele vai ficar cada vez mais crítico, né? E como é que você imagina isso? Você vai ter um Global CSS, você vai trabalhar com Tailwind, quais são os módulos? Ele sempre vai trazer uma recomendação ali pra você. Eu gosto muito desse tipo de entrevista, por quê? Porque ele faz a pergunta e ele traz alternativas pra você. E ele traz também recomendações do que ele acha. Ou seja, vira não só uma entrevista, mas vira uma sessão de brainstorming aqui com você e com a gente. E aí fica muito louco, porque no final das contas, você tem muito mais clareza e o mais interessante é que ele começa a perguntar muito sobre edge cases.

**[03:21]** Se acontecer isso, o que você faz? Mas se acontecer isso e você começa a ter acesso... a perguntas e a detalhes arquiteturais que raramente você mesmo iria pensar. E como isso acaba dependendo do nível de profundidade que você quiser ir até o fim, cada vez mais fundo, isso vai ficar muito, mas muito mais claro de como que a IA vai desenvolver o seu projeto. Então, novamente, eu poderia passar aqui meia hora, o tempo que fosse necessário para fazer a geração dessa feature. Então, o que eu vou fazer, eu vou fazer igual eu fiz com o PRD, pra gente não ficar até amanhã aqui, porque daí a gente já consegue ir um pouco mais pra prática. Fechou? Então, vamos nessa, galera!

---

← [Spec-writer](../m02-sdd-fundamentos/fc09-m02-a12-spec-writer.md) · [Analisando especificação e planos gerados](../m02-sdd-fundamentos/fc09-m02-a14-analisando-especificacao-e-planos-gerados.md) →
