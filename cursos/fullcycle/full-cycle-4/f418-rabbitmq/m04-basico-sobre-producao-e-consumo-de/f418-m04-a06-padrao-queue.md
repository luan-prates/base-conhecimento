---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Básico sobre produção e consumo de mensagens"
aula: 6
titulo: "Padrão Queue"
duracao: "01:53"
status: transcrita
conteudo_id: 15889
video_id: "3db9d7a0-c052-4d3e-a5f4-5e3ad8bd575c"
temas: []
---

# Padrão Queue

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Básico sobre produção e consumo de mensagens](f418-m04-basico-sobre-producao-e-consumo-de.md)

← [Comunicação assíncrona](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a05-comunicacao-assincrona.md) · [Padrão Pub Sub](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a07-padrao-pub-sub.md) →

## Transcrição

**[00:00]** Vamos falar agora sobre o padrão de filas que o RAPTMQ está implementando. E tem uma relação com a comunicação assíncrona, porque essencialmente, quando eu estou trabalhando com filas, nós estamos trabalhando com comunicação assíncrona. Nós queremos essa independência do produtor, do consumidor, tem resiliência ao processamento, porque se eu tenho uma fila de processamento e aconteceu um erro, eu posso reprocessar essa mensagem novamente. E não há necessidade de uma resposta na hora. Então, nós temos uma relação. Mas a questão é que eu posso implementar uma fila de modo síncrono. Posso implementar uma fila de modo síncrono. Imagina que eu tenha um produtor que publicou uma mensagem, inclusive nós vamos ver isso aqui no curso, eu posso publicar a mensagem aqui na fila e aguardar a resposta.

**[01:01]** Fico aguardando ali. a resposta. Fica guardando ali. Então, a gente espera que seja processado num tempo curto, mas isso tira o benefício da fila como um todo, mas é um padrão que é possível para determinadas situações. Então, o padrão de fila é justamente eu ter uma estrutura de dados que vai recebendo uma série de informações que são ordenadas e elas são processadas conforme ela chega. Então o primeiro que entra é o primeiro que sai. Então é muito importante saber isso. O Web Team Q implementa comunicação assíncrona e também usa filas como arquitetura do funcionamento da comunicação dele.

---

← [Comunicação assíncrona](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a05-comunicacao-assincrona.md) · [Padrão Pub Sub](../m04-basico-sobre-producao-e-consumo-de/f418-m04-a07-padrao-pub-sub.md) →
