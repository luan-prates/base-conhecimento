---
tipo: aula
curso: "Analista de Dados"
disciplina: "ETL básico: acessando API de aeroporto com Python e Postman (projeto)"
modulo: "Explorando a API do Aeroporto de Amsterdam: Schiphol"
aula: 4
titulo: "Explorando Documentação e Testando API"
duracao: "07:50"
status: transcrita
conteudo_id: 63786
video_id: "ae8f533e-4076-4f92-8078-12acbe703eb6"
temas: []
---

# Explorando Documentação e Testando API

[Analista de Dados](../../00-analista-de-dados.md) › [ETL básico: acessando API de aeroporto com Python e Postman (projeto)](../da17-etl-basico-acessando-api-de-aeroporto-com.md) › [Explorando a API do Aeroporto de Amsterdam: Schiphol](da17-m01-explorando-a-api-do-aeroporto-de.md)

← [Acesso a API e Identificando APP_ID e APP_KEY](../m01-explorando-a-api-do-aeroporto-de/da17-m01-a03-acesso-a-api-e-identificando-app-id-e-app-key.md) · [Instalação do Postman](../m02-explorando-api-com-postman/da17-m02-a01-instalacao-do-postman.md) →

Material: <https://drive.google.com/file/d/1vdcCv42q-pzq2yWdyehLqfu3ljxE0VYt/view?usp=sharing>

## Transcrição

**[00:00]** Então, bem-vindo novamente ao nosso curso de ATL do aeroporto de Esquipul. Então, primeira coisa, vamos lá para o nosso dashboard. Faça o login e entre nessa tela aqui do dashboard. Vamos direto para a documentação. C Documentation E vamos ver um overview aqui do que seria a documentação. Bom, basicamente você precisa, para acessar a API, você precisa enviar a identidade do seu aplicativo, a chave do seu aplicativo e a versão da API. Então, todo o cabeçalho você vai ter que enviar no AppKey, aquele ApplicationKey que a gente viu na aula passada. E o ResearchVersion, você vai ter que usar o V4 para simbolizar que está na versão 4 da API. Não é 4, é V4 sempre.

**[00:52]** Bom, toda chamada da API vai basear em uma URL base e um Endpoint. Ignore por enquanto esses parâmetros à direita da interrogação. Basicamente o que você precisa é um URL base e um Endpoint. No caso aqui, o Endpoint Flights, ele vai retornar a informação sobre os voos, que a gente vai ver já já. E todo esse esquema de chamadas da API, ele usa um Paginação. Ela retorna 20 resultados por página. Então, se você tiver, sei lá, mil resultados, vai ser um número bem grande de páginas. Então, tem que ter uma maneira de você acessar a próxima página, a próxima página, a próxima página, até que a consulta seja completa. Então, como é que isso é feito? Quando você envia no cabeçalho isso daqui, que é o AcceptApplicationJson, dizendo que você aceita arquivos JSON, o AppID, AppKey, ResearchVersion, que a gente já falou.

**[01:48]** Isso você manda tudo no cabeçalho. Você tem a URL base e o Endpoint. Você manda tudo isso. Depois que você manda tudo isso, você vai receber dados. E além dos dados, você vai receber no cabeçalho um tal de link. Esse link é que vai ter informações sobre a próxima página. Então, ele vai ter separado por vírgulas uma URL e a razão da URL. No caso, a razão dessa URL é Next, que é próximo. Então, essa URL aqui é a URL que você tem que acessar para a próxima página. No caso, a outra URL, a razão dela é Last, que significa que é a última página. Tanto que você olha aqui, tem um tal de page 155, que seria 155 páginas que você ainda tem que acessar.

**[02:33]** Então, quando você começa, você acessou a página, digamos assim, a página 0. Você carregou essa página. No cabeçalho dessa requisição, o que volta, vai aparecer esse link. E vai ter informação de duas coisas, a próxima página e a última. Então, quando você faz esse processo mais de uma vez, você vai perceber que você tem agora uma referência à próxima página e também à página anterior. Olha aqui em Links. Se você fez esse processo mais de uma vez, você tem referência à primeira página, que é First. Você tem referência à Previous, que é a página anterior. Você tem referência à Next, que é a página posterior, a próxima página.

