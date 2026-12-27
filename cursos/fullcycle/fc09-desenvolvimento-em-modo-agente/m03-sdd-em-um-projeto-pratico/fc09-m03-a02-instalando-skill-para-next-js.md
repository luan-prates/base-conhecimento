---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "Desenvolvimento em modo agente"
modulo: "SDD em um projeto prático"
aula: 2
titulo: "Instalando Skill para Next.js"
duracao: "04:28"
status: transcrita
conteudo_id: 17780
video_id: "3b12a342-e070-4315-8093-87b69050d036"
temas: []
---

# Instalando Skill para Next.js

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [Desenvolvimento em modo agente](../fc09-desenvolvimento-em-modo-agente.md) › [SDD em um projeto prático](fc09-m03-sdd-em-um-projeto-pratico.md)

← [Iniciando desenvolvimento](../m03-sdd-em-um-projeto-pratico/fc09-m03-a01-iniciando-desenvolvimento.md) · [Desenvolvendo primeira feature e PR](../m03-sdd-em-um-projeto-pratico/fc09-m03-a03-desenvolvendo-primeira-feature-e-pr.md) →

## Resumo da plataforma

### Implementação por linguagem natural com referência ao PRD
Um agente pode receber uma solicitação de implementação apenas com uma instrução em linguagem natural, como usar `@PRD` e a identificação de uma feature específica, por exemplo `EN01`, para executar o trabalho. Nesse formato, o agente infere sozinho como organizar a implementação, quais arquivos alterar e quais decisões técnicas tomar. Isso reduz atrito na hora de começar, mas transfere quase toda a responsabilidade de interpretação para o agente. Quando o objetivo é obter mais consistência técnica, vale complementar o pedido com guidance explícito.

### Skill de boas práticas para Next.js
A skill `Next Best Practice` funciona como uma fonte adicional de orientação para o agente durante a implementação. Em vez de deixar que ele decida tudo apenas com base no PRD, você informa que a execução deve seguir boas práticas específicas de desenvolvimento com Next.js. Esse tipo de skill é útil porque restringe o espaço de decisão do agente e aumenta a chance de o resultado seguir convenções adequadas do ecossistema. Retomando o pedido de implementação da landing page, a skill adiciona critérios técnicos sem mudar o objetivo funcional da tarefa.

### Localização e identificação da skill
A referência usada pelo agente é o nome exato da skill registrada no catálogo, neste caso `Next Best Practice`. Ela aparece no `skills.sh` como uma skill criada pela Vercel e associada a boas práticas de Next.js. O ponto importante não é apenas saber que a skill existe, mas identificar corretamente o nome que será usado para instruir o agente. Sem essa referência precisa, o guidance não consegue ser aplicado de forma confiável.

### Instalação via NPX
A instalação pode ser feita com `npx`, executando no terminal o comando fornecido pela página da skill. Esse fluxo baixa o pacote e inicia um processo interativo que confirma a instalação e pergunta onde a skill deve ser registrada. O uso de `npx` evita configuração manual de arquivos e padroniza a instalação da skill no ambiente local. Para quem trabalha com ferramentas orientadas por agente, isso acelera a preparação do projeto sem exigir integração artesanal.

### Escopo da instalação: projeto ou global
A skill pode ser instalada no escopo do projeto ou no escopo global do usuário. No escopo do projeto, ela fica disponível apenas naquele repositório; no escopo global, passa a ser reutilizável em todos os projetos da máquina. Essa escolha afeta a portabilidade e o reaproveitamento da configuração. Quando a mesma orientação de Next.js será usada repetidamente, a instalação global reduz trabalho operacional.

### Link simbólico e organização dos arquivos
Ao instalar com link simbólico, a ferramenta evita duplicar os arquivos da skill em múltiplos locais. Em vez de copiar o conteúdo, ela cria uma referência para a origem instalada, o que simplifica manutenção e economiza espaço. Esse detalhe é relevante quando a mesma skill será compartilhada entre vários projetos no mesmo ambiente. A consequência prática é uma estrutura mais limpa e menos sujeita a divergências entre cópias.

### Convenções de diretório para agentes
Parte do atrito entre ferramentas vem das convenções de diretório adotadas por cada ecossistema. O uso de caminhos como `.agents/skills` sugere uma convenção mais universal, enquanto o Claude adota estruturas próprias como `.claude`. Essa diferença não impede o uso, mas afeta interoperabilidade e previsibilidade para quem trabalha com múltiplas ferramentas de agente. Em ambientes padronizados, convenções comuns reduzem fricção de configuração.

