---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Video domain events"
aula: 4
titulo: "Incluindo a biblioteca do rabbitmq ao projeto"
duracao: "02:31"
status: transcrita
conteudo_id: 10072
video_id: "918a1b73-f956-4ccb-a5f9-6d8cd42f2245"
temas: []
---

# Incluindo a biblioteca do rabbitmq ao projeto

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Video domain events](f330-m27-video-domain-events.md)

← [Configuracao manunal dos recursos do rabbitmq](../m27-video-domain-events/f330-m27-a03-configuracao-manunal-dos-recursos-do-rabbitmq.md) · [Adicionando a configuração de beans](../m27-video-domain-events/f330-m27-a05-adicionando-a-configuracao-de-beans.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula, e na aula de hoje a gente vai importar as bibliotecas que a gente vai usar para se conectar ao RabbitMQ e testar essa integração aqui no nosso projeto. Então bora lá, a gente vai abrir aqui a aba de project, a gente vai dentro de infrastructure, build.gradle, e aqui nesse cara a gente vai adicionar duas novas dependências. A primeira delas é o seguinte, eu vou deixar o mouse aqui dentro do data.jpa e vou apertar ctrl-d para duplicar essa linha. A primeira delas é a starter amqp, esse starterzinho aqui. A segunda delas é uma de teste, que vai nos ajudar a testar o RabbitMQ de uma maneira bem mais simples. Então eu vou dar um ctrl-d aqui também para duplicar essa linha e a gente vai modificar esse cara aqui. A biblioteca que a gente precisa é org.framework.amqp. Dois pontos, então esse aqui é o package, o nome do package do módulo. O nome do módulo é string-rabbit-test. E aí dois pontos, a versão, que é a versão 2.4.4 que a gente vai usar aqui e depois a gente também vem atualizando todas as bibliotecas.

**[01:40]** Vamos dar um refresh aqui no Gradle. Está buildando. Vamos garantir que a gente importou corretamente as bibliotecas. A gente também pode abrir aqui e ver external libraries, se a gente consegue encontrar elas aqui. Está buildando, bom, terminou de buildar. Se a gente abrir aqui então com, não, é org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.org.

---

← [Configuracao manunal dos recursos do rabbitmq](../m27-video-domain-events/f330-m27-a03-configuracao-manunal-dos-recursos-do-rabbitmq.md) · [Adicionando a configuração de beans](../m27-video-domain-events/f330-m27-a05-adicionando-a-configuracao-de-beans.md) →
