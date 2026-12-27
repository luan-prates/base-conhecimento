---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Introdução a Harness Engineering"
aula: 3
titulo: "General-purpose harness"
duracao: "06:01"
status: transcrita
conteudo_id: 17879
video_id: "e8d2b5be-6ab7-426e-ae69-aef74c8aea50"
temas: []
---

# General-purpose harness

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Introdução a Harness Engineering](fc09-m05-introducao-a-harness-engineering.md)

← [O que é Agent Harness](../m05-introducao-a-harness-engineering/fc09-m05-a02-o-que-e-agent-harness.md) · [User Harness](../m05-introducao-a-harness-engineering/fc09-m05-a04-user-harness.md) →

## Resumo da plataforma

### General-purpose harness

General-purpose harness é o ambiente base que permite a um agente operar de forma útil dentro de uma ferramenta de desenvolvimento. Retomando a ideia de harness como mecanismo de limites, aqui o ponto novo é que esse papel não aparece apenas em sistemas altamente customizados: ele já existe em produtos amplamente usados, como Cloud Code, Codex, Gemini, GitHub Copilot e Cursor. Quando a ferramenta conversa com o agente, mantém um loop de execução e oferece meios para ele agir ao longo do tempo, ela já está funcionando como harness. O caráter “general-purpose” indica que esse ambiente foi desenhado para servir a muitos projetos, não para um caso específico.

### Ferramentas de desenvolvimento como harness

Uma plataforma agêntica pode ser chamada de ambiente de desenvolvimento e, ao mesmo tempo, de harness, porque essas duas descrições não se excluem. O nome “plataforma” enfatiza a experiência de uso; o nome “harness” enfatiza os mecanismos que enquadram o comportamento do agente. SDKs, CLIs e IDEs entram nessa categoria quando fornecem agent loop, contexto persistente, permissões, hooks, sandboxing e acesso a tools. A presença combinada desses elementos transforma a ferramenta em um corpo operacional para o modelo.

### Mecanismos que caracterizam o harness

O harness não se resume a uma interface bonita ou a um chat acoplado ao modelo. Ele existe quando há infraestrutura para execução contínua, isolamento e interação controlada com o ambiente. Persistência de contexto mantém continuidade entre passos; sistema de permissão restringe ações; hooks permitem pontos de extensão; sandboxing reduz risco operacional. Esses mecanismos fazem a ferramenta deixar de ser apenas um frontend e passar a coordenar como o agente trabalha.

### Harness em diferentes níveis de abstração

O mesmo conceito aparece tanto em componentes de baixo nível quanto em aplicações prontas para uso. Cloud SDK e Codex Core, mesmo sendo mais próximos da infraestrutura, já possuem mecanismos de harness; Cloud Code, Codex App, Codex CLI, Gemini CLI, GitHub Copilot e Cursor expõem isso em formatos mais acessíveis ao desenvolvedor. A diferença principal está no nível de abstração e no grau de acabamento da experiência, não na ausência do harness. Por isso, uma CLI também pode ser harness, assim como uma IDE.

### Cloud Code como exemplo de desacoplamento entre modelo e ambiente

Na imagem referenciada do Cloud Code, o modelo não aparece operando sozinho: ele atua dentro de um ambiente que fornece isolamento, orquestração e integração com componentes externos. Esse arranjo ilustra a separação entre “cérebro” e “corpo”: o modelo responde pela capacidade inferencial, enquanto o harness organiza sessões, tools, MCP e demais recursos necessários para executar tarefas. O resultado prático é que o modelo passa a agir em um sistema controlado, em vez de interagir diretamente com o mundo sem mediação. Esse desacoplamento torna o comportamento mais administrável.

### Controle do modelo e comunicação com o entorno

Dizer que o harness “controla o modelo” não significa substituir a inteligência do modelo, e sim enquadrar como ela é aplicada. O harness media a comunicação com arquivos, ferramentas, sessões e outros componentes ao redor do modelo para produzir resultados úteis no fluxo de programação. Em vez de deixar o agente agir de forma solta, a plataforma define por onde ele pode operar e quais recursos pode usar. Esse controle é o que permite transformar capacidade probabilística em comportamento operacional consistente.

### Neutralidade do harness genérico

Um general-purpose harness é neutro no sentido de que entrega a mesma base para todos os usuários. Ele oferece um “carro igual para todo mundo”: o ambiente inicial, os mecanismos de execução e os limites fundamentais são compartilhados. A especialização surge depois, quando cada desenvolvedor ajusta esse ambiente para o próprio contexto e vai refinando o uso para um tipo de problema. O harness genérico, portanto, não resolve sozinho o caso específico, mas cria a base estável sobre a qual a customização pode acontecer.

## Transcrição

