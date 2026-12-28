---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 9
titulo: "Declaração do Stream"
duracao: "03:29"
status: transcrita
conteudo_id: 16103
video_id: "b5e120fa-a348-4fc4-92e4-6cc893e9a07c"
temas: []
---

# Declaração do Stream

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Configuração no Gradle para facilitar a execução dos arquivos](../m08-streams/f418-m08-a08-configuracao-no-gradle-para-facilitar-a-execucao.md) · [Instalando RabbitMQ Stream Java Client](../m08-streams/f418-m08-a10-instalando-rabbitmq-stream-java-client.md) →

## Transcrição

**[00:00]** Nesta aula, eu quero falar sobre a declaração do stream, ou a acessão, como nós já aprendemos lá atrás. É necessário existir um stream para que a gente possa publicar ou consumir. Esse stream pode ser criado aqui via management, como nós vamos fazer nesta aula, ou através da API do WebChemQ, tem o API REST dele lá, ou via programação. E é o mesmo princípio das filas quórum e clássicas. da API do WebChemQ, tem o API REST dele lá, ou via programação. E é o mesmo princípio das filas quorum e clássicas. Uma vez criado o stream com as suas configurações, não é possível fazer uma modificação, porque ele é imutável. Então, para poder fazer a criação é necessário vir aqui em Queues and Streams, se delimita qual é o nome do stream, e tem que estar selecionado aqui com Streams, senão ele até quebra o formulário, porque são outras opções.

**[00:56]** O nome pode ser qualquer coisa, e o nó, aqui é o nó líder, onde ele vai ser criado. Inclusive as opções até para poder fazer balanceamento, é bem parecido com o que a gente já viu lá nas filas quorum. Aí aqui tem alguns argumentos, eu posso colocar o tempo de retenção, que a gente já falou aqui o quanto as mensagens vão durar, mas eu vou adicionar aqui. Então ele já vai criar esse stream nesse nó 1 que é o líder e tem os outros dois que são os followers, são os membros. Então é a mesma coisa. Mas diferentemente do painel das filas convencionais, nós podemos aqui até fazer bind se for necessário, fazer publicação e excluir. Não tem como limpar a fila, fazer aquele purge e nem fazer o consumo, isso no momento eu acredito que depois se tem a opção para poder fazer aqui o consumo, mas infelizmente não é possível, ao fazer isso aqui não muda nada em relação ao stream connections porque eu não tenho nenhuma conexão tá, mas aqui eu posso publicar da mesma forma e agora nós teremos ali uma mensagem pronta Mas aqui eu posso publicar da mesma forma.

**[02:14]** E agora nós teremos ali uma mensagem pronta, disponível para fazer o consumo. Mas aí nós não teremos, por exemplo, esse unnecked, que não tem confirmação da mensagem para poder fazer a exclusão dela. Então, tem as mensagens prontas. Então, nós temos que ficar atentos ao painel, porque quando você tem o ReptMQ com streams, você pode ter vários tipos de filas, as clássicas, as quórums e os streams. Então, é importante ver isso aqui para que você entenda as informações, as estatísticas que estão acontecendo aqui. Então, no momento para poder fazer o consumo mesmo, você pode usar alguma ferramenta em console ou usar alguma stack ali para você poder levantar algum consumidor. A questão aqui das conexões, como nós temos o cluster com os três nós, é a mesma coisa que nós tínhamos em nenhuma outra informação nova.

**[03:06]** Então, já temos o nosso string criado, mas depois nós vamos ver que, com ele criado ou não, vai ser feita a declaração. Se as aplicações tentarem fazer a declaração mais uma vez e as informações forem divergentes, vai acontecer aquele mesmo erro de precondition. Então, tudo isso nós já aprendemos.

---

← [Configuração no Gradle para facilitar a execução dos arquivos](../m08-streams/f418-m08-a08-configuracao-no-gradle-para-facilitar-a-execucao.md) · [Instalando RabbitMQ Stream Java Client](../m08-streams/f418-m08-a10-instalando-rabbitmq-stream-java-client.md) →
