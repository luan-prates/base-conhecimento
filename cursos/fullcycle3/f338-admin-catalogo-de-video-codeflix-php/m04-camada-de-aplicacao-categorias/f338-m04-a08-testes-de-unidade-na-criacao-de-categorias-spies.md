---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Camada de aplicação categorias"
aula: 8
titulo: "Testes de unidade na criação de categorias spies"
duracao: "05:04"
status: transcrita
conteudo_id: 7522
video_id: "4621863f-b9c6-41da-9d23-884f2e7d0b63"
temas: []
---

# Testes de unidade na criação de categorias spies

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Camada de aplicação categorias](f338-m04-camada-de-aplicacao-categorias.md)

← [Corrigir e finalizar testes do usecase de criação de categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a07-corrigir-e-finalizar-testes-do-usecase-de-criacao.md) · [Criar testes usecase listagem de categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a09-criar-testes-usecase-listagem-de-categoria.md) →

## Transcrição

**[00:00]** Ok, nossos testes estão passando aí com sucesso, nosso teste do UseCase de criação, teste de unidade, está tudo ok, os nossos mocs, mas agora a gente tem mais uma verificaçãozinha pra fazer. Então, primeiro teste é só pra mostrar exatamente o que a gente tem que fazer de verificação. Nosso teste está dentro de Testes, Unit, UseCase, Category, CreateCategory, esse erro aqui é simplesmente do Terracença, o grande ponto aqui agora é o seguinte, a gente está fazendo aqui a chamada, ou seja, a gente criou o nosso New Category UseCase, passou aqui para o nosso metadata de utility lá, deixa eu abri-lo aqui do lado pra gente ver a implementação dele, pressionando CTRL aqui, então a gente passou aqui o DQ que ele espera, e validamos se está retornando um DQ de Output, valificamos os valores, ou seja, a gente validou o Name, a Description, você podia validar o IG também, Executivo, enfim, então está ok, mas como que eu garanto que ele realmente está chamando lá do repositório o método Insert, ou seja, esse Insert aqui, eu posso validar inclusive se está passando a categoria correta, ou seja, eu estou validando o comportamento dentro do nosso método Execute, porque lá como o nosso repositório vai ter vários métodos, então eu tenho que garantir que ele não está, por exemplo, chamando o método FindAll, o Paginate ou o Update, então a gente consegue no teste amarrar e garantir que ele vai chamar o método correto, é exatamente o que a gente vai fazer agora.

**[01:35]** Então eu posso fazer isso em outro método, aqui abaixo, para ele não ficar tão grande, mas como aí eu terei que marcar muita coisa de novo, repetir código aqui, ou então jogar um arquivo para um construtor, o que a gente pode fazer? Eu vou fazer isso aqui embaixo mesmo, vou fazer aqui, e vamos agora monitorar o comportamento para verificar, qual que é a ideia, a gente vai verificar se ele realmente chamou o nosso método Insert lá do repositório, vamos lá, agora a gente tem que criar um mock do nosso repositório, esse repositório aqui, mas não vai ser necessariamente um mock, deixa eu só copiar aqui, agora na realidade eu não vou criar um mock, eu vou fazer aqui uns bytes, ou seja, eu vou espiar esse cara daqui, qual que é a ideia?

**[02:38]** A gente já criou nele aqui o método Insert, eu vou verificar se realmente, quando o nosso carinha aqui, ele está fazendo a chamada nesse nosso mock que a gente criou aqui, nosso Spy, vou verificar se ele realmente chamou o nosso Insert, que a gente criou aqui o método Insert também. Ele também retorna a nossa entity, tranquilo. Então aqui, agora eu copio essa parte, ou seja, eu crio o objeto aqui de novo, vou chamar de, por exemplo, Spy, para tomar uma esclerente, estou espiando para ver se chamou esse cara, então agora eu não passo o nosso repositório, eu vou passar o nosso Spy, para verificar se realmente foi a chamada dele, aqui está tudo certo, nosso mock destinou, a implementação continua ok, e agora eu faço a verdadeira verificação, então eu pego aqui o nosso Spy, eu vou verificar se realmente esse método aqui em cima chamou nele o nosso Insert, estou garantindo que ele realmente está chamando o método lá do nosso repositório, o método é, então, save, e aqui eu verifico se chamou o método Insert, perfeito, se não chamar o método Insert, ele vai gerar um exception aqui para mim, nosso teste não passa, vou rodar de novo, continua passando, porque ele realmente chamou, agora só falta o nosso chamado o método Created do nosso repositório, o Repository, e veja que ele vai gerar um

**[04:21]** exception aqui para mim, veja que gerou nosso exception, e ele fala exatamente porque que gerou o exception e tudo mais, então veja, esse Spy vai garantir a chamada desse item aqui, e quando a gente for implementar, por exemplo, este teste de unidade do repositório, você pode fazer esse Spy para verificar diretamente o model, para ver, por exemplo, se o nosso repositório está chamando o método Created do repositório, do model, e do LREM, veja que você tem mais esse nível de verificações, que é bem importante, vou botar aqui pelo valor correto, passo o teste novo, só para ela terminar verdinha, e perfeito, é isso aí, e até a próxima aula.

---

← [Corrigir e finalizar testes do usecase de criação de categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a07-corrigir-e-finalizar-testes-do-usecase-de-criacao.md) · [Criar testes usecase listagem de categoria](../m04-camada-de-aplicacao-categorias/f338-m04-a09-criar-testes-usecase-listagem-de-categoria.md) →
