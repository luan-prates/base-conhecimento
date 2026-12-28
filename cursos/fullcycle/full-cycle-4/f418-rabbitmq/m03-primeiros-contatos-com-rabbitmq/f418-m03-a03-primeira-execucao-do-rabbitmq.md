---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Primeiros contatos com RabbitMQ"
aula: 3
titulo: "Primeira execução do RabbitMQ"
duracao: "02:49"
status: transcrita
conteudo_id: 15879
video_id: "2168e2ef-7910-478a-b19a-72b87b0314b1"
temas: []
---

# Primeira execução do RabbitMQ

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Primeiros contatos com RabbitMQ](f418-m03-primeiros-contatos-com-rabbitmq.md)

← [Opções de instalação do RabbitMQ](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a02-opcoes-de-instalacao-do-rabbitmq.md) · [Formas de gerenciar o RabbitMQ](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a04-formas-de-gerenciar-o-rabbitmq.md) →

## Transcrição

**[00:00]** Vamos rodar pela primeira vez o ReptMQ na nossa máquina. Eu criei o arquivo docker-compose.yaml que especifica os containers desejados para a criação do nosso ambiente. Então aqui está o ReptMQ especificado com a imagem, como eu falei na última aula, nós vamos usar a imagem 4.1.0 Management, que vem com o ReptMQ mais a interface web também. Abaixo estão as duas portas que são habilitadas na nossa máquina para que nós possamos acessar as portas do container. A 5672 é a porta do ReptMQ se a gente quiser se conectar com as nossas aplicações.

**[00:48]** A porta 15672, que só está acrescentando um na frente, é a porta da interface web que nós vamos acessar no browser. Em variáveis de ambiente, está sendo especificado usuário e senha para essa interface web, que é necessário acessar com login. Então, usuário admin, password admin. Vou abrir o meu terminal e rodar o docker-compose-up. Ele vai levantar os containers. Eu acredito que o meu docker esteja em modo standby aqui, em resource saver mode. esteja em modo Standby aqui, em Resource Saver Mode. Agora, ele vai puxar essa nova imagem para a minha máquina, e daqui a pouco irá levantar o container.

**[01:43]** Pronto, agora ele já vai mostrar alguns logs da execução da ferramenta e também do management. Eu acredito que já podemos acessar o localhost na porta 15672. E aqui está a tela de login da interface web. Vou editar admin, admin. E aqui está a nossa interface. Temos o virtual host padrão, que é aquilo que nós falamos em algumas aulas anteriores, que foi criado. Aqui o nó do ReptMQ, que ele pode rodar com múltiplos nós, as conexões disponíveis que não há conexão, os canais, exchanges, que já vem algumas exchanges padrões baseado no que já foi falado aqui no curso, e filas, que não há nenhuma fila.

**[02:34]** Tudo isso aqui nós já conversamos um pouco durante as aulas, então nós já temos o WrappedMQ rodando perfeitamente na máquina. Agora vamos mandar ver e emergir nessa ferramenta.

---

← [Opções de instalação do RabbitMQ](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a02-opcoes-de-instalacao-do-rabbitmq.md) · [Formas de gerenciar o RabbitMQ](../m03-primeiros-contatos-com-rabbitmq/f418-m03-a04-formas-de-gerenciar-o-rabbitmq.md) →
