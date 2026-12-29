---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Observabilidade com Elastic Stack"
modulo: "Visualizations e Alerting"
aula: 1
titulo: "Visualizations"
duracao: "05:55"
status: transcrita
conteudo_id: 1540
video_id: "596b8b57-70fa-4e6d-91a3-d30da7afcdc2"
temas: []
---

# Visualizations

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Observabilidade com Elastic Stack](../dp23-observabilidade-com-elastic-stack.md) › [Visualizations e Alerting](dp23-m07-visualizations-e-alerting.md)

← [Logs, Metrics and Traces correlation](../m06-traces/dp23-m06-a08-logs-metrics-and-traces-correlation.md) · [Create Visualizations](../m07-visualizations-e-alerting/dp23-m07-a02-create-visualizations.md) →

## Transcrição

**[00:01]** Fala pessoal, bem-vindos a mais uma aula e nesta aula falaremos sobre Kibana Visualizations, que nada mais são do que as formas que nós temos dentro do Kibana para representar os dados que estão armazenados no Elasticsearch. Então podemos criar gráficos, tabelas, mapas, métricas e etc. Nós já víamos trabalhando com essas Kibana Visualizations naqueles dashboards built-in das integrações, seja por exemplo as integrações como Kubernetes, System, Kafka e até mesmo a do Postgres, todas elas continham dashboards built-in e dentro desses dashboards, cada um desses painéis aqui definidos são justamente as nossas visualizações. Mas, agora nas próximas aulas... Nós vamos explorar a capacidade do Kibana de fazer a criação de visualizações customizadas de acordo com o nosso caso de uso.

**[00:48]** E o porquê disso? Porque às vezes esses dashboards built-in, por mais que sejam muito úteis, podem não atender todos os requisitos de um caso de uso. Por exemplo, pela mesma distribuição de painéis, ou por estar faltando algum KPI que seria interessante para o time analisar. Para esse tipo de cenário, o Kibana oferece a flexibilidade que você crie seus próprios dashboards customizados em cima dos dados que estão armazenados dentro do Elasticsearch. E é justamente isso que vamos explorar. Beleza? Então, aqui no Kibana, a gente tem vários painéis que nós podemos criar se a gente for ver na documentação oficial do Kibana. Nós não abordaremos todos esses métodos, mas abordaremos os principais e os mais utilizados aqui na hora de criação de dashboards, principalmente focado no caso de uso de observabilidade. Então vamos lá. Vamos explorar quais são esses visualizations que podem ser criadas.

**[01:37]** O primeiro deles é o Lens. O Lens é o editor moderno de visualizações do Kibana. Ele possui uma interface drag and drop, que vem para justamente facilitar e treinar a experiência do usuário mais rápida e intuitiva. Ele permite criar gráficos e tabelas arrastando campos de um data view para a área de trabalho, enquanto o Kibana sugere automaticamente os tipos de visualizações mais adequados com base nos dados. Então, ele é a ferramenta de criação de dashboards padrão do Kibana e ele é o mais recomendado para a maioria dos casos de uso, justamente pela simplicidade que ele oferece e, ao mesmo tempo, pelo poder que ele oferece, tendo diversos tipos de visualizações como... Por exemplo, aqui a gente pode ver essa visualização do tipo pizza, explorando, por exemplo, o status code de algumas respostas que tiveram para requisições HTTP.

**[02:25]** Ou aqui, por exemplo, a questão de log level. Então, ele consegue fazer aqui uma sumarização, por exemplo, da quantidade de log levels que nós tivemos na nossa aplicação. Então, é bem interessante a flexibilidade que o Lens oferece tanto para... criação de dashboards focados em dados de séries temporais. Mas até mesmo para outros tipos de dados. Então, o Lens eu consigo criar métricas, eu consigo criar gráficos em barra, gráficos em linha, como a gente vai explorar também nas próximas aulas. E ele vai ser de longe o método que nós mais utilizaremos para fazer criações de visualizações aqui dentro do Kibana, perfeito? O outro método que nós temos aqui é o Vega, tá bom? O Vega é uma sintaxe, ele é um método que utiliza uma gramática para criar visualizações personalizadas. Só que... O Vega, diferente mesmo do Lens, o Vega só é recomendado para usuários avançados, que se sintam muito à vontade escrevendo consultas no Elasticsearch manualmente, porque o Lens fornece uma camada de abstração altíssima para que você não tenha que se preocupar exatamente com a sintaxe de uma query que seria utilizada no Elasticsearch, ou como eu faria a agregação específica de um campo, nada disso você tem que se preocupar, o Lens já faz essa camada de abstração para você.

**[03:34]** Diferente do Vega, o Vega requer que você... Escreva toda a sua query no Elasticsearch naquele formato DSL, tá bom? Que é justamente... A query que é utilizada naquele endpoint underscore search que nós testamos nos nossos módulos passados. E além disso, a própria criação da visualização em si também é feita dinamicamente via um JSON, via codificação. Então ele requer realmente mais expertise e não é recomendado para todos os usuários, mas ele oferece de todos a maior flexibilidade para diferentes tipos de criações de visualizações. Então, eu estou deixando aqui nesse material a documentação também oficial do Kibana e a documentação do Vega para caso vocês queiram ver mais opções, mais exemplos do que pode ser feito com a utilização do Vega.

**[04:20]** Perfeito? E por último, que seria também um dos mais utilizados, são os Maps. Então, o Elasticsearch, o Kibana, ele possui a feature de criação de Maps, onde a gente pode utilizar, por exemplo, várias camadas e índices para mostrar todos os meus dados em um único mapa. Então, olhando aqui o exemplo... que a gente pode ver aqui abaixo, a gente pode ver, por exemplo, aqui a quantidade de arrecadação, por exemplo, em um único país, mostrando no mapa. A gente poderia, por exemplo, fazer um mapeamento de voos, de origem e destino. Então, tem vários casos de uso que a gente pode utilizar. Mas se a gente for pensar focado em observabilidade, a gente pode pensar, por exemplo, de tentar identificar a origem dos requests que estão sendo feitos na nossa aplicação. Então, eu consigo pegar dados de localização e... exemplo, mapear a origem desses requests e entender de qual país a minha aplicação está sendo mais acessada.

**[05:13]** Então, isso é bem interessante, tanto para a identificação de casos de DDoS, por exemplo. Até mesmo para casos de identificar onde a minha aplicação está tendo mais usuários ativos. Então, todas essas métricas, todos esses dados utilizando Maps, você consegue visualizar todos esses pontos de maneira muito intuitiva e muito prática. Então, esses são os três principais approaches que nós utilizaremos aqui nesse módulo. Fornecem já um poder absurdo de como a gente pode utilizar o Kibana para diferentes casos de uso, mas ao mesmo tempo mostrando o poder da combinação desses três métodos quando a gente fala do caso de uso de observabilidade. Perfeito? Aguardo vocês na próxima aula.

---

← [Logs, Metrics and Traces correlation](../m06-traces/dp23-m06-a08-logs-metrics-and-traces-correlation.md) · [Create Visualizations](../m07-visualizations-e-alerting/dp23-m07-a02-create-visualizations.md) →
