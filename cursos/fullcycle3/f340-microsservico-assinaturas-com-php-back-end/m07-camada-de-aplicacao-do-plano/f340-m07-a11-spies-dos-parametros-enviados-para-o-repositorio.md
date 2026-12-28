---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação do Plano"
aula: 11
titulo: "Spies dos parâmetros enviados para o repositório"
duracao: "08:08"
status: transcrita
conteudo_id: 12795
video_id: "de8670d1-2043-43aa-b58d-bc835f4e24d3"
temas: []
---

# Spies dos parâmetros enviados para o repositório

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação do Plano](f340-m07-camada-de-aplicacao-do-plano.md)

← [Criando um stub de pagination interface](../m07-camada-de-aplicacao-do-plano/f340-m07-a10-criando-um-stub-de-pagination-interface.md) · [Fazendo mais validações dos valores retornados pelo dto](../m07-camada-de-aplicacao-do-plano/f340-m07-a12-fazendo-mais-validacoes-dos-valores-retornados.md) →

## Transcrição

**[00:00]** O próximo passo agora é continuar a espisa para verificar se está passando os parâmetros corretos no nosso paginate, porque até então não está passando nenhum parâmetro, não está passando nenhum detune de entrada inclusive. Então o que a gente tem que fazer? Tem que garantir que está passando os valores corretos para o paginate para ele conseguir paginar. O que faz aqui no nosso paginate? A gente pode passar o filter, o order by, o page e o total per page. Então, por hora, eu vou vir aqui e passar a informação por informação, passo aqui o filter. Enquanto o filter passa o teste, depois a gente vai garantir, inclusive com o nosso speech, justamente garantir que está passando o valor correto, o order by, as outras informações são opcionais, vou passar aqui o task, e o que mais que a gente tem?

**[00:54]** A gente tem o nosso parâmetro que é o page, por hora eu passo 1, e por último o nosso total per page que eu vou passar 15, ou seja, eu passei todos os valores exatamente como são. A ideia, por hora, é vir aqui e no nosso paginate que a gente colocou ali, eu faço um if, passando os argumentos, tem o if args, if sem args, tem várias opções aqui, então vou utilizar por hora este aqui, acho que assim dá certo, e a gente passa um array, e nesse array aqui a gente passa os parâmetros e os valores. Então, o que a gente passa dessa forma, os parâmetros, veja que os valores estão errados, mas eu estou garantindo que estão passando eles, vamos ver aqui o nosso teste, paginate teste 10.1.15, ele deu um erro aqui porque deu um match invalid, e a gente está esperando que passe um array, então o que eu posso fazer também aqui, sem erro, eu venho aqui e passo um if, dá certo, assim a gente ainda vai bugar ainda, porque a gente está passando

**[02:39]** o array, tem que passar para outro parâmetro, está quase lá, o que eu passo, primeiramente eu passo o nosso teste, o segundo vai ser a ordem, eu vou deixá-lo como task, o próximo vai ser o page, e por último o 15, que é o top-up per page, aqui eu removo tudo isso, eu venho aqui, ele vai passar, não quer dizer que passe de forma correta, vamos ver se passou, passou, porque eu estou passando os parâmetros conforme eu estou mandando, mas, entra o grande ponto agora, veja que a gente passou os valores aqui, é um filter qualquer, mas de onde vem esse filter? Tem que ter um detrol de entrada aqui, da mesma forma que nesse outro a gente tem um detrol de entrada, aqui a gente tem um inputPlanDetrol, a gente tem esse cara aqui, eu preciso de um outro detrol agora, para pegar esses valores a partir dele, e por isso a gente conseguiu garantir no teste essa dinâmica certinha, então eu vou vir nesse detrol aqui, vou dar um ctrl shift s, ou comand shift s, vou chamar de inputPlanDetrol, beleza, e aqui eu vou receber todos os parâmetros, quais são os parâmetros?

**[03:48]** A gente vai ter o nosso filter, o valor de full de vazio, vamos ter também um function, vou colocar o próximo aqui, só para a gente seguir certinho, orderBy, vou copiar aqui, a gente já passou o filter, vamos ter aqui o nosso orderBy, vamos ter agora o nosso page, e vamos ter o total per page, maravilha, pronto, o detrol está criado, o que a gente pode fazer aqui agora? Vem aqui no nosso teste, sempre no teste para forçar as coisas, então aqui no teste nosso useCase, eu vou falar que precisa ter um parâmetro chamado, por exemplo, input, que vai receber o nosso detrol, então eu vou criar esse detrol aqui, aqui acima, porque eu vou precisar dele, vou colocar aqui de inputPlanDetrol, recebe new, o nosso detrol a gente acabou de criar, inputPlanDetrol, deixei o nome dele errado, inputPlanDetrol, que é o mesmo nome do arquivo, recebe new, inputPlanDetrol, beleza, vou deixar ele auto-completar para mim, vou passar o filter teste, próximo parâmetro, orderBy, page, e per page, vou passar valores para a gente aqui, só para a gente validar, vou passar page2, total per page 10, eu quero

**[05:28]** que tenha um erro, meu filtro vai ser, filter, lá, lá, beleza, então o nosso detrol está recebendo, eu venho aqui, e forço, que no nosso metaseq tem que receber esse detrol, já dá um erro aqui, porque não está recebendo o nosso detrol, vou implementar, então eu venho aqui, e declaro o nosso parâmetro chamado input, que vai ser do tipo, inputPlanDetrol, que é o nosso input, maravilha, já não está dando erro mais, se eu rodo esse aqui, ainda vai passar, porque eu não estou validando exatamente o que está passando, perceba que os valores estão passando, porque eu não estou pegando isso aqui do nosso input, então agora eu vou vir aqui, e fazer um match, do que vocês vêm retornar, vou falar que esse cara que tem que retornar, o primeiro parâmetro, que eu vou passar, é justamente o nosso filter, o segundo é a order, o terceiro é a page, e o quarto é o total per page, veja que já vai dar um erro, e tem que dar eu mesmo, já deu um erro, porque já deu a inconsistência dos parâmetros, esse sinal que não pegou do nosso detrol, então para corrigir isso, eu venho aqui no nosso input, e pego o valor correto, eu passo o input, filter, o próximo

**[07:12]** eu passo o input, pego o nosso, deixa eu ver por que não está jogando aqui, order by, eu pego o nosso input page, e aqui eu pego o nosso input per page, vou chamar de total per page, tá vendo, então agora sim eu estou passando os valores corretos, e aqui a gente está espiando, ou seja, estou garantindo realmente que está pegando os valores que estão no detrol, se tiver qualquer inconsistência entre um e o outro, já vai dar problema. Olha aqui o teste novo, tem que passar, e passou, porque agora eu garanti que realmente passou os valores corretos, legal que se eu mudar qualquer coisa aqui nesse detrol, vai continuar sempre passando, e assim tem que ser, tá vendo, está passando, exatamente como precisa ser, é isso aí, e bora continuar.

---

← [Criando um stub de pagination interface](../m07-camada-de-aplicacao-do-plano/f340-m07-a10-criando-um-stub-de-pagination-interface.md) · [Fazendo mais validações dos valores retornados pelo dto](../m07-camada-de-aplicacao-do-plano/f340-m07-a12-fazendo-mais-validacoes-dos-valores-retornados.md) →