**[00:00]** Bom, pessoal, seguinte, tá? Vídeo anterior eu falei um pouco sobre agent harness, né? Então, se você não é o modelo, você é o harness, tá? Mas as coisas, elas não precisam chegar nesse limite. Por que que eu tô dizendo? Porque... Se você perceber, hoje em dia, quando você está utilizando uma ferramenta de AI, por exemplo, um Cloud Code, um Codex, um Gemini, um GitHub Copilot, etc., você vai perceber que essas ferramentas, a gente consegue fazer muita coisa nela. Você pode pegar um cursor, você pode pegar qualquer tipo de ferramenta. Essas ferramentas, na realidade, acabam se tornando um ambiente de desenvolvimento. Então, se ela é um ambiente de desenvolvimento, se ela fala ali com o seu agente, se ela dá ferramentas para o seu agente, se ela tem um loop para que o seu agente vá construindo as coisas ao longo do tempo, isso é um harness.

**[00:55]** Então, o que a gente pode dizer também é que ferramentas de codificação, SDKs e todo tipo de ferramenta que fornece um ambiente base para a gente desenvolver, desde que seja, por exemplo, um agent loop. Persistência de contexto, sistema de permissão, hooks, sandboxing, qualquer tipo de tool que você vai trabalhar no final das contas, isso é um agent harness. O grande ponto nesse caso é que essas ferramentas acabam se tornando um harness base, ou seja, é aquele ambiente básico entre aspas neutro. que vai servir ali para todo mundo. Ou seja, acaba sendo algo geral. Mas isso não deixa de ser Harness. Então, se eu pegar meu Cloud SDK, se eu pegar o Codex Core, apesar desses caras serem de baixo nível, eles possuem mecanismos de Harness. Se você pegar Cloud Code, Codex App, ou Codex CLI, o Gemini CLI, GitHub Copilot, o Cursor e etc., essas ferramentas... Mesmo que sejam CLIs, por exemplo, ou até mesmo o cursor que ele trabalha ali, por exemplo, como uma IDE, ainda assim ele tem mecanismos de harness para conseguir fazer com que o agente codifique, que ele utilize ferramentas, que ele utilize a própria inteligência, que a ferramenta comece a dar...

**[02:30]** para que o agente se comporte cada vez melhor. Então, o ponto importante aqui que eu queria que você se ligasse é que toda vez que você ouvir falar porque o harness do Cloud Code, porque o harness do Codex, porque o harness disso, porque o harness daquilo, isso significa que aquele ambiente, aquela plataforma, ela está servindo como harness para conseguir se comunicar com a gente para que o agente consiga fazer algo. Mais específico para você. Agora, se você perceber, isso aqui é um general purpose harness, ou seja, é um harness genérico, vamos dizer assim, que serviria basicamente para qualquer tipo de projeto, beleza? Então, essa aqui é a ideia aqui.

**[03:17]** Se você olhar aqui, tá? Isso aqui está uma das... Imagens, tem um artigo inclusive da Anthropic que fala, Escalando agentes gerenciáveis, Como que eu consigo desacoplar o cérebro do corpo. Então, olha só que interessante, Aqui ele traz basicamente a ideia principal de como o Cloud Code funciona. E se você olhar, deixa eu aumentar esse zoom aqui para ficar melhor, O que ele está querendo dizer aqui? Eu tenho o meu Cloud Code, que é o Harness, ou seja, É o cara aqui que no meio da História dá todo o ambiente para que o modelo, Aqui nesse caso, junto com o Cloud Code, Consiga ter um ambiente de isolamento para que ele consiga executar as tarefas.

**[04:10]** Ele tem orquestração de agentes, ele tem... Ou seja, ele pode ter um MCP, Ele pode ter as ferramentas que são criadas para que o Cloud Code, Por exemplo, eu possa utilizar. Eles têm o gerenciamento de sessões, Para que eu tenha diversas sessões, para que cada sessão seja individual, etc. Então, se você perceber, o Harness, na realidade, ele acaba controlando o modelo, Certo? E também conseguindo se comunicar com componentes e ambientes, né? Que estão em volta do modelo para que a gente consiga ter o resultado Que a gente tem na hora que nós estamos programando ali no dia a dia. Então, A grande sacada aqui, que eu queria que vocês ligassem, é...

**[04:59]** Toda vez que você estiver programando em qualquer tipo de ferramenta, Você pode chamar o Cloud Code, O Codex, etc., como uma plataforma de desenvolvimento? Sim, ele é uma plataforma de desenvolvimento. Mas a gente tem que entender que essa plataforma de desenvolvimento, Essa plataforma agêntica, Esse sistema de gerenciamento de agentes, Porque ele gerencia agentes, ele é um Harness, Porque ele consegue trazer esse tipo de limitação. Beleza? Então, Isso aqui é somente para clarificar e deixar bem neutro que nós Temos ali algo que a gente pode chamar de General Purpose Harness, Que no final das contas é o que todo mundo conhece. Aqui a gente tem um carro igual para todo mundo. Agora, Quando cada piloto sentar no seu carro, vai fazer os seus ajustes e cada ajuste, No final das contas, vai sendo cada vez mais fino.

**[05:55]** Para resolver um determinado tipo de problema. Fechou? Então, é isso aí.

---

← [O que é Agent Harness](../m05-introducao-a-harness-engineering/fc09-m05-a02-o-que-e-agent-harness.md) · [User Harness](../m05-introducao-a-harness-engineering/fc09-m05-a04-user-harness.md) →
