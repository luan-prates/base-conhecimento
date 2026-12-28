---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com .Net ( Back-end )"
modulo: "CDC - Agregado de Categoria"
aula: 2
titulo: "Criação do projeto e adição de dependências"
duracao: "04:35"
status: transcrita
conteudo_id: 11832
video_id: "2ec76134-9b98-4363-ad80-2e807001f354"
temas: []
---

# Criação do projeto e adição de dependências

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com .Net ( Back-end )](../f337-microsservico-api-do-catalogo-com-net-back.md) › [CDC - Agregado de Categoria](f337-m08-cdc-agregado-de-categoria.md)

← [Introdução](../m08-cdc-agregado-de-categoria/f337-m08-a01-introducao.md) · [Configurações de conexão e models](../m08-cdc-agregado-de-categoria/f337-m08-a03-configuracoes-de-conexao-e-models.md) →

## Transcrição

**[00:00]** Olá, sejam muito bem-vindos a mais uma aula aqui do nosso curso e na aula de hoje nós iremos adicionar um novo projeto a nossa solution e nós iremos adicionar nesse projeto todos os nossos consumidores, categoria consumer, gênero consumer e assim por diante. Para cada um dos agregados que nós teremos, nós iremos adicionar os consumidores nesse novo projeto e cada um desses consumidores eles serão um background service, ou seja, nós iremos adicionar cada um deles como hosted service na nossa API, muito semelhante àquilo que nós fizemos lá no Admin e Catálogo de Vídeos. E eu sei que esse não é o cenário ideal, em ambiente de produção geralmente nós, provavelmente, nós não faríamos isso. Nós teríamos provavelmente uma console application rodando todos esses consumidores e nós teríamos ali dois packages que nós iríamos fazer o deploy deles em ambientes provavelmente separados, nós iríamos escalar esses serviços de forma totalmente diferente, de forma separada, até porque é o que faz sentido, porque muitas vezes a nossa API ela vai ter ali vários acessos e nós vamos precisar escalar ela em várias tasks ou em vários containers no Kubernetes, por exemplo, ou seja, lá o serviço que estiver rodando, porém para os nossos consumidores nós não precisamos disso. Nós podemos ter ali, por exemplo, três instâncias para cada consumidor ou três instâncias rodando todos os consumidores conectados a cada uma das três partições de cada tópico, por exemplo, e isso é o suficiente. Então, nós não precisaríamos escalar isso da mesma forma como nós escalamos a nossa API, mas a ideia aqui é que fique mais simples de nós entendermos e a ideia de criar projetos separados também é bem

**[01:46]** tranquilo, seria muito fácil nós criarmos projetos separados aqui, porém não agregaria muito, eu criar cada um dos projetos, configurar todas as gestões de dependências e assim por diante, até por isso que nós decidimos colocar todos esses consumidores como hosted services, beleza? A mesma explicação que eu dei ali para o Admin do catálogo de vídeos, tá? Então vamos lá, nós iremos aqui então adicionar um novo projeto na pasta source, new project, ele será um class library e o nome do projeto será fccodeflixcatalog.infra.messaging Beleza? Esse será o nome do nosso projeto, o diretório do projeto já existe, existe porque eu já havia criado em outra branch, então só um momento que eu vou excluir aqui o diretório desse projeto, tá? Vamos lá, source, inframessaging, beleza?

**[02:42]** Diretório excluído, agora sim, agora eu consigo criar sem nenhum problema, o projeto foi adicionado aqui, eu vou só adicionar ele ao Git para manter aqui essas classes em vermelho, né? Como se fosse um erro, eu vou excluir essa classe 1 aqui que nós não precisamos dela e eu vou adicionar as dependências que nós precisamos, tá? Então eu vou abrir aqui o nosso csproje, eu vou criar um itemgroup, beleza? E eu vou adicionar aqui todas as referências, tá? Deixa eu copiar, deixa eu colar aqui, e o que nós precisamos é do Confluent Kafka, eu estou usando a versão 2.2.0 e nós vamos precisar desses dois packages aqui da Microsoft para nos auxiliar com a parte de injeção de dependências, de configurações e assim por diante, nós veremos aí onde nós iremos utilizar isso, tá? Mas em termos de dependência, por enquanto, é isso que nós precisamos. Além disso, eu vou adicionar algumas pastas aqui dentro, que serão necessárias para nós organizarmos de forma mais, de uma forma melhor o nosso projeto, tá? Nós teremos uma pasta de models, onde nós criaremos as classes que vão representar os models das mensagens, dos payloads das mensagens e assim por diante, nós teremos também uma classe chamada JSON Converters, vamos lá, JSON Converters, nós vamos precisar criar aí alguns converters customizados para nós fazermos o deserialize das mensagens e também será bastante importante para nós serializarmos as mensagens quando nós estivermos testando, tá? Nós iremos criar também o outro diretório, que será um diretório de configuration.

**[04:19]** Beleza? E, bom, por enquanto é isso, tá? A ideia dessa aula é simplesmente nós termos aí a estrutura do nosso projeto já definida e na próxima aula nós vamos começar de fato com a implementação, lembrando, porém, que nós temos que pensar primeiro nos testes. Portanto, vejo você na próxima aula.

---

← [Introdução](../m08-cdc-agregado-de-categoria/f337-m08-a01-introducao.md) · [Configurações de conexão e models](../m08-cdc-agregado-de-categoria/f337-m08-a03-configuracoes-de-conexao-e-models.md) →
