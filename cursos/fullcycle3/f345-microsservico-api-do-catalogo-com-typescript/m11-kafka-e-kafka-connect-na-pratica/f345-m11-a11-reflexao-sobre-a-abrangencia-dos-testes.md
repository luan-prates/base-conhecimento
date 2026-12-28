---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com TypeScript ( Back-end )"
modulo: "Kafka e Kafka Connect na prática"
aula: 11
titulo: "Reflexão sobre a abrangência dos testes"
duracao: "07:52"
status: transcrita
conteudo_id: 15064
video_id: "8e31badb-0583-4bae-bb7a-48518284dc36"
temas: []
---

# Reflexão sobre a abrangência dos testes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com TypeScript ( Back-end )](../f345-microsservico-api-do-catalogo-com-typescript.md) › [Kafka e Kafka Connect na prática](f345-m11-kafka-e-kafka-connect-na-pratica.md)

← [Testes de unidade no consumidor de categoria](../m11-kafka-e-kafka-connect-na-pratica/f345-m11-a10-testes-de-unidade-no-consumidor-de-categoria.md) · [Teste de integração do consumidor de categoria - parte 1](../m11-kafka-e-kafka-connect-na-pratica/f345-m11-a12-teste-de-integracao-do-consumidor-de-categoria.md) →

## Transcrição

**[00:00]** Salve, 10! Beleza? Conte na nossa saga aqui, na nossa API do catálogo. Agora eu quero falar sobre os testes de consumer. A partir daqui nós vamos fazer uma discussão bem profunda sobre como que a gente pode testar esse consumidor. Então vamos lá. Até o momento aqui na nossa aplicação a gente tem lá testes na camada de domínio, tem os testes na camada de infra, vou colocar como ênfase aqui o Elasticsearch, e os testes em use cases, e obviamente tem os testes de unidade, tem os testes de integração. Então, unidade, integração.

**[00:51]** Então, vamos concordar que esses testes aqui estão garantindo a funcionalidade do core. Que a gente tem aqui no core. Certo? Tá, então agora vem os testes do consumidor. Então nós temos os testes de unidade, e a gente consegue testar ali a lógica, mas sem a integração. Olhando ali com o Elasticsearch e o consumidor plugado lá no Kafka para que ele possa consumir as mensagens. Então, agora eu tenho que ter algum teste de integração no mínimo, eu tenho que ver se esse consumidor consegue se plugar no Kafka, se ele consegue funcionar.

**[01:37]** Então, num teste de integração, a gente vai ter que ter no mínimo o Kafka. a gente vai ter que ter, no mínimo, o Kafka. Uma vez que esse consumidor esteja plugado, a gente já viu isso lá com o ReptMQ, ele vai receber a mensagem, eu consigo ver se a mensagem está chegando certinha, consigo testar outras coisas envolvendo esse consumidor. Agora, eu recebi essa mensagem, então eu vou poder cadastrar uma categoria, atualizar uma categoria, excluir, fazer toda a sincronização ali. Eu preciso necessariamente do useCase real para poder fazer o teste? Não necessariamente. Eu posso ter aqui um mock do useCase e aí tem várias formas de fazer esse mock eu posso usar o próprio Jest para poder mockar ele de forma inteira eu posso pegar a instância do useCase e colocar repositório em memória e aí o repositório em memória ajuda bastante, mas o ponto é que se eu testei o meu core, eu sei que está funcionando essa é a questão que a gente sabe que está funcionando é meio complicado de falar, porque o teste ele tem a gente tem que sempre falar que ele tem uma garantia mínima, mas se a gente tem pelo menos uma garantia mínima que o El a gente tem, pelo menos, uma garantia mínima que o Elasticsearch está funcionando com os repositórios, os casos de uso estão funcionando.

**[03:10]** E, claro, seria muito importante que a gente tivesse testes aqui que esses use cases estão plugados corretamente no Nest. A gente já falou disso no microserviço anterior. Poderia ter testes ali só para poder avaliar os providers, que a instância do Elasticsearch Client está sendo passada corretamente, também com o índice, etc. A gente já testou isso. Então, está funcionando. Jogar um use case aqui, claro que traria algumas variações, porque a gente está testando junto e poderia surgir questões que não foram cobertas, né? Mas se eu garantir que tudo está funcionando mais, essa parte de providers ali e etc, a princípio eu não precisaria fazer o teste com use case real. Esse é o ponto.

**[04:06]** E essa escolha ela vai do que você quer testar. Não existe um cenário correto. Você não vai encontrar essa resposta em nenhum lugar. Vai do que você quer testar e do que é possível testar, do que é vi testar do que é viável testar porque às vezes você pode ter essas condições de testar na sua máquina mas o ambiente de CI ele é mais limitado e esses testes aqui imagina na hora que você sobe um kafka e um elasticsearch cáfica às vezes você pode estar subindo também o connect para poder testar esquema registry e vamos lembrar que tem o zookeeper também então nós temos quatro dependências aqui os testes podem demorar bastante que não é viável ali para poder fazer a minha pipeline.

**[05:06]** É você que vai escolher isso. Agora, quando eu consigo subir tudo isso e até testar com o Elasticsearch, obviamente eu tenho testes mais abrangentes, mas esses testes têm um custo maior. Então, eu quero deixar isso na sua cabeça. A gente pode levar esse contexto dos testes para situações mais simples. Vamos supor que a gente tenha lá o nosso HTTP com o banco de dados. Enfim, você já testou o domínio e a infraestrutrutura com banco de dados, os seus use cases? Na hora que você está testando o seu HTTP ali, você poderia ter testes mockando a parte dos use cases e focado apenas no HTTP.

**[05:59]** E aí você poderia variar, às vezes, alguns end-to-ends em áreas mais sensíveis. Enfim, tem como a gente fazer de tudo, né? Mas a questão é que muitas vezes a gente sempre fica retestando tudo em níveis mais superiores, às vezes de forma desnecessária. Se a gente fizer bons testes aqui e fizer bons testes aqui também com os mocs, obviamente isso dá um pouco mais de trabalho fazer os mocs, porque você vai ter que simular muito bem os cenários, enfim, muitas vezes pode ser necessário levantar tudo isso aqui porque o mock pode não valer a pena, a gente não consegue cercar determinados cenários e eles são muito valiosos, envolve muito risco, então é melhor eu levantar todas essas containers aqui, agora com testes de containers se torna mais fácil, enfim.

**[07:07]** Então, eu vou deixar isso claro. Então, o que a gente vai fazer aqui na próxima aula? Eu vou mostrar dois cenários de testes que eu acabei criando, a gente vai ter muita discussão em cima disso aqui, eu vou mostrar um cenário mais simples de integração. Um cenário rodando tudo. A gente vai rodar todos esses containers aqui, vai rodar a Elasticsearch e tudo mais. Enfim, aí vão surgir vários insights aqui para você poder criar os seus testes aí. E não só usando o Kafka, mas usando outras coisas também. Porque às vezes você pode não estar usando o Kafka na sua aplicação, mas você tem várias outras dependências, show de bola pessoal, então vamos seguir a nossa saga é isso aí e até a próxima

---

← [Testes de unidade no consumidor de categoria](../m11-kafka-e-kafka-connect-na-pratica/f345-m11-a10-testes-de-unidade-no-consumidor-de-categoria.md) · [Teste de integração do consumidor de categoria - parte 1](../m11-kafka-e-kafka-connect-na-pratica/f345-m11-a12-teste-de-integracao-do-consumidor-de-categoria.md) →
