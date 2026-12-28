---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "RabbitMQ"
modulo: "Streams"
aula: 4
titulo: "Fundamentos do sistema de persistência de mensagens"
duracao: "10:02"
status: transcrita
conteudo_id: 16098
video_id: "f12fb640-fe3b-44d8-bc43-89c7e9a182e1"
temas: []
---

# Fundamentos do sistema de persistência de mensagens

[Full Cycle 4.0](../../00-full-cycle-4.md) › [RabbitMQ](../f418-rabbitmq.md) › [Streams](f418-m08-streams.md)

← [Anatomia dos streams](../m08-streams/f418-m08-a03-anatomia-dos-streams.md) · [Compatibilidade com linguagens de programação](../m08-streams/f418-m08-a05-compatibilidade-com-linguagens-de-programacao.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos falar sobre o sistema de persistência das mensagens no stream. Isso vai deixar mais claro ainda do porquê que nós temos um throughput alto para lidar com as mensagens de uma forma geral, tanto para armazenamento quanto para consumo. Na verdade, esse sistema utiliza um pouco do que nós já aprendemos com as filas quorum. Então aqui nós temos os dois lados da moeda. Quando nós estamos nas filas quorum, uma vez que é publicado as mensagens, ou também o consumo tem algumas operações que acontecem, tudo fica ali no shared wall, o write ahead log. Então ele já persiste ali porque se acontecer qualquer erro depois ele pode de fato armazenar aonde é necessário, que são os arquivos de segmento.

**[00:50]** Ele faz o flush, ele pode armazenar várias mensagens de uma vez nesses arquivos de segmento que são indexados. Nós já vimos esses arquivos aqui no curso, que é onde os consumidores vão ler as mensagens. Isso aqui garante uma confiabilidade muito grande? Pois, na verdade a gente pode falar durabilidade e confiabilidade. Logo quando a mensagem, já tem que fazer alguma coisa na mensagem, vai para o ShareAlderWall. Depois, se o nó volta a funcionar, ok. Ele tem condição de fazer o flush. Esse é o ponto. Mas, aqui acontece uma operação em nível de sistema operacional, que é o Fsync direto no disco.

**[01:42]** A fila quorum faz questão disso. Então, quando ele faz aqui o Shared Wall e também quando é feito o Flush, é o quorum que está fazendo esse Fsync. E fazer esse Fsync em grande escala é caro. Então é o trade-off. É caro, mas eu tenho muita durabilidade e confiabilidade, porque se foi persistido no disco, primeiramente pelo writeout headlog, então eu aumento as chances de não perder essa operação que foi feita. E aqui está justamente um dos motivos por que nós não conseguimos um maior throughput com esse tipo de fila, apesar que ele é muito mais rápido que as filas clássicas, mas mesmo assim, para um cenário muito extremo, ele acaba não sendo adequado.

**[02:37]** Qual a diferença para a questão do stream? Quando é recebido aqui uma nova mensagem, por exemplo, nós não temos esse shared wall. Ela já vai para os arquivos de log, que nós já vimos aqui no curso. Esses arquivos são indexados, tem um tamanho máximo inicial por default de 500 MB, você pode mudar. No momento, no caso do stream que ele atinge esse tamanho, ele é fechado. Não tem mais nenhuma escrita nele, só vai ter leitura. Ainda mais porque o stream não remove a mensagem a cada consumo, só vai remover lá qual a política de retenção que você colocou, um mês, alguns dias, semanas, enfim. Mas quando... vamos imaginar o cenário agora mais voltado para a publicação, quando nós publicamos e queremos aquela confirmação aqui do RouteMQ, a diferença em relação às filas Coral, que na verdade a ideia não é que a gente faça o Fsync diretamente, mas vão estar os dados da operação em memória.

**[04:04]** E ele vai pegando esses, na verdade aqui vai ser o sistema operacional, o sistema operacional vai pegando esses dados e vai fazendo ele mesmo o F-Sync. Então é importante entender isso, que quando eu recebo aqui a confirmação, aquela confirmação que nós queremos ao publicar, Aqui a confirmação, aquela confirmação que nós queremos ao publicar, não significa que o dado já está lá escrito na veia do disco. A mensagem pode não estar escrita ainda no disco. escrita ainda no disco. Então, aqui nós estamos evitando esse F5 antes de fazer a publicação para poder ganhar um pouco mais de performance.

**[04:57]** Mas também essa operação é muito rápida, porque esses arquivos aqui só vão sendo acrescentados em modo append também. Então, se eu tiver um cenário extremo, vai que o servidor deu um crash inteiro e o RabbitMQ morreu. Se eu tiver esses dados aqui ainda na memória, vamos supor que o líder que está fazendo esse processamento, ele ainda não escreveu no segmento files. Então, nesse cenário que o servidor crashou, se está na memória RAM, crashou, perdeu. Então, é um cenário muito mais extremo. Mas como essa operação aqui tem um custo bem mais barato, ela tende a ser muito rápida, mas nós temos que deixar bem claro que existe uma probabilidade muito pequena de acontecer essa perda de mensagem.

**[05:54]** Não que isso nós não conseguimos contornar com determinados patterns com a nossa aplicação que está fazendo a publicação. Em questão de consumo, não. Está armazenado no segment file, não tem o acknowledgement, enfim, não tem que me preocupar com isso, mas é necessário deixar essa questão clara. Se eu tenho muitas operações ali na memória, faço com que a minha confirmação não demore tanto tempo também, livrando mais o ReptMQ. Então, voltando àquela questão do teorema CAP, ela é interessante de ser observada, é que eu tenho consistência, disponibilidade e tolerância a falhas, particionamento.

**[06:49]** Aqui nós temos os vários nós. As filas quórum querem priorizar muito consistência e querem ser muito tolerantes a falhas. Então, nesse cenário aqui, obviamente, eu perco um pouco de performance. Não significa que eu não vou estar disponível, mas não é minha prioridade. Talvez é bom imaginar o teorema CAP em relação a prioridades, e não que você vai escolher somente dois lados agora nas filas stream não significa que eu não tenho tolerância a falhas eu tenho, nós temos o quórum, esse particionamento entre nós, mas a consistência aqui, eu estou tirando um pouco dela em relação às filas quorum para que eu tenha mais disponibilidade e aqui eu ganho exatamente a performance.

**[08:03]** A gente está priorizando alguma coisa, então não tem bala de prata, o sistema perfeito, você vai pegar qualquer ferramenta, ReptMeQ, Apache Kafka, bancos de dados, não vão ter cenários 100% consistentes, 100% disponíveis e 100% tolerante a falhas. Justamente esse cenário de streams, por exemplo, se eu trabalho com isso aqui e eu vejo o que pode acontecer, imagina o servidor crachar totalmente ali. Então nós podemos usar alguns patroas ali na própria aplicação publicadora para, se alguma informação não foi processada, pode ser publicada novamente enfim, mas a questão é justamente lidar com essa carga de milhões de mensagens para que a gente tenha um throughput absurdo, imagine empresas de e-commerce muito grande que vão lidar ali com o volume de vendas ou com situações sazionais, você vai ter determinadas datas ali, você precisa lidar com um volume extremo, então nós podemos trabalhar com streams, mas às vezes em cenários, não, eu não quero, para mim, eu quero priorizar mesmo confiabilidade, eu não quero ter cenário nenhum que eu possa perder mensagem, apesar que é possível ainda perder mensagem.

**[09:29]** Nada perfeito. Ah, então eu vou trabalhar com o quórum. Então, se eu quero mais velocidade, stream. Se eu quero mais confiabilidade, quórum. Justamente é isso que o Reptime Queue quer dar. Mas lembra aquilo que eu falei, né? Depois das filas clássicas ele o foco do Raptime Q está mais hoje aqui em consistência antes estava somente nesses dois, não que não tivesse consistência mas ele estava se afastando um pouco mais, então é assim que funciona por debaixo dos panos

---

← [Anatomia dos streams](../m08-streams/f418-m08-a03-anatomia-dos-streams.md) · [Compatibilidade com linguagens de programação](../m08-streams/f418-m08-a05-compatibilidade-com-linguagens-de-programacao.md) →
