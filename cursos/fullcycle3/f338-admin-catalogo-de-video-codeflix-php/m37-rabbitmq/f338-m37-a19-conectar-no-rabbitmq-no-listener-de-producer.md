---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "RabbitMQ"
aula: 19
titulo: "Conectar no rabbitmq no listener de producer"
duracao: "01:38"
status: transcrita
conteudo_id: 10007
video_id: "42239737-95c1-49d5-a053-d3e32fd5be09"
temas: []
---

# Conectar no rabbitmq no listener de producer

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [RabbitMQ](f338-m37-rabbitmq.md)

← [Corrigir a conexão com o rabbitmq em cli](../m37-rabbitmq/f338-m37-a18-corrigir-a-conexao-com-o-rabbitmq-em-cli.md) · [Conectar diretamente no service do rabbitmq](../m37-rabbitmq/f338-m37-a20-conectar-diretamente-no-service-do-rabbitmq.md) →

## Transcrição

**[00:00]** Então agora que a gente mudou a estratégia do nosso serviço MQP, o que eu preciso fazer? Eu preciso, em todos os lugares que eu vou utilizar ele, chamar antes o método connect. Lembrando que essa aqui foi a estratégia que a gente preferiu adotar aqui, no caso eu preferi adotar. O que eu poderia fazer? Se eu não quisesse ter que refatorar os lugares que estão utilizando esse nosso serviço, no caso essa interface, eu poderia simplesmente vir aqui em cada método e mandar conectar. Então antes de fazer qualquer coisa, eu mandaria conectar. Seria uma estratégia super válida, talvez até mais fácil se eu precisasse refatorar no código. Então só perceba aqui, são opções. Então como eu fiz isso, o que a gente vai fazer também? Aqui no nosso listener, esse cara aqui, esse 100 de vídeo de um microencoder, eu preciso conectar também.

**[00:48]** Então antes de qualquer coisa, tem que conectar. Lembrando, novamente reforço. No caso, eu optei por fazer aqui, vou utilizar, conectar antes. Então eu primeiramente mando conectar, depois faço a produção, ou seja, mando isso para o nosso producer que manda para o nosso microencoder. E o mesmo é no contrário, aqui onde eu escuto. Mandei conectar antes de escutar, então conecto. São estratégias. Então eu optei por fazer dessa forma. Se você quiser simplesmente vir no próprio, nesse cara aqui, nosso PHP MQP Service, que é quem implementa a interface, e simplesmente fizer um disconnect antes de cada método, é super válido também. A vantagem, nesse caso eu não precisaria refatorar todos os lugares que eu utilizei. Eu simplesmente refatoraria aqui.

**[01:35]** Só isso e nada mais. Então são estratégias.

---

← [Corrigir a conexão com o rabbitmq em cli](../m37-rabbitmq/f338-m37-a18-corrigir-a-conexao-com-o-rabbitmq-em-cli.md) · [Conectar diretamente no service do rabbitmq](../m37-rabbitmq/f338-m37-a20-conectar-diretamente-no-service-do-rabbitmq.md) →
