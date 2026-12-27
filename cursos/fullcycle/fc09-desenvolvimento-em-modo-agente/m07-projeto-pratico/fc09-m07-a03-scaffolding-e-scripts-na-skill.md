---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "Projeto prático"
aula: 3
titulo: "Scaffolding e scripts na skill"
duracao: "05:13"
status: transcrita
conteudo_id: 17968
video_id: "676869a8-eb8b-4070-80f0-da6b8ecec026"
temas: []
---

# Scaffolding e scripts na skill

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [Projeto prático](fc09-m07-projeto-pratico.md)

← [SKILL.md e Referencias](../m07-projeto-pratico/fc09-m07-a02-skill-md-e-referencias.md) · [AGENTS.md](../m07-projeto-pratico/fc09-m07-a04-agents-md.md) →

## Resumo da plataforma

### Templates e scaffold como ponto de partida
Retomando o uso de scaffolding já estabelecido, a aplicação aqui ganha uma camada operacional: a skill pode apontar para um template pronto ou acionar um scaffold básico para gerar o esqueleto inicial do projeto. Isso evita começar de um diretório vazio e reduz decisões repetitivas na criação de novos serviços. Nem sempre compensa manter esse mecanismo, porque o custo de padronização só se justifica quando a estrutura precisa ser reaplicada com frequência, inclusive em escala de equipe.

### Scripts dentro da skill
A skill pode ser autocontida ao incluir uma pasta `scripts` com utilitários executáveis, em vez de depender apenas de instruções textuais em `skill.md`. Nesse arranjo, um arquivo como `scaffolding.sh` funciona como ponto de entrada e delega a lógica mais detalhada para um script em JavaScript. A separação entre shell script, argumentos, nomes e comandos evita concentrar tudo em um único arquivo grande e facilita manutenção, leitura e evolução do fluxo.

### Fluxo interativo de geração do projeto
O scaffold pode conduzir a criação do projeto por perguntas objetivas, como nome da aplicação, uso da pasta atual ou de uma nova pasta, inclusão de back-end e front-end, ativação de Prisma, instalação de dependências, execução de gates e inicialização do Git. Esse formato transforma decisões arquiteturais e operacionais recorrentes em entradas explícitas, em vez de deixá-las implícitas para a IA inferir. O resultado é um bootstrap reproduzível, com menos ambiguidade e menor risco de esquecer etapas importantes.

### Execução direta ou mediada pela IA
O script pode ser executado manualmente por um caminho como `.claude/skills/clean-arc/scripts/scaffolding.sh`, mas esse não é o ponto central. A mesma ação pode ser delegada ao agente, pedindo que ele execute o scaffold para criar a base do projeto. A diferença importante é que a skill não serve apenas para documentar como fazer, mas para dar à IA meios concretos de fazer.

### Skill como parte do harness
Lembra da skill como camada operacional do projeto? Aqui ela deixa de ser apenas orientação e passa a incorporar automação executável, tornando-se um componente efetivo do harness. Quando a skill reúne instruções, referências e scripts, ela cria um ambiente em que a IA consegue preparar o terreno antes de escrever código de negócio.

### Base pronta antes do desenvolvimento
Antes de entrar em regras de negócio, DDD e implementação funcional, o projeto precisa de uma base consistente para nascer. O scaffold entrega essa base ao instalar dependências, organizar arquivos e deixar o ambiente pronto para os próximos scripts, como `scripts/init`. A consequência prática é simples: o desenvolvimento começa sobre uma fundação padronizada, e não sobre decisões improvisadas a cada novo projeto.

## Transcrição

**[00:01]** Bom, pessoal, agora que eu tenho essas minhas referências com a minha skill e tudo mais, o que você pode fazer que pode ajudar, aí vai depender do seu nível de preciosismo ou não, é o quê? Dentro de templates, por exemplo, você pode criar uma pasta chamada templates e dentro de templates você pode criar um projeto inicial ou você tem um scaffold básico que vai te ajudar... a gerar o esqueleto de arquivos daquilo que você precisa, tá? Então, isso pode ajudar. Nem sempre vale a pena, então vai depender muito de como você vai trabalhar, principalmente se isso vai ficar espalhado pela empresa ou não e tudo mais. Eu criei aqui um exemplo, tá? E como que eu criei nesse caso? Eu criei através do quê? Dentro de uma pasta scripts, você vai perceber que eu tenho diversos arquivos aqui dentro, tá? Um desses arquivos, olha só a quantidade de arquivos que a gente tem aqui, depois a gente vai falar desses caras, tá?

