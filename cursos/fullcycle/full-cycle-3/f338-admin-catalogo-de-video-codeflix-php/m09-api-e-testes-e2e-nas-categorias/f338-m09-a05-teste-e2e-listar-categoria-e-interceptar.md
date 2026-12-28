---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "API e testes e2e nas categorias"
aula: 5
titulo: "Teste e2e listar categoria e interceptar exceptions do domínio"
duracao: "13:02"
status: parcial
conteudo_id: 7857
video_id: "eb6ca8f5-3509-4bf5-8329-4d05417cb589"
temas: []
---

# Teste e2e listar categoria e interceptar exceptions do domínio

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [API e testes e2e nas categorias](f338-m09-api-e-testes-e2e-nas-categorias.md)

← [Teste e2e listar categorias](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a04-teste-e2e-listar-categorias.md) · [Teste e2e listar categoria existente](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a06-teste-e2e-listar-categoria-existente.md) →

## Transcrição

> A legenda da plataforma termina em 10:49 de 13:02. O restante está pendente.

**[00:00]** Continuando nossos testes, agora o que nós vamos fazer? A gente vai utilizar uma única categoria e vamos corrigir um bugzinho que nós temos no nosso projeto. A gente não interceptou o nosso erro de 404, quando não encontra uma categoria. Então vamos fazer aqui o nosso teste para pegar todos os casos possíveis. Então vamos no nosso teste IndieToEnt, que é o nosso categor APITest. Vamos criar um novo teste. List categor not found. Então eu vou tentar listar uma categoria que não existe, então não vou persistir nenhuma categoria no banco neste método aqui.

**[00:46]** E já vou bater direto no nosso Endpoint. Faço um this get JSON, já com verbo HTTP GET. Faço o nosso Endpoint. Estou chamando de Endpoint, mas é chamado de Resource. Acho que vale mais sentido, mas vale a ideia. E neste caso daqui, eu tenho que passar o ID da categoria, mas como eu disse, eu vou passar um ID fake. Enfim, então estou passando um ID que não existe. Logo, este Response aqui tem que ser do tipo 404, o status code.

**[01:34]** Então aqui eu faço um Response, vou pegar este return. Vou colocar um dump. É importante este dump para a gente saber onde a gente está e tudo mais. Lembrando que tem vários tipos de dumps aqui. Temos o de próprio Readers, o próprio Sessões. Não é o caso, mas este Readers aqui, em algum momento ou outro, pode ser interessante para você. E aqui a gente pega o nosso Response. E qual tem que ser o status code? Vamos lá, assert status code. Tem que ser um 404, ou 204. Também eu posso utilizar aqui o nosso Response para padronizar também estes validações.

**[02:22]** Então o Response tem que ser do tipo NoContent. Cadê o HTTP NoContent? HTTP NoContent. Ou 204. Certo? Vou colocar aqui o nosso response. Estou dando erro. Não estou tampando o erro. Corri. Então isto aqui não vai funcionar porque a gente vai ter um erro de 500. Está esperando um erro de 204, mas aqui não é 204. Aqui é 404. HTTP Not Found. E este aqui é o nosso 404. Então espero isso.

**[03:07]** Certo? Então, o que eu vou fazer aqui agora? Em um bug. Opa, no testes. Deixa eu dar um Ctrl J. Faltou o prefixo aqui. Teste. Ctrl Alt R de novo. E está aqui. Veja que não aconteceu exatamente como eu esperava. Por que? Não temos o nosso erro de 404, mas sim um erro de 500. Ou seja, a gente está esperando um status code 404, mas recebeu um erro de 500. Está errado o nosso projeto? Não, eu selecionei a seta incertinha. Se a gente abrir o nosso repositor. O nosso categoria locante repositor.

**[03:53]** Veja que quando ele não encontra a categoria, que é o que a gente está passando aqui. Ele está estando nesse exception. Not Found Exception. E está lá no domínio da nossa aplicação. Isto aqui está certinho, tem que ser assim mesmo. Mas qual que é o ponto que a gente tem agora? Ele está no erro de 500 por default. Então o que eu tenho que fazer? Eu vou interceptar este erro aqui no nosso Kernel. Outros termos que trabalham com Kernel. É justamente o NAND App. Exceptions. Nosso handler. Então eu vou interceptar aquele erro específico. E quando chegar aquele erro. Eu não vou instalar um erro do tipo 500. Eu vou instalar um erro do tipo, no caso, 404. Então aqui eu vou interceptar esses erros. Para tratar de um tipo específico. Como por exemplo, este outro erro aqui. Cadê ele? Cadê ele? Cadê ele?

