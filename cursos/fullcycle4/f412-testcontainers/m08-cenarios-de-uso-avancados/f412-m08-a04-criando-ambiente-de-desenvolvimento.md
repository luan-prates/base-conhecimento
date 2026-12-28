---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testcontainers"
modulo: "Cenários de uso avançados"
aula: 4
titulo: "Criando ambiente de desenvolvimento"
duracao: "05:52"
status: transcrita
conteudo_id: 17141
video_id: "be2991d4-35c3-45ae-9688-606a3e8a082a"
temas: []
---

# Criando ambiente de desenvolvimento

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testcontainers](../f412-testcontainers.md) › [Cenários de uso avançados](f412-m08-cenarios-de-uso-avancados.md)

← [Dev container](../m08-cenarios-de-uso-avancados/f412-m08-a03-dev-container.md) · [Boas práticas e integração contínua](../m09-boas-praticas-e-integracao-continua/f412-m09-a01-boas-praticas-e-integracao-continua.md) →

## Transcrição

**[00:01]** Nesta aula, nós vamos ver um cenário de uso atípico do teste containers, que é criar um ambiente de desenvolvimento com ele. Vai num outro caminho com o propósito inicial com que ele foi criado, que é prover esse controle dos containers através dos testes. Mas quem diz que nós não podemos usar para outra coisa? Então, também nós podemos criar um script inicial como esse que está aqui, que permite levantar todo o projeto. Muitas vezes os nossos projetos tem uma série de arquivos na raiz como makefiles, as vezes nDocker Composes, tem shell script, enfim. Para rodar o projeto precisa ficar fazendo um monte de execuções.

**[00:54]** nós podemos, isso aqui claro é uma sugestão, vai ter que ver se cabe para o seu contexto, mas nós podemos criar esse script que sobe os containers que a aplicação depende e o próprio projeto, poderíamos até ter o modo watch que vai apenas relevantar o projeto dos containers? Não, nós já vimos como reusar os containers através do reuso aqui nos exemplos 14 e 15 de forma avançada e de forma básica. Então eu criei esse arquivo que mostra como seria este exemplo. Claro, com JavaScript, mas isso poderia ser feito com qualquer stack. Então temos um arquivo de variável de ambiente E definimos ali as imagens, porque poderia ser trocado as imagens sem mexer no próprio arquivo, que obviamente ele vai ficar no controle de versão. Então, do Postgres tem a versão da imagem, banco de dados, usuário e senha, IT Redis, versão da imagem a porta, mailrog que é um outro serviço de envio de e-mails, aí porta de smtp, a uiPort, enfim, outras variáveis quaisquer. Então aqui nessa função de startDevelopment carregamos as variáveis de ambiente pertinentes e fazemos o start do container com esse port que está descrito aqui. Veja que a a porta que está sendo capturada do env e definida como padrão ali na 5 4 3 2 então aqui nós estamos fazendo um bind fixo seria muito ruim trabalhar com algo dinâmico porque você teria que sempre ficar olhando qualquer porta que você tem que fazer alguma conexão apesar que tudo aqui ficaria dinâmico e a aplicação já reconheceria tudo mas quando você precisasse fazer alguma coisa

**[02:50]** Aí teria que sempre verificar as portas. Poderia ser também, mas fixo iria ajudar bastante. Todos os containers vão ter reuso. Então, iniciamos o portugues, depois o redis, pegamos as variáveis de ambiente pertinentes e o mailhog também, no caso, utilizando um generic container, não temos um testmodules para ele. Aí tem aqui a exposição das portas, sempre com reuso, porque aí nós já reaproveitamos Aqui ele contém energia existente, aí depois vem configurações necessárias do projeto, rodar migrações, preparar todo o ambiente, criar tabelas, qualquer coisa que seja necessária. Aqui eu não coloquei a criação do projeto Nós poderíamos ter ele dentro dessa função ou fazer uma separação de acordo com as necessidades. E uma função de stop para quando nós pararmos esse script, que ele pare os containers, pare o projeto. Então, temos o stop do Postgres, do Redis, do Mailhog. E vários console.logs que eu coloquei aqui para poder simbolizar isso. Então, aqui embaixo é o que vai ser executado. Primeiro, tem esse environment que vai iniciar os containers.

**[04:08]** E depois com esse process on do node, nós nos inscrevemos no SIGINT e no SIGTERM que são sinais que vão ser enviados de fim para o processo. para que nós possamos fazer o stop. Então, passamos o environment para conseguir ter acesso a essas informações. Precisamos fazer o stop e aqui é o graceful shutdown. Nós vamos fazer aquele stop controlado, limpando tudo que é necessário, melhorando a nossa experiência com o projeto. Se caso também tudo isso aqui der erro, vai acabar Destruindo tudo. Então, nós podemos simplesmente fazer um node no arquivo. Então, olha só que legal. Vai iniciar o Postgres, o Postgres rodando, aqui nós temos tudo controlado do próprio código. E os containers que subiram. Também, até poderíamos ter um Docker Compose se os seus containers forem complexos, tem muita integração entre eles, tem dependências.

**[05:19]** poderíamos ter o docker compose aqui e declarar aquele docker compose environment e subir o docker compose daqui do próprio código aí você vai fazendo configurações iniciais e etc né isso aqui é uma sugestão que você pode considerar para o seu projeto mas é muito eficiente e abre a cabeça para que nós possamos expandir o que o teste contêineres pode fazer.

---

← [Dev container](../m08-cenarios-de-uso-avancados/f412-m08-a03-dev-container.md) · [Boas práticas e integração contínua](../m09-boas-praticas-e-integracao-continua/f412-m09-a01-boas-praticas-e-integracao-continua.md) →
