---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API de gêneros e testes e2e"
aula: 4
titulo: "Aumentando a cobertura de testes e2e na criação de gêneros"
duracao: "04:54"
status: transcrita
conteudo_id: 8043
video_id: "33bf7516-ab8d-4321-b3d9-3b64d7fd81d4"
temas: []
---

# Aumentando a cobertura de testes e2e na criação de gêneros

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API de gêneros e testes e2e](f338-m14-api-de-generos-e-testes-e2e.md)

← [Api de cadastro de gêneros e testes e2e](../m14-api-de-generos-e-testes-e2e/f338-m14-a03-api-de-cadastro-de-generos-e-testes-e2e.md) · [Api de listagem de gênero e testes e2e](../m14-api-de-generos-e-testes-e2e/f338-m14-a05-api-de-listagem-de-genero-e-testes-e2e.md) →

## Transcrição

**[00:00]** Vamos agora aumentar a cobertura de teste no nosso Create, justamente no nosso Store de New General. Vou duplicar este método aqui, e vamos testar as validações, verificar se realmente está pegando. Test, Validations, Store. Categorias, vou continuar colocando 10 aqui no banco para a gente testar, vou colocar um pouco menos agora. Duas, ok. Colocamos a request do tipo PostGesum, mas aqui no SysDara, se eu sair no espelho aqui, espelho Load, que são os dados que a gente vê no body desta request, eu vou passar dados inválidos.

**[00:45]** Então, por exemplo, eu vou passar agora um name inválido. O name é de preenchimento obrigatório, eu não vou passar ele. Se eu passar ele, ou passo vazio, aí você pode testar vários cenários. Por exemplo, um que eu passo vazio, outro que eu passo com muitos caracteres, outro que eu passo com nenhum caractere. Aí vai variando estes testes. Então temos aqui o nosso payload, estou passando o name vazio, a quantidade mínima é 3, então ele tem que pegar. Inclusive é possível testar até mesmo estas questões, por exemplo, testar a mensagem de validação que retornou. Então aqui a gente tem um process ended. O status code agora é de 422, que é este daqui. E eu posso testar aqui a estrutura também, ou seja, para ver se está retornando um erro.

**[01:31]** Quando eu não passo dados, só dá aqui para ver, está normal. E para testar esta estrutura, eu faço um assert. Deixo a estrutura. Aqui a gente passa um array, ou seja, nesse caso o que ele vai me retornar? Ele me retorna um errors, um message, na realidade é um message. Primeiro. Depois vem o errors. Dentro de erros ele vai pegar um array, e nesse caso aqui ele vai retornar um array com as validações de name. Que é o que a gente fez de inválido aqui. Vamos ver se está retornando nesta estrutura de mensagens aqui.

**[02:21]** Que é o que o fonteinte depois espera. É importante para saber exatamente qual estrutura está retornando. É importante validar não só aqui, mas nos outros também. Por exemplo, aqui neste cdStore, quando realmente cria. Eu quero validar também a estrutura. E que quando persiste, ele me retorna aqui, um data. E neste data a gente vai ter o nome, o exective. Deixa eu ver se ele retorna. Não retorna. O id, o name e o exective, é o que eu preciso. Estou verificando, ele está retornando o id, o name e o exective. Vou fazer este teste aqui. Está passando também. Eu não só posso ver, vou validar esta estrutura aqui também.

**[03:07]** No nosso list all. Alguém está verificando o data, tudo certinho. Mas, aqui eu posso validar isto também. Validar a estrutura que está me retornando. Se retornar um data. Além do data, ele me retorna também um mera. Então, os métodos dados. E neste mera aqui, a gente pode inclusive verificar o que ele retorna. Por exemplo, o sr.total, que é todas as informações que a gente passa aqui. Ele me retorna tudo isto aqui. Eu vou validar se realmente está retornando isto. Porque são informações cruciais depois. Vou fazer a paginação, etc, etc, etc. Vamos ver aqui isto. E isto aqui, na realidade, eu nem preciso verificar.

**[04:02]** Porque a gente já está verificando aqui em cima. Eu preciso verificar mais as informações do mera. Vou fazer este teste também. Passou. Vou dar todos os testes do arquivo. Passou. Vou dar todos os testes do arquivo. Está passando também. Deixa eu ver se tem mais algum que faltou testar a estrutura. Este aqui eu não encontro nada. Está ok. A gente também pode testar esta estrutura lá também, caso você queira. Mas, a gente já testou aqui quando realmente tem dados. É o que eu preciso. E o store, a gente está validando aqui a estrutura que retorna para a gente. Com os dados que acabou de ser persistido. E também a gente testou aqui a estrutura. Esticada. Lembrando também que no caso de validações, a gente pode pegar inclusive translators para as validações, etc. Tudo isso aí é possível você ter um nível maior para validar inclusive a mensagem.

**[04:48]** Caso ela seja extremamente relevante para o teu front-end, caso você esteja utilizando ela. Enfim.

---

← [Api de cadastro de gêneros e testes e2e](../m14-api-de-generos-e-testes-e2e/f338-m14-a03-api-de-cadastro-de-generos-e-testes-e2e.md) · [Api de listagem de gênero e testes e2e](../m14-api-de-generos-e-testes-e2e/f338-m14-a05-api-de-listagem-de-genero-e-testes-e2e.md) →