**[04:38]** A gente tem dois erros. Quando eu instalar ele, eu instalo com 404. Este aqui, por exemplo, que é a validação do domínio. Eu posso tratar com o erro 500. Este aqui em específico eu posso. Por quê? Porque o nosso endpoint da API. Ele já tem validação que retorna por default 1422. Por exemplo, se eu passo uma categoria com um nome que não existe. Ou seja, passo um nome vazio. Lá no nosso endpoint. Por si só, a gente já tem as validações para isso. Então, eu não preciso. Até posso tratar ele, mas não tem necessidade. E eu poderia jogar no 1422? Poderia. Mas, por exemplo, se eu mandei alguma coisa para o meu domínio. E por algum motivo eu não validei isso lá. Quando eu recebesse os dados. Então sim, é um erro 500.

**[05:23]** Entendeu a diferença? Então, eu tenho que tratar este aqui. Esse notifalm exception. Então, eu vou vir aqui no nosso. Dentro de App. Exceptions, Handler. E aqui a gente vai interceptar estes caras. Aqui tem tudo o que eu não quero reportar. Não é o caso. Aqui tem o que não é para armazenar. E aqui a gente vai tratar isto então. Eu posso tratar este erro aqui. Direto no nosso registro. Ou eu posso reescrever um método. Vou lembrar o nome aqui. Talvez você vai fazer uma vez só na sua vida. Ou seja, uma vez só no seu projeto. E pronto, acabou. Handler, este cara daqui. Perfeito.

**[06:09]** Então aqui eu valido qual que foi a exception gerada. Ou seja, através do nosso variable. Que é a exception que eu recebo. E eu faço o que eu quero que tu dê. E aqui tem todos os dados desta request. Então, o que a gente faz? Se esta exception que estourou. Ela é. Como é que diz exception? O som aí fica muito vago. Eu li o livro que encode e sabe. O livro com o nome de E está bem vago. InstanceOf. De NotFoundException. Que está lá no nosso domínio. Ele se importou aqui certinho. Importou. Lá no domínio da nossa aplicação, nosso NotFoundException.

**[06:55]** Então, se estourar este cara daqui. O que a gente vai fazer? Eu posto aqui um return. Response. JSON. E neste response JSON. Eu posso passar uma mensagem de erro. Qual que é a mensagem? Basta simplesmente pegar aqui do nosso exception. Como que a gente pega um erro de mensagem? Ou seja, o erro de exception. Como que eu pego o código? GetCode. E o código por default. Se eu pegar o próprio código aqui. GetCode. Vai ser um código 500, não o que eu quero. No caso, eu quero um 404. Então, eu posso pegar o nosso response. Como a gente fez até então. O response está no namespace. E aqui eu mando um HTTP.

**[07:43]** NotFound. Perfeito. Vou fazer o mesmo aqui. Para esta outra exception. Só para a gente seguir o session. Esta que eu precisaria. Para a exception dela? Não, mas eu vou interceptar aqui. Caso um dia eu tenha que dar alguma coisa. Enfim, só para a gente seguir esta linha. Como eu não vou aplicar esta linha aqui. Eu vou chamar. Vou escrever um outro método. Write. ShowError. E o que a gente pode receber aqui? Posso receber a mensagem. Response. Message. E eu vou criar também.

**[08:33]** Um statusCode. Vou reescrever também. O segundo parâmetro que vai ser um inteiro. Status. Uma de statusCode. Perfeito. Retorno. O retorno é do tipo void. Não tem retorno. Perfeito. Agora aqui a gente vai escrever um indices. ShowError. Faça a mensagem. Então eu pego a nossa exception. GetMessage. E faço a nossa code. Aqui no caso é um response.

**[09:23]** HTTP not found. HTTP not found. Isto. Maravilha. E agora fica mais fácil a gente repartilhar os outros. Um inclusivo aqui. Posso deixar mais em shoot. Este exemplo. E vou interceptar outras coisas. Por exemplo. Vou interceptar aqui o nosso. Cadê o outro erro? Int Validation Accepted. Vou interceptar este cara. Quando o erro for do tipo Int Validation Accepted.

**[10:09]** Vou pegar a mensagem de erro. E aqui eu vou deixar isto para um erro 500 mesmo. HTTP Int Validation Accepted. Vou pegar aqui qual que é o erro 500 mesmo. O F Internal Server Error. Perfeito. Agora vai se tornar um erro 500 mesmo. Se eu tivesse tomado 422, podia. Mas não faz sentido. Já que é um erro de validação, mas é um erro de dados que eu passei errado para o meu domínio. Vamos ver porque está errado aqui. .

---

← [Teste e2e listar categorias](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a04-teste-e2e-listar-categorias.md) · [Teste e2e listar categoria existente](../m09-api-e-testes-e2e-nas-categorias/f338-m09-a06-teste-e2e-listar-categoria-existente.md) →
