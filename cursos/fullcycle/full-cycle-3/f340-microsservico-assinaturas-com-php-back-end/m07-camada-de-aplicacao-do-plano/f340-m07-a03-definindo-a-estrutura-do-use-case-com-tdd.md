---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Camada de Aplicação do Plano"
aula: 3
titulo: "Definindo a estrutura do use case com TDD"
duracao: "07:54"
status: transcrita
conteudo_id: 12787
video_id: "6be23296-0894-4fc3-9c9c-21de32eb343c"
temas: []
---

# Definindo a estrutura do use case com TDD

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Camada de Aplicação do Plano](f340-m07-camada-de-aplicacao-do-plano.md)

← [TDD criar o caso de uso e teste de recuperar plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a02-tdd-criar-o-caso-de-uso-e-teste-de-recuperar-plano.md) · [Validando retorno do use case com TDD](../m07-camada-de-aplicacao-do-plano/f340-m07-a04-validando-retorno-do-use-case-com-tdd.md) →

## Transcrição

**[00:00]** Continuando, agora o que a gente vai fazer? Olha só que legal, a gente já definiu aqui o nosso stub, nossa classe anônima, para definir exatamente como tem que ter as propriedades no construtor do nosso use case, depois a gente vai refatorar isso obviamente, vai trabalhar com o mock, mas agora o que a gente pode fazer? Pega o nosso use case e vai ter que ter um método chamado execute, pode ser o nome que você quiser, mas esse execute é um padrão bem comum, e veja que a gente dá um erro, então o seu rodo vai falhar, então a gente vem aqui e implementa o nosso execute, então veja que o meu teste vai forçando exatamente como tem que ter a implementação desse nosso use case, aqui já está ok agora. Próximo passo, eu vou falar que aqui tem que ter um parâmetro do tipo com nome input, e esse input vai receber um DTO, um Data Transfer Object, então a gente vai definir todos os nossos, tudo que eu vou receber aqui, e vou passá-lo com um DTO, então esse DTO, o que a gente pode fazer aqui? Não tem esse DTO ainda, posso ter uma classe anônima aqui?

**[01:08]** Posso, mas eu já posso definir também um DTO real, então o que a gente faz? Vamos pensar aqui como a melhor estratégia de a gente seguir nesse passo, para isso a gente vai lá naquela interface, só para ver como que lida, cadê a interface? Aqui ó, nosso plan é repostar a interface, quando eu recuperar um item pelo ID, eu vou receber nesse caso aqui apenas uma String, beleza, como vou receber apenas uma String? Tal que, às vezes eu nem precisaria, enfim, de criar um DTO só para isso, mas eventualmente eu vou precisar passar mais parâmetros, seja um ID, como que eu vou passar um ID, vou passar paginação, entre outras informações, não paginação, não faz sentido, mas além do ID, vou passar outras informações que são respectivas, por exemplo, quero filtrar só pelo ID, quero filtrar pelo nome, combinado com outras coisas, eventualmente precisa, então para isso a gente força o Partner DTO. Então, o que a gente vai fazer aqui? Eu vou vir aqui no nosso Application, beleza, aí nesse Application eu posso criar aqui um Folder chamado DTO, aqui vão ficar todos os nossos DTOs, e esse DTO aqui, eu posso chamar ele, por exemplo, Input, ou pode ser um DTO com nome bem específico, chamado Get, GetPlanUserCase, GetPlan, vou chamar de InputPlanDTO, beleza, então vamos definir essa classe, defini o namespace dela bonitinho, o namespace é for, e agora fica dentro de DTO, InputPlanDTO, bem tranquilo

**[03:11]** por enquanto, e agora eu venho aqui no nosso teste, só para forçar, eu vou falar que esse cara tem que ser um New InputPlanDTO, veja, por enquanto eu não estou forçando o meu DTO nem nada, aí aqui agora está dando um erro, por quê? Porque aqui eu preciso ter o nosso parâmetro do tipo InputPlanDTO com nome Input, maravilha, e assim que a gente vai transacionar os dados, aqui já para de dar erro e já está indo, aqui no nosso DTO, eu vou jogar ele para fora, vou criar aqui um DTO, WebNewDTO, porque no DTO também, embora não é uma obrigação desse teste específico validar isso, mas eu vou obrigar nele aqui, falar o que é que eu preciso ter, nesse caso, ele tem que ter um ID, e é que eu passo o ID, vou passar aqui um, dois, três, um ID qualquer, a gente trabalhando com o padrão ID, eu posso fazer aqui, eu posso passar esse ID como, um string, assim, beleza, aqui que eu passo o nosso DTO, continua funcionando da mesma forma, só que o nosso DTO aqui vai dar um erro, porque ele não tem esse ID no construtor, vamos definir aqui, então basicamente o DTO é um padrão bem simples, basicamente a gente criou o construtor com todas as propriedades públicas, então esse é o ponto, public do tipo string é

**[04:54]** o nosso ID, eu posso ter várias propriedades, por enquanto apenas o ID, se eventualmente precisar mais propriedades, a vantagem do DTO é que eu mudo apenas o DTO, não precisa passar todos os métodos onde eu passei esses dados, aqui está ok, vamos rodar aqui para desencargo de consciência, acredito que vai estar tudo funcionando, assim eu espero, bem, tudo funcionando, então a gente já definiu o nosso próximo passo, que é justamente o parâmetro que eu recebo aqui, próximo passo também, eu vou pegar essa response, eu vou validar aqui que ele está me retornando, nosso use case, então eu faço expect, faço as expectativas, vou expect, passo a nossa response, e aqui eu vou falar que tem que ser uma instância, toBeInstanceOf, então precisa de uma instância de, aqui eu passo o que eu quero que ele seja uma instância, vou chamar de instância de Output, DTO, a gente não tem esse carinha ainda, que define exatamente como vai retornar o nosso PAN, vamos criar esse nosso DTO, vou pegar esse aqui, o combo base, no ctrl shift s, ou comando shift s, vou salvá-lo com o nome de Output, beleza, renomei aqui, Output, DTO, beleza, aqui já está ok, é só importar aqui, o que a gente acabou de criar,

**[06:44]** Output, Output PAN DTO, perfeito, aqui vai dar um erro, eu vou rodar justamente para falhar, porque não está retornando o nosso Output ali, do jeito que eu espero, maravilha, veja que não retornou nada, e agora se eu venho aqui, eu posso lá que vai retornar um Output PAN DTO, e eu preciso retornar um New Output PAN DTO, lá eu estou abrindo a passar o ID, eu não vou passar o ID por enquanto nesse Output, porque depois a gente vai ver que passa, por hora, simplesmente fazer passar, esse aqui já está passando o nosso teste, assim eu espero, vamos ver aqui, já passou, veja que a gente já validou, o que tem de entrada não quer dizer que o funcionamento está correto, a gente já validou a entrada e especialmente o retorno, então é isso que a gente precisa, isso aí e bora continuar.

---

← [TDD criar o caso de uso e teste de recuperar plano](../m07-camada-de-aplicacao-do-plano/f340-m07-a02-tdd-criar-o-caso-de-uso-e-teste-de-recuperar-plano.md) · [Validando retorno do use case com TDD](../m07-camada-de-aplicacao-do-plano/f340-m07-a04-validando-retorno-do-use-case-com-tdd.md) →
