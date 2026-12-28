---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Kafka listener do cdc de video"
aula: 4
titulo: "Testes de regressão do kafka listener de video parte 3 validação final"
duracao: "06:12"
status: transcrita
conteudo_id: 12686
video_id: "1dec1b5b-f295-46ec-9452-916abfdf04b8"
temas: []
---

# Testes de regressão do kafka listener de video parte 3 validação final

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Kafka listener do cdc de video](f334-m23-kafka-listener-do-cdc-de-video.md)

← [Testes de regressão do kafka listener de video parte 1 correção do get de video](../m23-kafka-listener-do-cdc-de-video/f334-m23-a03-testes-de-regressao-do-kafka-listener-de-video.md) · [Revisando o workflow de CI/CD](../m24-ci-cd-configuration/f334-m24-a01-revisando-o-workflow-de-ci-cd.md) →

## Transcrição

**[00:00]** Olá pessoal tudo bem? Sejam todos muito bem vindos a mais uma aula. Bom, fizemos todas as correções, agora a gente tomara que dê certo. Então para isso agora vou subir de novo aqui toda a minha stack. A maioria já está rodando, então ele vai executar a sua aula Elasticsearch e agora já dá pra executar minha aplicação, e a gente fazer todos os paranauês, inclusive a gente consegue verificar se o Elasticsearch já está de pé aqui através do HealthCheck, e ele está de pé, beleza. Então eu vou subir a aplicação aqui, não vou nem rodar com debug, agora vai, não vai nem precisar debugar mais.

**[00:47]** Rodando a aplicaçãozinha aqui, esperar o rebalance do Kafka, beleza. Deixa eu ver como é que a gente está lá no banco de dados, e vamos excluir tudo, vamos fazer o seguinte. tudo o seguinte é de novo todos os nossos do gênero deixa aí agora deixa aí o cast member, ó. Cadê? Cast member delete. Deleta esse. Ah, tem que refrescar aqui o meu key cloak. Deleta o cast member, deletado. Deleta o cast member aqui.

**[01:35]** Deletado. Ah, o cast member tá em uso, né? E esse cast member tá em uso. Então por isso que ele não foi deletado. Se a gente for lá no carinha aqui, ó., cadê, opa, abriu o lugar errado, é aqui. Buscar, temos id do vídeo, id do vídeo, tum, beleza, apagou o vídeo, agora eu vou no cast member, deletar, beleza, apagou o cast member, agora eu vou nos gêneros, gênero, cadê, delete de gênero ó, delete do gêneros. Gênero.

**[02:25]** Cadê? Delete de gênero. Delete do gênero 1. Delete do gênero 2. E agora sim, os deletes de categoria. Deletado o primeiro. categoria ele está no primeiro deletado no segundo então se a gente tentar buscar aqui não temos mais nada tudo limpinho vamos lá cadastrar de novo então vamos começar criando cast member vou criar aqui o gabriel e um já está criado e vou criar o Wesley e já está criado beleza então criamos o Gabriel criamos o Wesley, criar categoria lives, criado e vou criar categoria qual é a categoria que a gente tem aqui aulas criado beleza gêneros vou criar o java apontando para a categoria de aulas cadastrado e vou criar o gol em apontando pra lives um cadastrado e refletido aqui, hein?

**[03:46]** Show de bola. Funciona muito rápido. A parada é top demais. Agora a gente vai criar o vídeo. Então, ó, vou criar um vídeo chamado goleng 1.22, com uma descrição, uma base de lançamento, uma imagem que eu tinha local aqui e apontando pra categoria, ó, cadê? a categoria de lives e aqui embaixo cast member vou apontar para o Wesley e os gêneros goleng, esse gênero inventado que a gente criou e vou mandar criar. Se a gente for fazer uma busca por ele, a gente não vai encontrar. Por que a gente não vai encontrar? Exatamente, porque a gente falou que ele só vai ser marcado como Published se, se a gente for lá no Save Video Use Case, ele só vai ser marcado como Published, aqui no If Video, está vendo? Cadê, cadê, cadê?

**[04:51]** Aqui no construtor do vídeo, ele só é marcado como Published se tiver essas informações preenchidas. Então, para isso, a gente vai lá no vídeo, eu vou copiar o Encoder do path aqui pra cá e aí agora ele vai ter encodado e aí beleza então agora ele já está encodado só que como a gente fez na mão eu vou sensibilizar manualmente aqui também para dois então o pará no espectro do caos até ficar não existe hoje e as bebês ora sim mudei para dois se a gente for lá no nosso blog ele já vai ter refrescado se a gente for lá no nosso querem a gente já tem aqui para buscar bonito o nosso vídeo né, duration de 2 e é isso pessoal fizemos por que teste massa em que projeto massa né muito completo muito legal você vê como funciona muito rápido o cdc replicação e é isso né no mundo corporativo tudo funciona muito muito rápido assim mesmo então espero que tenham gostado vejo vocês na próxima

---

← [Testes de regressão do kafka listener de video parte 1 correção do get de video](../m23-kafka-listener-do-cdc-de-video/f334-m23-a03-testes-de-regressao-do-kafka-listener-de-video.md) · [Revisando o workflow de CI/CD](../m24-ci-cd-configuration/f334-m24-a01-revisando-o-workflow-de-ci-cd.md) →
