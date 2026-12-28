---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Gateway de genre"
aula: 10
titulo: "Testes de regressão manuais"
duracao: "03:49"
status: transcrita
conteudo_id: 12645
video_id: "cc7fcf06-5be5-47d7-a222-941eca0ebd11"
temas: []
---

# Testes de regressão manuais

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Gateway de genre](f334-m17-gateway-de-genre.md)

← [Implementando o método findAll do gateway de genre](../m17-gateway-de-genre/f334-m17-a09-implementando-o-metodo-findall-do-gateway-de-genre.md) · [Criando o genre rest gateway](../m18-kafka-listener-do-cdc-de-genre/f334-m18-a01-criando-o-genre-rest-gateway.md) →

## Transcrição

**[00:00]** Bom, agora que a gente já fez todo o gateway e a gente já habilitou ele lá como componente principal, vamos subir a aplicação e brincar com o nosso querido GraphQL, GraphQL, a UI do GraphQL. Primeiro eu tenho que habilitar todos os containers aqui, vou subir tudo. a UI do GraphQL, primeiro eu tenho que habilitar todos os containers aqui, vou subir tudo, já vou até pegar, cadê, vamos já num testezinho aqui, de genre, vamos no teste de, lá de domain, que vai ficar mais rápido então vamos pegar um gênero aqui vou dar com o modo debug enquanto todos os containers iniciam aqui beleza, vou pegar essa data aqui e vou parar o teste e aí vamos para o main e vamos executar a nossa aplicação enquanto tudo sobe aqui vou abrir aqui o meu Graphic.EL local host 2.8081 Graphic.EL ainda não subiu deixa eu tentar de novo aqui a aplicação que acho que os containers ainda não estavam prontos ainda não estavam prontos o Kafka não iniciou, vamos dar play de novo nele

**[01:47]** Vamos dar play de novo nele. Vamos tentar de novo enquanto o Kafka inicia. Vamos ver se o Kafka inicia mais rápido dessa vez. Stop and rerun. Beleza, show de bola, agora iniciou. Então vamos aqui até o nosso GraphQL, a gente, deixa eu colocar, to com a data aqui ainda, felizmente ainda to com a data aqui também, tá ótimo. Vamos fazer uma busca por gênero, voltou vazio, porque não tem. Agora a gente vai criar gêneros, então com o C1, C2 e o ID 123 para a tag.

**[02:35]** Tum, cadastrei. Vou cadastrar já o 456 também com a tag C1 e C3. E o nome dele vai ser o business active true com o delete nulo um cadastramos beleza agora vou comentar isso aqui comentar este e a gente vai buscar tudo E show de bola Show de bola Vamos agora usar Dos filtros aqui Que a gente pode buscar por categorias Eu quero buscar Categoria C1 Vou buscar agora só por C2 Só por C3 Funcionando bonito Então vou passar vazio Aqui agora E vou buscar por Search funcionando bonito então vou passar vazio aqui agora e vou buscar por search é bi beleza tec beleza, search vazio beleza, então tá tudo funcionando bonitamente, é isso galera bora pro próximo

---

← [Implementando o método findAll do gateway de genre](../m17-gateway-de-genre/f334-m17-a09-implementando-o-metodo-findall-do-gateway-de-genre.md) · [Criando o genre rest gateway](../m18-kafka-listener-do-cdc-de-genre/f334-m18-a01-criando-o-genre-rest-gateway.md) →
