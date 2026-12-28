---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Logs"
aula: 11
titulo: "Criar dashboard no kibana para exibir total de logs"
duracao: "04:47"
status: transcrita
conteudo_id: 10373
video_id: "97267f95-217d-4e18-88ac-2dedb9045d28"
temas: []
---

# Criar dashboard no kibana para exibir total de logs

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Logs](f338-m40-logs.md)

← [Enviar logs do logstash para o elasticsearch](../m40-logs/f338-m40-a10-enviar-logs-do-logstash-para-o-elasticsearch.md) · [Enviar logs do laravel para o logstash com udp](../m40-logs/f338-m40-a12-enviar-logs-do-laravel-para-o-logstash-com-udp.md) →

## Transcrição

**[00:00]** Embora o nosso foco aqui não é de forma alguma a gente sair daqui desse curso, pelo menos o foco dele é mais um microserviço de catálogo de vídeo, eu vou montar aqui no Kibana um gráfico simples só pra gente ver o total de logs que eu tenho. Obviamente aqui no Kibana as possibilidades pra você é infinita, você pode montar logs pra ver várias coisas como forma você quiser. Nesse caso aqui eu vou simplesmente pra gente ver o total de logs, mas obviamente vai dar a tua criatividade isso. Então eu vou vir aqui nesse menuzinho, vou vir aqui em dashboards, vamos criar um novo dashboard, vamos criar aqui um partner, aqui eu vou pegar algo que tenha logstash, que é o que a gente colocou lá, qualquer coisa que tenha logstash, veja que a gente tem algo aqui que bate com isso, vou colocar logstash, asterisco, tração asterisco, ou seja, pra pegar logs de todos os dias, podia pegar de dias específicos, coisa do tipo, timestamps eu vou colocar não, não incluir, e vamos criar esse partner, vamos ver se vai dar certo, beleza, aqui pergunta quais coisas eu quero mostrar, ou seja, quais informações de logs eu quero propor, poderia filtrar aqui, resumir, ou seja, colocar as ações de IP, onde gerou esses dados, tem aqui o nosso data to, que são os dados que veio, data to keyword, enfim, eu posso pegar dados específicos, por exemplo, eu quero mandar mais uma informação específica, mais uma key específica, e agora que a gente montou esse padrãozinho aqui, pra conseguir concentrar os logs, o que eu posso fazer, eu vou voltar aqui em dashboard, vamos criar

**[01:42]** uma nova visualização, aqui eu escolho o tipo de gráfico que eu vou trabalhar, tem várias opções aqui, ou seja, quais dados eu quero mostrar, vou pegar apenas o padrão logstash, que é o que a gente acabou de criar, posso escolher o tipo, métricas, enfim, existem uma infinidade de opções, aí vai dar a tua criatividade, vou pegar aqui um de círculo, vamos ver aqui um que vai ficar legal, vou pegar os fieldes disponíveis, arrastando aqui, a coisa que eu quero mostrar, sempre, sem fim, veja que eu já tenho aqui um que mostra o total, vamos salvar isso pra onde a gente vê, lembrando que aqui vai da tua criatividade, então veja, o meu gráfico é bem simples, eu podia até melhorar esse gráfico aqui, colocar algum tipo de métrica diferente, por exemplo, dar uma visualização, vamos ver essa área que vai ficar melhor, eu conseguiria também segmentar por data, e SP, que vai ficar legal, SP não dá certo, e Donald, legal, só ver o timestamp só, eu preciso, escolher qual o dado que eu quero colocar, apenas o ID mesmo, aí legal,

**[03:28]** vou salvar, agora que eu tenho um gráfico mais, mostrando mais ou menos o que a gente tem de log, no caso tem 3, então mando novos logs, aqui, mandar mais, aqui a gente vai ver já em tempo real, esses logs chegando, conforme vai chegando a gente vai ver aqui, lembrando que aqui está atualizado a cada 15 minutos, eu poderia diminuir esse tempo, já está aqui 4 logs, enfim, o que bana aqui é da tua criatividade, você pode mostrar os logs como eu estou mostrando aqui, que talvez faça sentido, talvez não faça, mostrar apenas o número de logs, mostrar outras informações de logs, aqui é uma ferramenta que se você ainda não domina, eu sugiro que você brinque com ela para entender, porque ela é uma ferramenta relativamente complexa, porque as possibilidades são ilimitadas, você pode montar gráficos conforme você quiser, eu montei esse aqui que é um gráfico simples, às vezes você tem a criatividade maior, consegue montar um gráfico com mais detalhes, com outros tipos, você pode montar dois gráficos, um para mostrar o total, conforme a gente fez, e outro simplesmente para ter esse dashboard, essa visualização dos logs chegando e tudo mais, enfim, aí fica aí o teu critério, vou salvar aqui para não esquecer de salvar, para ficar bonitinho, click first, batch, perfeito.

---

← [Enviar logs do logstash para o elasticsearch](../m40-logs/f338-m40-a10-enviar-logs-do-logstash-para-o-elasticsearch.md) · [Enviar logs do laravel para o logstash com udp](../m40-logs/f338-m40-a12-enviar-logs-do-laravel-para-o-logstash-com-udp.md) →
