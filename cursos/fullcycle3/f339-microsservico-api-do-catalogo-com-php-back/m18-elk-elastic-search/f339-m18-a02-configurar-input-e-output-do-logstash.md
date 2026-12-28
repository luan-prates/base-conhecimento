---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "ELK (Elastic Search)"
aula: 2
titulo: "Configurar input e output do logstash"
duracao: "05:15"
status: transcrita
conteudo_id: 11780
video_id: "0dce916e-30be-484f-8e8c-10af19bb9bfb"
temas: []
---

# Configurar input e output do logstash

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [ELK (Elastic Search)](f339-m18-elk-elastic-search.md)

← [Subir e configurar containers elk](../m18-elk-elastic-search/f339-m18-a01-subir-e-configurar-containers-elk.md) · [Jogar logs do laravel para o logstash com udp](../m18-elk-elastic-search/f339-m18-a03-jogar-logs-do-laravel-para-o-logstash-com-udp.md) →

## Transcrição

**[00:00]** Depois que eu iniciei meus containers aqui tudo voltou a funcionar e aqui agora a gente tem nosso arquivo do Logstash e aqui a gente pode fazer as configurações dele, tanto de inputs, filtros, se por exemplo eu tenho um input eu posso passar por um filtro para depois mandar para um output, para uma saída, para um output, beleza, então o que a gente vai fazer agora? Então a gente define nossos inputs, ou seja, quais são as nossas entradas, aqui eu tenho várias opções, dentro do sistema de documentação do Logstash, então o que a gente vai ter aqui é uma entrada do tipo UDP, por que UDP? Se eu olhar aqui no nosso Docker Compose, veja que aqui eu estou expondo uma porta 4718 com UDP, então eu vou falar que eu vou ter uma entrada UDP e que eu faço as confrações, qual confração eu vou precisar aqui?

**[00:53]** Apenas a porta, no caso a porta que a gente mapeou aqui, é a 4718, beleza, então aqui a gente tem a nossa primeira entrada, lembrando que eu queria ter entrada HTTP, tem N tipos de entradas que você pode trabalhar aqui, aqui eu poderia ter os filtros no meio do caminho para pegar esses dados e filtrar, remover algumas coisas que são inúteis, e nós temos também o mais principal agora, o output, aqui no output a gente tem várias opções de saída, eu podia mandar aqui para o STDout, ou seja, devolver no próprio terminal, então se eu faço um curl para cá com o UDP, ele conseguiria mostrar no próprio terminal, o STDout, no caso a gente vai mandar para o Elasticsearch, ele tem driver para esse, ou seja, ele tem esse suporte ao Elasticsearch, aqui eu passo quais hosts, a gente sabe que o Elasticsearch trabalha com múltiplos hosts, no caso a gente tem apenas um, que está trabalhando em, eu até acessei na última aula, é aquele 9200, então o nome que eu contei, Elasticsearch, 9200, beleza, poderia passar aqui todos os hosts, e aqui eu passo um index, esse index é bem importante para a gente, e vai ajudar muito, por exemplo, eu posso passar aqui um prefixo, eu coloco aqui, esses logs vêm do AppLibrary, pode ser qualquer nome, podia chamar de Logstash, AppLibrary ou Logstash, beleza, como você quer o meu índice, aqui é uma configuração importante, você vai fazer isso aqui, exatamente como estou fazendo, porque isso daqui a gente vai depois criar um filtro, um gráfico para separar os logs por data, então o que eu coloco mais, o ano, o mês e o dia, isso é bem importante, então estou colocando todos os nossos

**[02:40]** logs, que manda para lá, com esse prefixo, porque assim eu consigo separar por data, aí eu consigo depois montar um gráfico e saber, ah, o dia está gerando 5 logs, o ano está gerando 3, o ano está gerando 20, enfim, beleza, então a gente criou nosso input, nosso output, agora o que a gente pode fazer? Posso reiniciar meu container, eu vou reiniciar aqui pelo, eu coloco aqui para não ter que acessar o terminal, poderia acessar o terminal também, não faz, eu vou reiniciar aqui, está até caindo, porque não tem um arquivo lá, e aqui então eu vou, se eu matar ele, posso até matar ele e subir de novo, sem problema, matei ele, e o que eu faço? Pego o meu terminalzinho aqui, e ele caiu justamente porque não tem esse arquivo que a gente criou agora, então fullcycle está dentro de fullcycleapp, eu dou um docker impose app novamente, e inicio ele aqui, agora eu conferir se ele não vai cair, acredito que não vai cair mais, eu posso conferir pelo docker ps ou simplesmente pelo, por aqui também, aí agora já está certinho, beleza, então já está funcionando, deixa eu acessar ele aqui, nessa porta aqui ele me dá, 9600, veja que ele está aqui bonitinho, colete certinho, está aqui também, se eu acessar aqui um 5600 para acessar o Kibana, vamos ver que ele vai acessar também, 600, 01, está aqui, veja que o meu Kibana também está aqui, então tem o lsqcert respondendo, temos aqui o lockstash respondendo e o Kibana, beleza, então aqui já está ok,

**[04:25]** e esse arquivo aqui já garante a configuração que a gente precisa, então a gente já definiu as nossas entradas e as saídas, agora o que a gente tem que fazer, definir o driver no larvo, justamente para mandar uma conexão UDP, importante você depois dar uma pesquisada sobre essa conexão UDP, mas a diferença é que eu simplesmente mando a requisição para lá e não fico verificando, por exemplo a TCP, eu preciso estabelecer a conexão, eu preciso ter a resposta que está dando certo ou não, então o UDP eu só mando e eu não preciso esperar esse feedback para saber se está em pé ou não essa conexão entre os serviços, então o UDP é mais simples aqui para a gente e vai atender muito bem para gerar esses logs aqui, então por hora é isso, na próxima aula então a gente continua as configurações aqui, para fazer agora a implementação no larvo, para mandar o lockstash, então é isso aí e bora continuar.

---

← [Subir e configurar containers elk](../m18-elk-elastic-search/f339-m18-a01-subir-e-configurar-containers-elk.md) · [Jogar logs do laravel para o logstash com udp](../m18-elk-elastic-search/f339-m18-a03-jogar-logs-do-laravel-para-o-logstash-com-udp.md) →
