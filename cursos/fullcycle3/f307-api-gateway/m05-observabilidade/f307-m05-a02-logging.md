---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway"
modulo: "Observabilidade"
aula: 2
titulo: "Logging"
duracao: "09:56"
status: transcrita
conteudo_id: 8404
video_id: "42392896-b089-4f2f-b94d-44324cb1ccda"
temas: []
---

# Logging

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway](../f307-api-gateway.md) › [Observabilidade](f307-m05-observabilidade.md)

← [Monitoramento](../m05-observabilidade/f307-m05-a01-monitoramento.md) · [Tracing](../m05-observabilidade/f307-m05-a03-tracing.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente viu sobre métricas, a gente fez as primeiras configurações do Prometheus sobre métricas. Nesse vídeo a gente vai falar um pouco sobre logging, como que o Kong exporta o logging dos requests para você fazer algum tipo de agregação. E da mesma forma com que a gente trabalhou nas techs de métricas, a gente também fez algumas alterações aqui para a gente conseguir colocar a nossa tech de observabilidade. Na nossa tech de observabilidade basicamente a gente vai usar o Fluent Bits, que é uma ferramenta que entrega logs, ela coleta de algum lugar, ela recebe de algum lugar e encaminha para algum lugar.

**[00:46]** Aqui tem o AlaskSearch, que é o nosso banco de dados dos nossos logs, o AlaskSearch permite que a gente faça buscas bastante usando uma espécie de regular expression, usando likes, enfim, é um banco de dados bem interessante para fazer esse tipo de atividade. E por último o Kibana, que é uma ferramenta que vai mostrar visualmente para a gente buscar trabalhar no resultado dessa coleta de logs. Então basicamente é uma tech bastante padrão de coleta de logs, com um coletor aqui, com um banco de dados e com uma ferramenta visual, então eu subi aqui no Docker Compose, a parte importante aqui é que eu vou, essa porta aqui, eu estou usando a ferramenta Fluent Bits, e o Fluent Bits expõe a configuração da porta 5170 para a gente fazer envio de logs via TCP.

**[01:48]** Então isso é importante, esse é um detalhe importante, a gente saber que na porta 5170 eu posso enviar logs via TCP. Aqui também, da mesma maneira que a gente fez o Prometheus, tem algumas configurações aqui, então se você olhar aqui, é aqui que eu falo que eu vou fazer a coleta de logs, é o input de logs na porta 5170, com alguns detalhes aqui, e o formato JSON usando o input TCP. Tem algumas configurações aqui, mas o importante é a gente saber que na porta 5170 vai receber o dado. E ele vai jogar a saída, lembra que é uma ferramenta que coleta e joga para algum lugar, e vai jogar no Elasticsearch na porta 9200, se a gente olhar aqui, Elasticsearch, porta 9200.

**[02:42]** Isso potencialmente vai atrapalhar, você vai ter essa estética em algum momento nas suas aplicações, então você pode usar ela, aqui eu compose para a gente poder simular essa atividade de coleta de logs. Então, vamos lá no nosso Conga, dessa vez a gente vai habilitar por serviço, então a gente vai lá, a gente vai colocar a ferramenta de log lá, de coleta de log, o plugin de coleta de log lá dentro do Conga, no serviço, então a gente vai no serviço Betis aqui, que a gente previamente tinha cadastrado, a gente vai colocar plugins aqui, não tem nenhum deles, a gente vai colocar. Então, vamos lá, a gente está falando de log, TCP log, então, beleza, eu tenho aqui algumas informações para o consumer, eu não quero colocar para o consumer, o host aqui é o endereço do meu coletor de log, no nosso caso aqui, lembra, quando você está usando o Docker Compose, isso aqui vira uma entrada hostname na sua rede lá, então você vai colocar aqui o nome do container, fluentbit, lembra a porta, a porta que a gente estava falando, na porta TCP, eu estou usando, a parte importante aqui, é que eu estou usando o plugin TCP, tem o plugin de UDP, HTTP, então depende do jeito que você for fazer as suas configurações, que você coleta o log, você pode trabalhar com ele, beleza, no nosso caso a gente está fazendo TCP, então eu vou adicionar o plugin aqui e simples assim, qualquer host, porta e tudo aqui está configurado certinho, é tudo que eu preciso, então,

**[04:25]** vamos dar uma olhada na porta do Kibana, que é a ferramenta lá, para a gente visualizar, então 5601, então 5601, é isso que você vai ver na hora que você entrar no seu Kibana, ele não tem usuário aqui, eu já coloquei para cdme, lógico que no ambiente produtivo isso vai ter usuário, tudo mais, tudo controle, então, vamos dar uma analisada no que aconteceu com aqueles logs lá, vamos ver se estão chegando os logs, bom, beleza, eu tinha desabilitado aqui em um momento, para a gente simular a configuração lá, e eu estava coletando antes, mas veja que já tem, 7.5, veja que já tem uma série de entradas de logs, colocando qual é o índex aqui, qual é o tempo de latência, qual que é o tempo, alguns headers, vejam quantos de configuração, o método, qual que é o size, qual que é a URL da chamada do meu serviço, vejam quantas informações eu tenho aqui, para eu trabalhar com agregações desses logs, eu quero, sei lá, ver quanto teve de procurar quantos headers mandaram para uma determinada, por exemplo, API key, eu consigo fazer várias agregações com esse log, esse log oferece, como vocês podem ver aqui, ele oferece uma série de dados aqui, ele não tentou nenhuma vez fazer retry, que mais aqui, qual foi o upstream, qual foi

**[06:07]** o upstream, qual porta que ele tentou, então veja que aqui eu tenho uma série de dados que eu posso fazer agregações, já está subindo aqui, o tempo está aumentando, está aumentando o número de coleta de logs, veja que com uma simples configuração, eu já tenho uma série de informações que eu posso trabalhar agregação, por exemplo, que hora aconteceu, o IP do cliente, quantas vezes ele tentou, qual foi o tempo de latência, quais headers estavam incluídos na requisição, uma parte importante é que, por padrão, nenhum log do Cong API Gateway loga o body da requisição, por que?

**[06:53]** Porque isso, em geral, vai trazer problemas de performance, porque você vai ter que analisar e parciar o body da requisição para enviar para o seu sistema de log, então nenhum plugin open source do Cong faz a coleta do body para o envio em um sistema de log, até porque em alguns casos, dependendo do que você está passando na sua aplicação, podem ter informações sensíveis, podem ter informações que, por exemplo, você vai trabalhar por conta da série GPD, então é bastante importante que nenhuma ferramenta, pelo menos o plugin open source do Cong, faz o repasse do body na configuração de log, tanto HTTP, quanto TCP, quanto UDP, como vocês podem ver, aí a gente só está trabalhando com request headers e response headers, porque potencialmente a gente não tem informação sensível, a gente não tem informação que vai demandar a gente lidar com os dados.

**[07:55]** E também, o maior problema quando a gente está falando de body, na verdade, é o tempo do API Gateway processar esse body para enviar para um sistema de coleta de logs, o que aumentaria significativamente o tempo de processamento e o consumo de recurso computacional, porque você vai ter que parar a processar o body para fazer o envio para uma coleta, então isso não é legal, pode ser que você tenha problemas de performance. Com isso a gente consegue fazer muita coisa, a gente consegue trabalhar com muitas agregações aqui, eu estou mostrando basicamente o funcionamento e depois você pode colocar os gráficos, as pesquisas que você quiser.

**[08:44]** Então aqui também tem os campos, como vocês podem ver, a gente tem tanto o request quanto o dados do response, pode ser que o Congue colocou algum header, por exemplo, de modificação, então você veria o que você conseguiria encontrar aqui. Então é bastante simples, fazer a configuração de log usando a TCP, eu só informei o host, só informei a porta e pronto, o Congue já está mandando para lá e eu já tenho uma técnica de coleta de logs para eu trabalhar ali em manter esse ambiente em produção. Então tem o métrica, que já é o primeiro ponto que eu vou olhar para ver se tudo dá certo, depois eu tenho uma parte um pouco mais analítica, que é o log, então a gente fez a configuração do plugin de log, então isso também vai ajudar no monitoramento, vai ajudar muito você a trabalhar com o Congue em ambiente produtivo.

**[09:42]** Então é isso pessoal, a configuração, a gente fez a configuração do plugin TCP, a gente já está coletando logs e no próximo vídeo a gente vai ver como trabalhar um pouco com o sistema distribuído usando o tracing distribuído, então até lá pessoal.

---

← [Monitoramento](../m05-observabilidade/f307-m05-a01-monitoramento.md) · [Tracing](../m05-observabilidade/f307-m05-a03-tracing.md) →