**[01:01]** Mas um desses arquivos é o meu arquivo de scaffolding, que é o meu scaffolding .sh. Esse cara aqui, no final das contas, ele vai chamar o meu arquivo, o meu JavaScript aqui, que vai começar a rodar diversos programas que estão dentro desse meu scaffolding aqui dentro. Então, eu tenho comandos, argumentos, os nomes, etc. Eu pedi para ele deixar bem separado para ficar um pouco mais fácil de eu trabalhar para não ficar uma linguiça só. Basicamente, é isso que eu acabei fazendo. E por que esse cara funciona dessa forma? Eu criei esse cara apenas para dar o exemplo aqui. Então, somente para você saber. Não fiquei revisando detalhes, melhorando o código, mas é somente para te dar uma ideia do que você poderia fazer.

**[01:47]** Por exemplo, eu posso chegar aqui. em relação à parte usando a minha própria skill e eu posso chamar ou executar diretamente o meu arquivo .sh aqui no meu caso, então se eu quiser eu dou um .cloud barra skills clean arc e daí eu tenho scripts e daí eu posso dar um scaffold .sh aqui pra mim E esse cara, olha o que ele vai falar aqui para mim. Como que vai ser o nome da minha aplicação? Eu vou colocar um ponto aqui para ele criar o nome do meu projeto. Eu vou chamar de Video Max. Vou colocar. Você quer criar uma nova pasta dentro do projeto ou na pasta atual?

**[02:34]** Vou dar na pasta atual. O diretório não está em branco. Se você mesmo assim quer persistir os arquivos, substituir... Sim, eu quero. Você quer somente back-end ou back-end e front-end? Eu vou falar, eu quero que os dois, tá? Você quer ativar o post-brisco prisma? Sim. Você quer que instale as dependências? Sim. Você quer rodar os gates depois do scaffolding? Depois a gente vai falar sobre gates especificamente, tá? Eu vou falar que sim. Você quer que inicialize o git? Sim. Yes, yes, yes, yes? Yes. E agora ele vem aqui. Vai criar meu projeto e vai fazer em tese aqui toda a mágica, citando as dependências e organizando tudo aqui da forma como eu estava querendo.

**[03:20]** Então, isso aqui acaba me ajudando para eu não partir do zero na hora que eu vou criar um projeto em branco. Então, a sua skill pode estar autocontida tendo scripts que vão te ajudar a fazer isso. Wesley, mas você teve que ir digitar o .sh direto. Sim. Eu podia ter aberto o Cloud Code, o Codex e pedido para ele executar, né? Falar, olha, cria um scaffold para mim, ele ia executar esse script aí para mim no final das contas, tá? É basicamente isso que ia acontecer. Agora, o ponto principal que eu acho aqui, pessoal, é que vocês consigam entender que, de forma geral, a nossa ideia aqui não é só automação. A nossa ideia é fazer com que a IA tenha condições de criar as coisas para a gente.

**[04:10]** Na skill, você tem a possibilidade de adicionar scripts que vão te ajudar. Fora isso, de forma geral, a skill vai ser um dos pontos centrais do seu harness. Ou seja, a skill é um harness também nesse nosso caso. E agora, se você perceber, ele falou, olha, seu ambiente está todo pronto. Se você quiser iniciar a execução, você dá um script barra init. E aí no próximo vídeo a gente vai falar um pouquinho mais sobre gates, sobre esses scripts, etc. Que é a partir daí que a gente começa o nosso processo de desenvolvimento. Então perceba que antes de eu criar o meu projeto, ou seja, começar a desenvolver o código, as regras de negócio, entrar com toda a parte de...

**[04:57]** SDD e tudo mais, eu preciso ter a base do meu projeto. Então, nesse caso aqui, eu tenho uma skill que fez isso. No seu caso, você não precisa ter uma skill que fez isso, mas você precisa, de forma geral, ter uma skill para ajudar essas diretrizes aí. Essa é uma das formas que eu trabalho para fazer isso. Fechou?

---

← [SKILL.md e Referencias](../m07-projeto-pratico/fc09-m07-a02-skill-md-e-referencias.md) · [AGENTS.md](../m07-projeto-pratico/fc09-m07-a04-agents-md.md) →