**[03:18]** E ainda tem referência à Last, que é a última página. Então, quando você está no começo, você só tem referência à próxima página e à última. Quando você está no meio, você carregou mais de uma página. Então, você tem acesso à primeira página, à página anterior, à próxima página e à última. E quando você chega na última página, que é esse caso aqui, você só tem acesso à primeira página e à página anterior. Não faz sentido ter a próxima, porque não tem mais páginas para carregar. E não faz sentido a referência para a última página, porque você já carregou a última página. Essa é a última página. Então, é assim que a gente faz esse esquema de paginação. A gente carrega várias páginas. Então, no Python, por exemplo, seria um loop em que você verificaria se em Link, no cabeçalho Link, você teria uma referência para a página Next.

**[04:09]** Enquanto tiver, você está carregando páginas. Então, vamos ver o que é uma chamada direta, o API nos retorna. Então, a gente tem alguns Endpoints aqui. Nós vamos nos concentrar no Endpoint Flights, por enquanto. O Endpoint Flights, eu vou clicar aqui, ele retorna dados sobre o voo. Eu não vou ainda focar em que dados ele retorna. Eu só quero fazer uma chamada e você entender o que é retornado. Então, vamos descer aqui. Primeiro, para fazer a chamada, a gente precisa do App ID. Eu dou o clique duplo e aparece o meu ID da aula passada. E o Key também. E está aqui o Research Version, V4, já está colocado. E eu vou lá embaixo, em Try It Out. Quando eu faço isso, ele dá o comando curl, que é um comando do Linux, referente a uma chamada.

**[04:59]** É mais ou menos o que você faria também no Python. O cabeçalho Accept Application JSON, ele está enviando o Application JSON. O cabeçalho App ID. O cabeçalho App Key. Então, são coisas que a gente vai ter que enviar, como estiver lá no Python, lá na frente. E o cabeçalho Research Version, que é o V4. E está aqui a URL que ele acessou. Esses dados, após a interrogação, não nos interessam por enquanto. O que interessa é a URL base e o Endpoint, que é Flights. O que acontece? A requisição foi feita por essa URL, como você viu. E os dados retornados são todos esses. Request Body é um JSON. Tem todos esses dados, muitos dados.

**[05:44]** E isso aqui é só uma página. É a primeira página que você acessou. A resposta, o código de resposta é 200. Então, a requisição HTTP foi OK. E o cabeçalho retornado é esse daqui. E o que nos interessa mais é esse cara chamado Link. Olha aqui. O Link tem uma URL. E logo depois tem a referência para ela, que é Next. Quer dizer, essa URL aqui, que eu vou tentar destacar, ela é a próxima URL que você tem que carregar para a segunda página. Que ele chama de Página 1. E a referência, a última página, Last, que é a página 231. Então, você tem que carregar da 1 até a 231. Então, são vários dados. Então, o que você percebeu até agora é que para acessar qualquer documento da API, você precisa passar dados no cabeçalho, acessar o URL, é claro.

**[06:37]** Ela vai retornar dados, como o JSON, e também vai retornar informações no cabeçalho. Então, na ida, no cabeçalho na ida, quando você vai pegar os dados, você tem que mandar app.id, app.key e resource.version. Você tem que mandar esses três sempre. E no retorno, junto com o JSON que você recebe, você recebe um cabeçalho que tem um tal de link. Esse link tem informações sobre qual é a próxima página que você vai acessar e quantas páginas você vai acessar. Isso a gente vai ver com mais calma em outra aula quando a gente vai utilizando o Postman, que vai usar com mais cuidado, com mais critério, essa API. Além disso, em estatísticas, você vai observar que tem um pico de uso bem aqui, nesse horário que eu estou gravando.

**[07:26]** Então, aqui está a minha requisição, nesse horário, na aquisição que eu fiz, e apareceu um pico, porque nos horários anteriores eu não estava utilizando a API. Então, você pode olhar ao longo dos dias quando você estiver utilizando a API, essa estatística de uso. Então, até a próxima aula, quando nós vamos falar mais da API e do Postman.

---

← [Acesso a API e Identificando APP_ID e APP_KEY](../m01-explorando-a-api-do-aeroporto-de/da17-m01-a03-acesso-a-api-e-identificando-app-id-e-app-key.md) · [Instalação do Postman](../m02-explorando-api-com-postman/da17-m02-a01-instalacao-do-postman.md) →
