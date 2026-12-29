---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Observabilidade com Elastic Stack"
modulo: "Introdução a Elastic Stack e Observabilidade"
aula: 6
titulo: "Kibana"
duracao: "05:32"
status: transcrita
conteudo_id: 1501
video_id: "83fc7055-2bc9-4fe6-9ce9-4a219f9a0a09"
temas: []
---

# Kibana

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Observabilidade com Elastic Stack](../dp23-observabilidade-com-elastic-stack.md) › [Introdução a Elastic Stack e Observabilidade](dp23-m01-introducao-a-elastic-stack-e.md)

← [Elasticsearch Data Tiers](../m01-introducao-a-elastic-stack-e/dp23-m01-a05-elasticsearch-data-tiers.md) · [Elastic Agent - Fleet](../m01-introducao-a-elastic-stack-e/dp23-m01-a07-elastic-agent-fleet.md) →

## Transcrição

**[00:01]** Fala pessoal, Nessa aula abordaremos o que é o Kibana e como ele se integra na Elastic Stack. Tá bom? Então vamos começar. O Kibana é a interface web da Elastic, utilizada para explorar, visualizar e gerenciar os dados que estão no Elasticsearch. Então o Kibana vai funcionar como a UI que nós vamos utilizar para acessar o Elasticsearch. O Elasticsearch, todas as interações nele podem ser feitas via API REST, só que ele por si só não possui uma interface gráfica. A interface gráfica que a Elastic Stack provê para que nós possamos utilizar é justamente o Kibana. Ela vai nos permitir, por exemplo, criar dashboards e gráficos em cima dos índices do Elasticsearch. Vai nos permitir fazer consultas ad-hoc, pesquisar dados, analytics, em cima dos logs, métricas e traces, e até mesmo documentos de negócios que estão armazenados no Elasticsearch.

**[00:55]** E nós podemos utilizar diversas linguagens de busca, tá bom? Então tem o KQL, que é a linguagem própria do Kibana, que ela é muito intuitiva. E também temos a própria linguagem do Elasticsearch, que é o SQL. Então a gente pode ter diversos métodos de aplicação de filtro para que a gente possa ter buscas relevantes nessas nossas análises. A gente também pode utilizar o Kibana para fazer investigação de incidentes de observabilidade e segurança. Então a gente pode fazer todo um tracking de exatamente qual foi a causa raiz do problema diretamente no Kibana e até mesmo fazer a criação de alerts, por exemplo, dentro do Kibana, além de administrar, por exemplo, todo o cluster de Elasticsearch e seus índices. Então, eu consigo criar índices via Kibana, eu consigo definir mappings que seriam equivalentes aos esquemas de uma tabela num banco de dados relacional, posso fazer gerenciamento de usuários e diversas outras funções aqui dentro do Kibana.

**[01:45]** Então, no geral, o Elasticsearch vai ser o motor e o Kibana vai ser esse painel de controle para operar esse motor. Então vamos dar alguns exemplos. Aqui eu tenho um cluster de Elasticsearch rodando, e essa aqui é a interface do Kibana, como já mostrei anteriormente. Mas vamos tentar explorar um pouquinho mais ela. Então, por exemplo, eu falei sobre a questão de gerenciamento de usuários. Então aqui em Stack Management eu tenho uma aba aqui chamada Users. Aqui eu tenho o poder, por exemplo, de criar um usuário. Então eu posso criar um usuário chamado Test. Eu posso definir uma senha para o meu usuário. E eu posso definir uma role para ele, que seria o meu nível de permissionamento que eu vou ter aqui dentro da stack.

**[02:37]** Então eu criei um usuário via Kibana. Mas aí você pode se perguntar, esse usuário, ele foi criado apenas no Kibana ou eu também preciso criá-lo no Elasticsearch agora? Então, é nessa hora que vale a pena mencionar. O Kibana, para muitas dessas operações... Ele vai funcionar simplesmente como um client. Por debaixo dos panos, O que está acontecendo é que o Kibana está chamando a API do Elasticsearch e a criação do usuário foi feita no Elasticsearch, Não no Kibana. Então, para diversas operações, é exatamente isso que vai acontecer. Mas o Kibana também possui suas próprias funcionalidades. Então, vamos tentar dar um exemplo. Se a gente vier aqui no Home, A gente pode utilizar uma feature aqui chamada Try Sample Data. O que significa? Ele vai dar alguns... Alguns datasets de exemplo que nós podemos utilizar para mostrar Um pouquinho de como o Kibana funciona e suas principais funcionalidades.

**[03:30]** Então, a gente pode fazer aqui o upload, e se eu clicar aqui em View Data, A gente vai ter aqui, por exemplo, o dashboard. Então, olha que legal, isso daqui é um dashboard que é possível criar com o Kibana. O que aconteceu por debaixo dos panos? Quando eu cliquei aqui em Upload Data, por debaixo dos panos, O que foi feito foi a criação de um índice, Então, se eu pesquisar aqui, eu Vou ter um índice chamado Kibana Sample Data Flight, tá bom? Se eu clicar, Se eu der um search nele, eu vou conseguir ver documentos sobre voos, tá bom? Aqui, Feitos aqui nos Estados Unidos. Então, Eu vou ter diversos aqui documentos sobre voos, Porque, como eu mencionei anteriormente, Todos os dados do Elasticsearch são armazenados no formato JSON.

**[04:19]** Então, eu vou ter diversos dados e, com o poder do Kibana... Eu posso criar dashboards em cima desses dados. Então, olha que legal, Eu tenho a flexibilidade de criar visualizações no formato de barras, Eu posso criar no formato de métricas, Eu posso criar tabelas, e até mesmo eu posso criar mapas. Então, olha que legal, por exemplo, A questão de origens com maior número de voos atrasados. Então, olha o tanto de coisas que eu posso criar aqui com o Kibana. Aqui, eu também poderia estar criando alertas, Então, se eu quisesse vir aqui em Stack Management e criar alertas, Eu também poderia criar alertas personalizados para aqueles meus dados, Então, caso um determinado número de voos atrasados aconteçam para uma região, Eu poderia emitir algum alerta indicando que poderia ter Um problema naquela região e, assim, por diante.

**[05:08]** Então, o legal é que eu tenho tudo isso de maneira unificada aqui em uma única UI. E o Kibana é justamente esse poder aqui da Elastic Stack, Onde você consegue transformar algo que é complexo E robusto em algo simples de interagir. Então, esse é o que eu tenho para essa aula por hoje, Pessoal. Vejo vocês na próxima aula.

---

← [Elasticsearch Data Tiers](../m01-introducao-a-elastic-stack-e/dp23-m01-a05-elasticsearch-data-tiers.md) · [Elastic Agent - Fleet](../m01-introducao-a-elastic-stack-e/dp23-m01-a07-elastic-agent-fleet.md) →
