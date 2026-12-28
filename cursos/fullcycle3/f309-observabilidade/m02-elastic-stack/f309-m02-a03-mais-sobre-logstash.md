---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Elastic Stack"
aula: 3
titulo: "Mais sobre Logstash"
duracao: "04:30"
status: transcrita
conteudo_id: 7125
video_id: "b6203ea2-e3a4-4cc2-84b2-8adf0062493a"
temas: []
---

# Mais sobre Logstash

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Elastic Stack](f309-m02-elastic-stack.md)

← [Introdução ao Elastic Stack](../m02-elastic-stack/f309-m02-a02-introducao-ao-elastic-stack.md) · [Sobre o Kibana](../m02-elastic-stack/f309-m02-a04-sobre-o-kibana.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente iniciou um pouco com a história e para a gente entender o que é ELK Stack, falamos também um pouco do Elasticsearch e agora a gente vai falar sobre Logstash. Vamos entender um pouquinho melhor o item L que compõe a ELK Stack, com um pouquinho mais de detalhes. Então vamos lá, qual que é a grande pegada do Logstash? O grande ponto é que a Logstash é uma engenhe coletora de dados em tempo real. É assim que você poderia resumir o que é Logstash. Se alguém perguntar na rua e falar o que é Logstash, você fala é uma engenhe coletora de dados em tempo real. Então o que ela consegue fazer no final das contas? Pegar dados de múltiplos lugares. Como que começou essa história da Logstash? Os caras começaram a perceber que eles conseguiam colocar tudo quanto é tipo de log no Elasticsearch, porém colocar o log com texto puro ia ser muito ruim. Por quê? Porque esses itens, cada item do log não iria ficar tão simples de a gente conseguir fazer a busca.

**[01:12]** Como assim, Wagner? O que você está querendo dizer? Estou querendo dizer o seguinte, vamos imaginar que eu tenho ali no meu log do Indinex IP, URL de acesso, a data e hora e tudo mais. Tudo isso vem num texto só, ok? Porém, para que eu consiga fazer buscas mais assertivas, eu tenho que transformar esse documento, esse texto num documento, onde eu tenha ali IP, onde eu tenha ali data e hora, onde eu tenha o URL que o cara acessou e tudo mais, legal? Então, o que acontece? Como que eu conseguiria pegar esses dados que estou jogando no Elasticsearch, mas manipular um pouco esses dados antes de eu jogar no Elasticsearch e transformar ele no formato que eu preciso para que o Elasticsearch consiga identificar cada um desses campos, legal?

**[02:06]** Então, o LogFetch começou com essa história de ser um manipulador de logs e logo em seguida a gente começou a perceber que se eu consigo manipular esses logs, eu vou jogar esse processo dentro de uma pipeline, como assim? É como se fosse uma esteira, né? Então, o log chegou, agora chegou desse lugar que eu estou pegando, agora eu vou mudar as informações e agora eu vou jogar, sei lá, no Elasticsearch, legal? Então, ele tem um caminho a ser seguido. Então, o que acontece? Quando eu estou falando ali com o LogFetch, eu consigo pegar esses dados de um arquivo TXT, eu consigo pegar esses dados do RabbitMQ, eu consigo pegar esses dados de diversas fontes, legal? Isso que é o mais legal, porque eu consigo pegar esses dados e na hora que eu pego, eu consigo normalizar e se transformar esses dados em tempo real. Então, por exemplo, se eu estou pegando um log do Nginx e eu preciso pegar aqueles dados e conseguir fazer a manipulação dele para que ele fique no formato certinho para jogar para o Elasticsearch, eu consigo fazer essa transformação, onde? No próprio LogFetch, legal?

**[03:18]** E o mais bacana de tudo isso é que eu consigo mandar esses dados para múltiplas fontes e normalmente, obviamente, ele manda essas informações para o Elasticsearch, legal? Então, ele já manda no formato que você conseguiu organizar para ele trabalhar. E aí que a gente entra a graça do LogFetch, porque você tem uma série de plugins e aí você consegue fazer a miséria ali com fontes de dados, plugins para você conseguir manipular as informações. Tem o famoso Grok para que a gente consiga trabalhar. Então, é muito bacana, é muito divertido você conseguir trabalhar com o LogFetch, apesar de que, ultimamente, essa ferramenta vem sendo utilizada cada vez menos comparado ao que era antigamente. E você vai entender o motivo pelo qual isso está acontecendo mais aí para frente. Maravilha? Então, era isso que eu queria falar aqui pra vocês sobre o LogFetch. Maravilha? E mais pra frente, agora em seguida, a gente vai falar sobre o K do LKStack, que é o nosso querido Kibana. Então, vamos nessa!

---

← [Introdução ao Elastic Stack](../m02-elastic-stack/f309-m02-a02-introducao-ao-elastic-stack.md) · [Sobre o Kibana](../m02-elastic-stack/f309-m02-a04-sobre-o-kibana.md) →
