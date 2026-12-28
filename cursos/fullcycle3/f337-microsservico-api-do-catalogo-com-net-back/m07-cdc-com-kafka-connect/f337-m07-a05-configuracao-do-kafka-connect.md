---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "CDC com Kafka Connect"
aula: 5
titulo: "Configuração do Kafka Connect"
duracao: "05:35"
status: transcrita
conteudo_id: 11829
video_id: "c0aa52a1-0ee2-4a96-8c51-3675daa94c99"
temas: []
---

# Configuração do Kafka Connect

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [CDC com Kafka Connect](f337-m07-cdc-com-kafka-connect.md)

← [Conceitos básico do Kafka Connect](../m07-cdc-com-kafka-connect/f337-m07-a04-conceitos-basico-do-kafka-connect.md) · [Configuração do Debezium](../m07-cdc-com-kafka-connect/f337-m07-a06-configuracao-do-debezium.md) →

## Transcrição

**[00:00]** Olá! Seja muito bem-vindo a mais uma aula aqui do nosso curso. E agora que nós já revisamos os conceitos básicos do Kafka Connect, nós vamos configurá-lo aqui no nosso Docker Compose, tá? Então vamos adicionar a definição dele aqui. Eu vou colar toda a definição, tá? Lembrando que este Docker Compose está lá no nosso repositório, lá no repositório do projeto, então você pode ir lá, baixar este arquivo e utilizá-lo, tá? Tem várias variáveis de ambiente aqui, que a maioria nós podemos deixar com os valores padrões, os valores default, então a gente não precisa se preocupar em explicar cada um deles e definir cada um deles, tá? Mas basicamente nós temos aqui o nome do nosso serviço, a imagem que vem lá da Confluent, CP Kafka Connect Base, a versão 6.0.0, o nome do nosso container é Kafka Connect, nós estamos expondo a porta 80, 83, tá? Essa porta aqui, ela está exposta para que a gente possa acessar a API do Kafka Connect, a API REST. Dessa forma nós conseguimos configurar o nosso conector de uma forma muito mais simples, tá? Nós conseguimos fazer isso através de um JSON, que nós vamos enviar no corpo de uma determinada requisição, para a gente configurar o nosso conector, tá bom? Vocês verão isso daqui a pouco. Nós temos também a definição das nossas networks, né? Nós precisamos ter acesso à Network Service Catalog, que é a network onde roda o nosso banco de dados da Confluent Catálogo de Vídeos, tá? Para que o Kafka Connect consiga ler todos os logs, né, do banco de dados, ele precisa ter acesso a essa rede, tá? E claro também a rede Catalog API, que é onde está rodando o Kafka mesmo. Nós temos as variáveis de ambiente, onde nós estamos aqui definindo qual que é o host em que

**[01:41]** o Kafka está rodando, novamente a porta onde a API REST será exposta, tá? Nós temos o Group ID aqui, Kafka Connect, algumas configurações aqui relacionadas a offsets, dados e config de forma geral, são tópicos de configuração, tá? Nós temos os Key e Value Converters, esses caras aqui eles servem justamente para transformar ou para converter os valores que são recebidos, tanto no payload de uma mensagem, como na chave, né, na key de uma determinada mensagem. Então, no nosso caso a gente vai ter aí as chaves como String e o payload como JSON, tá? Nós poderíamos ter um Avro, por exemplo, e nesse caso nós teríamos que especificar aqui o Avro Converter para que a gente consiga ler esses valores dessas mensagens, tá? E nós temos aqui várias outras variáveis de ambiente relacionadas ao Log4J e assim por diante, Replication Factor que nós vamos manter comum, porque nós estamos simplesmente trabalhando aqui no nosso ambiente de desenvolvimento, temos aqui a configuração de Volume, estamos mapeando o Volume tConnect01 para a pasta Data e nós, claro, adicionamos ele aqui, na verdade ainda não adicionamos, né, precisamos adicionar, então deixa eu colocar ele aqui.

**[02:57]** Beleza, temos também alguns comandos, tá? E esses comandos aqui eles são essenciais para que a gente consiga instalar o conector que nós iremos utilizar de fato, tá? Nós vamos utilizar o Debian e o Debian Connector MySQL, tá? Esse aqui é o conector que nós iremos utilizar para ler todos os logs, todos os eventos, né, que aconteceram naquele banco de dados e publicar todos eles no Kafka, que a versão que nós estamos utilizando é a versão 1.2.2, tá bom? Então, é isso aqui, nós já temos já o nosso Docker Compose configurado da forma como nós desejamos, vamos simplesmente rodar todos esses serviços aqui, verificar se todos os containers, né, serão criados da forma como nós esperamos. Eu já estou rodando aqui o banco de dados CatalogDB, tá? O MySQL para que a gente, na próxima aula, faça a configuração e veja funcionando, veja aí os eventos chegando lá no Kafka a partir das alterações que nós realizamos no banco de dados, tá? Mas o que nos interessa nessa aula é essa parte aqui, onde nós temos o Kafka Connect, de fato, o Zookeeper Kafka Control Center rodando. Se nós olharmos aqui no Connect, nós vamos ter uma série de logs, deixa eu só subir aqui para iniciar, e nós temos aqui a parte de instalação do conector, tá? Que aparentemente aconteceu tudo com sucesso, nós não tivemos nenhum problema.

**[04:25]** Então, aparentemente está tudo certo. Vamos só dar uma olhada lá no nosso Kafka Center. Então, deixa eu abrir meu navegador aqui, deixa eu redimensionar aqui a janela para que fique um pouco mais fácil nós visualizarmos, tá? Beleza, vamos navegar até localhost 9021, se eu não me engano, isso. Beleza, temos acesso ao Control Center aqui, nós já temos os nossos tópicos, né, 53 tópicos, e se nós darmos uma olhada aqui, nós já temos o Connect, tá? Connect Tfue, porém, nós não temos nenhum conector. Nós temos o Kafka Connect rodando, pronto para receber seus conectores, para adicionar os conectores aqui, porém, nós não adicionamos nenhum ainda. Nós podemos adicionar através do próprio Control Center, tá? Através da interface gráfica, porém, é muito mais fácil nós já pegarmos todas essas configurações em um arquivo JSON e simplesmente submeter através da nossa API REST, dessa forma a gente até garante que nós não teremos aí nenhum problema, tá? Porém, toda essa configuração será feita na próxima aula. Espero que você esteja gostando até aqui, nós nos vemos na nossa próxima aula.

---

← [Conceitos básico do Kafka Connect](../m07-cdc-com-kafka-connect/f337-m07-a04-conceitos-basico-do-kafka-connect.md) · [Configuração do Debezium](../m07-cdc-com-kafka-connect/f337-m07-a06-configuracao-do-debezium.md) →
