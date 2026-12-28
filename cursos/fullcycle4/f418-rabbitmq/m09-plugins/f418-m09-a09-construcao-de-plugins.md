---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Plugins"
aula: 9
titulo: "Construção de plugins"
duracao: "02:17"
status: transcrita
conteudo_id: 16345
video_id: "b469eb1b-e178-4141-a14c-f48444933a38"
temas: []
---

# Construção de plugins

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Plugins](f418-m09-plugins.md)

← [Plugin Delayed Exchange](../m09-plugins/f418-m09-a08-plugin-delayed-exchange.md) · [Ideia deste capítulo](../m10-boas-praticas-e-dicas/f418-m10-a01-ideia-deste-capitulo.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre a construção de plugins, o desenvolvimento de plugins personalizados. Nós já vimos que isso é possível e também incentivado pela equipe do ReptimeQ e também feito por muitas empresas. Mas aqui eu deixo o alerta porque nós devemos tomar muito cuidado ao tomar a decisão de desenvolver um plugin. a decisão de desenvolver um plugin. Porque às vezes nós achamos que isso vai ser uma solução inovadora que vai resolver o nosso problema e talvez já existe um plugin para isso. Mas o plugin que é desenvolvido sem o devido preparo, ele pode afetar a performance do Reptime Q e expor a segurança dele. Vocês têm que pensar nisso também. Pode ser que o seu desenvolvimento não seja contínuo, aí o ReptMQ tem que ser atualizado, o seu plugin está atrelado a uma versão do ReptMQ.

**[00:57]** Então, existem várias questões. Pense tudo em conjunto para ver de fato se é a melhor decisão desenvolver um plugin. Mas para que você desenvolva um plugin não tem para onde correr, você precisa entender bem da linguagem Erlang e utilizar a plataforma do OTP que nós já falamos aqui durante o curso. OTP, que nós já falamos aqui durante o curso. Essa página que eu estou aqui é a página do RabbitMQ com todas as recomendações para que você desenvolva o seu plugin. Então, tem aqui como é criado os arquivos, a estrutura de um plugin e tudo mais. Tem exemplos também de como você vai fazer isso e você pode achar muito material pela internet.

**[01:43]** isso e você pode achar muito material pela internet. Muitas vezes pode ser interessante fazer plugins mais simples, às vezes para você poder fazer logs ou capturar informações métricas, fazer monitoramento, mas é a questão, nós já temos plugin para isso. Nós já temos integração com o Prometheus, conseguimos colher essas métricas, fazer depois gráficos no Grafana, mas de qualquer maneira nós temos que entender que isso aqui é possível e que às vezes pode ser viável.

---

← [Plugin Delayed Exchange](../m09-plugins/f418-m09-a08-plugin-delayed-exchange.md) · [Ideia deste capítulo](../m10-boas-praticas-e-dicas/f418-m10-a01-ideia-deste-capitulo.md) →