### Guidance mínimo antes de usar skills mais prescritivas
Instalar `Next Best Practice` representa um guidance mínimo: o agente continua recebendo a tarefa em linguagem natural, mas passa a operar com um conjunto explícito de boas práticas. Isso cria um meio-termo entre liberdade total e execução rigidamente roteirizada. A evolução natural desse fluxo é usar uma skill de implementação mais prescritiva, com passos mais claros e maior controle sobre como o agente executa a tarefa. Esse avanço aumenta previsibilidade quando a complexidade da implementação cresce.

## Transcrição

**[00:01]** Bom, pessoal, então vamos nessa. A gente parou onde nós estávamos mudando aqui o branch e a nossa ideia agora aqui é fazer o que no final das contas? Pedir para ele fazer essa implementação. Eu posso pedir de diversas formas, tá? Uma das formas que eu posso simplesmente pedir é escrever dessa forma, olha só. Baseado no arroba PRD e nas... vou colocar en01 aqui, que é na feature 01 de landing page, faça a implementação. Beleza? Ou seja, essa é a forma mais simples de fazer com que o meu agente enfira basicamente tudo de como ele vai trabalhar.

**[00:52]** Por outro lado, para não dizer que eu não estou dando guidance nenhum para o meu agente, de forma geral, Eu vou fazer uma coisa aqui nesse momento, tá? Eu vou fazer uma coisa bem simples aqui, que é o seguinte. Eu vou, no meu, aqui dentro, eu vou falar o seguinte. Eu quero que ele utilize uma skill especificamente de Next Best Practice ali pra gente, tá? Eu tenho essa skill instalada no meu computador. Mas eu vou mostrar aqui para vocês aonde esse cara está. Então, se você for aqui no skills .sh, e nesse skills .sh existe uma skill criada ali pela Verso, que é o nosso Next Best Practice.

**[01:52]** Então, é basicamente o nome dessa skill que a gente vai colocar. Somente para que você consiga ter uma ideia ali para a gente, tá? Então, vai ser o nome dessa skill. Então, chama Next. Deixa eu colocar aqui na busca. Next Best Practice. Se você ver, é uma skill que já teve nessa semana, pelo menos nesse momento, 66 mil instalações. E ela traz as boas práticas de desenvolvimento com Next.js. Para não dizer que eu não estou dando guidance. nenhuma aqui pro meu agente. Como que eu instalo essa skill, tá? Você pode instalar via NPX, você pode dar um copy aqui, tá? Rode no seu terminal.

**[02:39]** Então, deixa eu subir aqui meu terminal. Ela já tá instalada, mas eu vou rodar. Daí ela fala, você deseja instalar esse pacote? Eu vou falar que sim. Ele vai baixar e ele fala, você quer instalar na onde tanto? Então, primeiro ele vai pegar todos os caras que normalmente são universais, porque tem... .agents barra skills, ou seja, o Cloud é o único que usa .cloud, se o Cloud usasse .agents, a gente não teria nenhum desses problemas, mas tudo bem, a galera da Anthropic valeria a pena usar o .agents, o .agents e em vez de cloud .md, agents .md, mas eu quero usar o Cloud Code, e aqui ele fala, se eu quero instalar essa skill no meu projeto, ou que essa skill fique instalada de forma global para todos os projetos que eu tenho no meu computador.

**[03:34]** Então, basicamente, Ele vai falar se eu quero instalar no escopo do usuário ou ali para mim também no meu escopo global. Nesse momento, eu vou colocar aqui que é no meu escopo global. Vou pedir para ele fazer como link simbólico, para ele não ficar duplicando os arquivos. Quer prosseguir? Quero. E prontinho, ele instalou aqui a minha skill. Então, esse aí é um ponto importante, então instalar essa skill vai ser pelo menos o mínimo de guidance que eu vou dar aqui para o meu agente, inicialmente escrevendo de forma em linguagem natural, sem nenhuma skill ou comando pedindo para ele fazer a implementação. Depois eu vou mostrar para vocês uma skill de implementação que tem alguns passos um pouco mais claros, dando mais guidance ali inclusive para o agente, beleza?

**[04:25]** Vamos botar esse negócio para rodar aí no próximo vídeo.

---

← [Iniciando desenvolvimento](../m03-sdd-em-um-projeto-pratico/fc09-m03-a01-iniciando-desenvolvimento.md) · [Desenvolvendo primeira feature e PR](../m03-sdd-em-um-projeto-pratico/fc09-m03-a03-desenvolvendo-primeira-feature-e-pr.md) →
