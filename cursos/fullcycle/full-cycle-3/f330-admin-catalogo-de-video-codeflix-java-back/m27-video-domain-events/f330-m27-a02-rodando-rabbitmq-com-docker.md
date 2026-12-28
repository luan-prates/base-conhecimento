---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Java (Back-end)"
modulo: "Video domain events"
aula: 2
titulo: "Rodando rabbitmq com docker"
duracao: "06:44"
status: transcrita
conteudo_id: 10070
video_id: "43275e45-cd2c-41ac-9725-696a04719816"
temas: []
---

# Rodando rabbitmq com docker

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Java (Back-end)](../f330-admin-catalogo-de-video-codeflix-java-back.md) › [Video domain events](f330-m27-video-domain-events.md)

← [Introdução ao módulo](../m27-video-domain-events/f330-m27-a01-introducao-ao-modulo.md) · [Configuracao manunal dos recursos do rabbitmq](../m27-video-domain-events/f330-m27-a03-configuracao-manunal-dos-recursos-do-rabbitmq.md) →

## Transcrição

**[00:00]** Olá, sejam todos muito bem-vindos a mais uma aula. E na aula de hoje a gente vai preparar o nosso ambiente para rodar um RabbitMQ. Então a gente vai incluir as informações da execução do container do RabbitMQ lá no nosso Docker Compose. Depois a gente vai startar esse container e aí a gente vai ver se está tudo funcionando mesmo ou não. Pode ser que não funcione. Brincadeira, vai funcionar, tem que funcionar. Então bora lá, vamos abrir aqui o nosso Docker Compose e aqui a gente tem a declaração do container de MySQL. Agora a gente vai dar um enter aqui, eu gosto de dar bastante espaço entre as declarações e a gente vai declarar então o RabbitMQ aqui. Bom, vamos lá, container name, não é obrigatório container name, mas eu gosto de colocar para que esteja um nome mais claro, senão ele pega o nome da pasta, mais o nome aqui da declaração. Então eu prefiro já declarar então adm-videos-rabbit-mq. Beleza, imagem, qual a imagem deste container? RabbitMQ 2.3-management.

**[01:33]** Cuidado com os tipos aqui. Environment, a gente vai declarar então algumas variáveis de ambiente. RabbitMQ, tudo junto. Erlang, que é a linguagem na qual ele é executado. Cook, igual. Aí aqui, na verdade, pode ser qualquer informação, que seria uma informação genérica, random, mas eu vou copiar e colar aqui um textinho qualquer que eu já tenho aqui usando. Se não me engano, acho que na própria declaração lá do Docker Hub do Rabbit ele já coloca isso, então eu vou deixar este cara padrãozinho. Vamos para o próximo. RabbitMQ default-user igual a adm-videos. RabbitMQ default-pass igual a 1, 2, 3, 4, 5, 6. RabbitMQ default-host igual a barra. E é isso de environment. Agora vamos para o próximo, que é ports. Vamos mapear as portas, as quais a gente vai expor, tanto do admin quanto do RabbitMQ. Primeiro, do RabbitMQ, a porta 15672. 15672 vai fazer o

**[03:21]** bind para a própria 15672 de dentro do container. E depois, do admin, da tela do admin, é 5672, que faz o bind para 5672 do container também. E aí, por último, a gente vai fazer igual aqui em cima, a gente vai declarar a network, que é a network de adm-videos aqui. Bacana. Então, agora vamos subir este container. Eu abri aqui o meu terminalzinho. Eu acho que está com um pouco zoom para vocês. Deixa eu tentar ver como é que faz para dar mais zoom aqui. Bom, pera aí. Vamos primeiro entrar lá na nossa pasta. cd ls, cd workspace, ls cd github, dev, dev fullcycle, ls cd fc3. Clear. Deixa eu ver se eu consigo propriedades.

**[04:36]** Deixa eu aumentar aqui. 24, 38. Beleza, eu acho que agora está um bom tamanho para vocês aqui enxergarem. Então, o que a gente vai fazer é simples, docker compose up-d. Ok, então o container do MySQL eu acho que eu já tinha, então por isso ele não vai baixar. Ele está baixando aqui o meu container do RabbitMQ, criando a network, startando os dois containers e aparentemente startou com sucesso. Agora, o que a gente vai fazer é o seguinte, eu vou colocar aqui uma abinha nova do navegador aqui para vocês darem uma olhada. E aí a gente vai verificar que o querido está funcionando corretamente. Então vamos tentar acessar local host 2.5, era 5.6.7.2. E era 5.6.7.2, era 15.6.7.2. Beleza, é o 15.6.7.2 que é o admin do RabbitMQ, que eu tinha me esquecido. Admin, underline, videos e 123456. Perfeito, então entramos aqui no admin do RabbitMQ, que ele está se comunicando com o nosso RabbitMQ na porta 5.6.7.2

**[06:17]** E a gente tem aqui todas as configurações padrões do nosso RabbitMQ. E aí na próxima aula a gente vai configurar o RabbitMQ manualmente, a gente vai aprender a configurar manualmente a Exchange e as queues. E depois também a gente vai aprender a configurar de maneira automática através do RabbitMQ. Então é isso, espero que vocês tenham gostado, vejo vocês na próxima aula.

---

← [Introdução ao módulo](../m27-video-domain-events/f330-m27-a01-introducao-ao-modulo.md) · [Configuracao manunal dos recursos do rabbitmq](../m27-video-domain-events/f330-m27-a03-configuracao-manunal-dos-recursos-do-rabbitmq.md) →
