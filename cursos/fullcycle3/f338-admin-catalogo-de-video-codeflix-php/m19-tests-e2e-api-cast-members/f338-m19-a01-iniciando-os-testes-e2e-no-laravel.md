---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Tests e2e Api cast members"
aula: 1
titulo: "Iniciando os testes e2e no laravel"
duracao: "07:44"
status: transcrita
conteudo_id: 8154
video_id: "77521340-70c5-4ef3-a999-d4833553b7ae"
temas: []
---

# Iniciando os testes e2e no laravel

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Tests e2e Api cast members](f338-m19-tests-e2e-api-cast-members.md)

← [Criando-a-api-de-cast-members-no-laravel](../m18-api-de-cast-members/f338-m18-a04-criando-a-api-de-cast-members-no-laravel.md) · [Testes e2e com filtro](../m19-tests-e2e-api-cast-members/f338-m19-a02-testes-e2e-com-filtro.md) →

## Transcrição

**[00:00]** E agora, neste módulo, a gente vai criar os testes mais legais, na minha opinião, que é justamente os testes de end-to-end. Então, para isso, vamos criar aqui o nosso primeiro teste end-to-end de CastMember. Vamos lá. Primeira coisa, vou vir aqui, ctrl-j para abrir o terminal, criar a nossa classe de teste. PHP. A gente vai deixar os nossos testes de end-to-end de feature, API, checksum test de API, o nome do que a gente vai testar, no caso, CastMember, com o sufixo test, api-test.

**[00:47]** Criamos, beleza? E vamos trabalhar neste teste daqui. Primeira coisa, eu vou definir aqui um atributo, private mesmo, sendo o endpoint. O endpoint a gente vai testar neste teste daqui, que é justamente o endpoint que a gente criou no módulo passado, para a nossa API de CastMember, que é api-cast-members, perfeito. Este é o nosso endpoint. Primeiramente, a gente vai testar aqui o catch all CastMembers, lembra-se de colocar CastMembers, já que é um testamento de CastMembers, só que eu vou pegar todos, primeiramente eu vou testar quando não temos registros no banco.

**[01:36]** É sempre importante fazer estes testes, porque, às vezes, quando tem registros, tem um comportamento e quando não tem registros, tem outro comportamento. Então, o que a gente faz primeiramente? Vou bater neste endpoint, var api-cast-members, só que eu vou fazer um getJSON, justamente para aquecer, etc, etc, etc, então a request tem que ser 200, ou seja, o status code tem que ser 200, mas eu vou utilizar a class request, essa de response, na verdade, que está neste namespace aqui, porque com ela eu não fico passando o status code, fica mais fácil simplesmente aproveitar aqui estas condições que tem lá, que depois eu criei e vou mudar para em novo.

**[02:24]** Beleza, temos o nosso primeiro teste, vou rodar, e passou, maravilha! Agora vou fazer um segundo teste, onde nós teremos os dados, então agora eu vou criar registros aqui, então, o que eu vou fazer? Eu até posso verificar se a quantidade de dados que retornou também está vazia, acho interessante fazer o teste, deixa eu só completar aqui, fazer mais uma inserção, vamos nos response, acerto, JSON count, a quantidade que eu espero que seja 0, naqui DEIRA, porque se não retorna DEIRA, e dentro do DEIRA tem um array com todos os registros, no caso todos os cache-members, claro, de novo, maravilha, passou, bastante testes aqui.

**[03:19]** Agora no nosso getAll, eu vou criar pelo menos uns 50 cache-members, eu tenho que passar a quantidade que eu quero criar, que vai ser 50, beleza, agora no nosso DEIRA, a quantidade que eu quero criar tem que ser 15, porque a gente está paginando, mesmo obtendo 50, tem que ser 15, passou também, e o que mais que eu posso testar? Eu posso testar a estrutura, a estrutura daquele mera, para ver se está retornando todos os dados que a gente precisa, aqui no caso temos o total, total page, todas aquelas informações, aqui eu passo no response, passo aqui, JSON e estrutura, esse aqui, então aqui eu passo um array com a estrutura que eu espero que ele retorne, eu quero verificar se dentro do mera, ou meta, como você quiser dizer, nós temos o que?

**[04:34]** sobre o meu cache-member controller, eu quero verificar se está retornando exatamente essa estrutura aqui, todas as informações que eu preciso depois no front-end, no caso eu estou participando apenas da estrutura, eu podia verificar se está retornando o total ou a quantidade que eu quero, todas essas informações a gente consegue validar também, embora a gente já fez esse tipo de validação em outros lugares, então eu espero que tenha um mera e dentro do mera tenha essa estrutura, o total como a gente fez, o response-page, part-page, part-page, o to e o from, inclusive no formato que eu estou definindo aqui, podo e passou, maravilha, e eu vou fazer mais um teste aqui que é justamente para testar a paginação, por exemplo, page 2, como é que teste, na verdade, teste pagination, e esse daqui, page 2, vou testar agora na page 2, então para passar na page 2, como uma request do Tiroguete, eu vou passar aqui no nosso endpoint, page 2, eu vou deixar com 20 para ter uma quantidade quebrada, porque na primeira página a gente vai ter 15, conforme o teste lá de cima tem 15, e no segundo eu vou ter só 5, o resto que sobrou, aqui tem que ser 5, não preciso verificar a estrutura, já que eu verifiquei ali em cima, no outro teste, vamos rodar isso aqui para ver, passou também, maravilha, então se eu quiser testar outras coisas, ainda dá tempo de falar ainda, se eu quiser testar, por exemplo, o total

**[06:20]** que está retornando, se eu quiser testar, vamos testar o total, se eu for fazer um response, vou passar, na verdade eu faço um assertEquals, nem um response, só faço um this, assertEquals, então vou verificar a quantidade esperada que tem aqui, então no caso eu quero verificar o total, o total tem que bater com isso daqui, então como que eu pego o total da nossa response, então eu pego aqui a response, que é a request que a gente fez, dentro de response a gente tem o mera, e dentro do mera nós temos o total, e eu sei que isso aqui não vai dar erro, porque a gente até fez a validação, tirou da estrutura, o total tem que bater 20, vamos rodar esse teste aqui, passou, maravilha, o que mais eu posso verificar, posso verificar várias coisas, como por exemplo, eu sei que tem 5 nessa página aqui, posso verificar, a página atual, quero ver se realmente estou na página 2, a página atual a gente tem nesse current page, aqui, se eu realmente estou na página 2, roda aqui, maravilha, passou pelos nossos testes, e o nosso teste end-to-end, para listagem, compaginação, a completura está bem feitinha.

---

← [Criando-a-api-de-cast-members-no-laravel](../m18-api-de-cast-members/f338-m18-a04-criando-a-api-de-cast-members-no-laravel.md) · [Testes e2e com filtro](../m19-tests-e2e-api-cast-members/f338-m19-a02-testes-e2e-com-filtro.md) →
