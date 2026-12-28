---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Teste E2E"
aula: 4
titulo: "Testes e2e api de listar categorias"
duracao: "05:39"
status: transcrita
conteudo_id: 11405
video_id: "3242f70f-0e67-4393-a04d-5bb814889378"
temas: []
---

# Testes e2e api de listar categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Teste E2E](f339-m13-teste-e2e.md)

← [Configurar o pestphp no laravel para testes e2e](../m13-teste-e2e/f339-m13-a03-configurar-o-pestphp-no-laravel-para-testes-e2e.md) · [Testes e2e api de listar única categoria](../m13-teste-e2e/f339-m13-a05-testes-e2e-api-de-listar-unica-categoria.md) →

## Transcrição

**[00:00]** onde eu vamos começar a fazer o nosso teste de end-to-end da nossa API de categorias, vou começar pela que lista todas as categorias então vamos lá, para isso daqui, vou abrir aqui meu terminal e eu vou gerar pelo próprio artisan, obviamente podia gerar manualmente essa classe, vamos fazer, vou dar um PHP artisan, make dois.teste, aqui eu passo no nosso teste, eu vou marcar até agora API, teste, nunca esqueço fixo teste, aqui eu passo menos menos teste, para indicar que a gente vai utilizar a suite de teste teste, porque ele cria esse arquivo de acordo com o que o teste espera, basicamente isso, aí aqui, meu terminal não me permite, mas eu vou deixar ele em um namespace chamado API, chamado categoria API, teste, menos menos teste, beleza, aqui dentro de testes, feature, API, categoria, API, teste, posso abrir aqui e tá aí, beleza, então nesse primeiro exemplo que a gente vai fazer aqui, eu vou bater naquele nosso endpoint, vou utilizar um getJSON, correção do tipo get, para dentro de categorias, aí a gente pega o response, e aqui eu vou verificar o status, por enquanto é 200, então a gente deve estar retornando com ok, vamos rodar esse teste aqui, ó, tá passando, maravilha, de primeira já tá passando, a gente já tem alguma coisa interessante aqui, se você quiser ver os detalhes desse response, pode usar aqui um response dump, ele te mostra exatamente o que retornou, e com isso a gente consegue fazer um teste de forma mais precisa, por exemplo, posso verificar aqui a estrutura, posso verificar a quantidade de registros,

**[01:42]** como essa nossa API é apenas a leitura, e a gente tem uma quantidade fixa de registros, que a gente sobe a parte daquele dump, ou seja, a partir desse dump aqui, esse aqui, a gente vai ter 10 registros, então fica mais fácil a gente verificar, inclusive, se está retornando a quantidade de registros que realmente tem, obviamente, se esse dump aqui tivesse um milhão de registros, mil registros, funcionaria também, então com base nessa informação, a gente consegue fazer nossas seções, que é o que eu quero chegar aqui, o grande ponto. Primeira coisa, vou verificar se o status está 200 ou ok, duplicar aqui para baixo, eu poderia, obviamente, fazer aqui em linha, assim, dá certo também, aí fica a gosto mesmo, aí aqui eu vou fazer agora um assert, JSON count, nesse JSON count eu vou passar dentro de data, se olhar aqui, retorna dentro de data, um array com os registros, então vou falar que dentro de data tem que ter um total de 10 registros, vamos ver se vai passar, vamos usar uma 1, já falhou, aqui a gente espera 10, vamos ver aqui, o argumento precisa de um tipo int e receber um string, assert JSON count, é o contrário aqui, primeira quantidade, e depois, dentro do que? Então dentro de data tem que ter um total de 10 registros, ou seja, um array com 10 índices, bota aqui de novo, passou, inclusive tem nosso

**[03:24]** dump aqui, e o próximo passo agora, eu vou verificar essa estrutura, então vou verificar que tem que ter, ou seja, a estrutura tem que ser um data, dentro dele tem que ser um array, e vou verificar que os itens desse array tem que ter um id, um name, uma description, um executive e um create data, ou seja, vou verificar a estrutura retornada, vou duplicar aqui, e aqui eu vou fazer assim, assert JSON estrutura, e qual que é a estrutura? Então a gente tem um array, ou seja, aqui eu passo as informações, tem que ter um data, dentro deste data, a gente vai ter vários registros, então eu passo um asterisco, para representar com os índices, e para verificar cada índice, ou seja, cada itemzinho, eu passo a estrutura que eu quero, tem que ter um id, tem que ter um name, tem que ter uma description, executive, deixa eu ver o que mais tem, executive e um create data, vamos ver se está retornando a estrutura certinha, então se eu dou um alt j, veja que rodou certinho, então está passando, perfeito, posso remover este nosso dump, então com isso a gente tem aqui todas as nossas sessões, obviamente podia, como eu disse, fazer assim, alt j aqui,

**[05:15]** está passando bonitinho o nosso teste, então beleza, isso que a gente precisa é que com isso a gente consiga usar o nosso teste int, deixa eu dar uma explicação melhor, a gente está listando todas as categorias e verificando obviamente a estrutura, então é isso aí e bora para o nosso próximo teste.

---

← [Configurar o pestphp no laravel para testes e2e](../m13-teste-e2e/f339-m13-a03-configurar-o-pestphp-no-laravel-para-testes-e2e.md) · [Testes e2e api de listar única categoria](../m13-teste-e2e/f339-m13-a05-testes-e2e-api-de-listar-unica-categoria.md) →
