---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Category Application"
aula: 5
titulo: "Criar mock do repositório de categoria"
duracao: "06:16"
status: transcrita
conteudo_id: 10880
video_id: "9cfaf9cd-9b86-4248-aaff-09d8325018a7"
temas: []
---

# Criar mock do repositório de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Category Application](f339-m06-category-application.md)

← [Inversão de dependência](../m06-category-application/f339-m06-a04-inversao-de-dependencia.md) · [Desabilitar o php intelephense nos testes do vscode](../m06-category-application/f339-m06-a06-desabilitar-o-php-intelephense-nos-testes-do.md) →

## Transcrição

**[00:00]** Então o que a gente vai fazer agora é justamente criar um mock da nossa repositória. Vamos abrir aqui o nosso teste, temos aqui o nosso teste, beleza, então aqui eu preciso criar um mock para justamente passar aqui o nosso GetCategoryUserCase para mockar aquela interface. Por que? Se eu simplesmente, eu poderia, como eu disse, criar uma camada de infra aqui com repositória e memória, daria muito certo para a gente fazer o nosso teste e daria super certo fazer isso, mas particularmente acho um mock mais interessante. Então para fazer o mock a gente já tem aqui instalado no nosso projeto, vamos escolher aqui, nossas dependências, esse mockery, nós vamos utilizar ele, é bem simples de utilizar, vamos chamar de UseMockery, então basicamente o que eu faço?

**[00:56]** Aqui eu vou criar um mock repositor, por que a gente está fazendo esse mock? Justamente para não ter acesso a essa camada de infra, para isso aqui ser justamente um teste onde a gente está testando justamente, único e exclusivamente, nosso GetCategoryUserCase, porque se eu dou um nil aqui em uma class que até então nem existe ainda, do repositório que implementou aquela interface, aí eu vou estar testando também o repositório, então já não é mais um teste unidário, agora passa a ser um teste de integração. Um mock, então eu pego o nosso class mockery, eu vou criar um mocked, e o que eu vou mockar aqui? Eu vou dar um use na class anônima sdclass, então vou criar um objeto sdclass, então eu estou mockando aqui um objeto anônimo, que implementa a interface, é importante ele implementar a nossa interface, que é a nossa interface CategoryRepositorInterface, isso aqui garante que esse mock implementou essa interface, isso aqui é bem importante para a gente.

**[01:59]** Então pronto, nós já temos um mock, agora eu posso ir aqui e falar que esse cara vai chamar, posso até passar o nome do parâmetro, mas para mim tanto faz, acho que eu estou prendendo muito no meu teste o nome do parâmetro que vai ter lá, que seria o repositor, recebe nosso mock repositor, acho que eu prefiro passar assim, só isso, aí está dando um erro aqui, mas a gente já vai ver por isso, aí é uma questão do VS Code em si, o que mais a gente precisa ter aqui? Eu vou falar que esse cara, como a gente está criando um mock, nosso tuple de testes, eu vou falar que ele vai tuple, recebe, recebe, aí eu passo o nome do método que ele vai ter, qual método que eu vou chamar nesse nosso repositório, vou chamar o nosso findOne, depois eu trabalho a questão de spice, para verificar se realmente é o mesmo método, ele não chamou o findAll, a gente vai ver isso depois, que é bem interessante, bem importante, eu poderia falar até que ele retorna para mim, retorna a nossa categoria, enfim, daqui a pouco a gente vê isso, e beleza, então, já tem aqui algo para trabalhar, próxima coisa, eu já passei o mock aqui, esse erro aqui não é do erro do VS Code em si, depois eu vou mostrar como que eu fiz isso em uma aula separada, para ficar aí como referência, não é o erro do nosso código, é o erro do VS Code, vamos testar o rotos aqui, vai ver que não vai ter nenhum erro em si, beleza, então vamos no nosso useCase, no nosso useCase, eu já vou definir aqui, o nosso próximo Baby Step, lá que

**[03:44]** ele vai ter um método chamado execute, isso que vai dar erro, porque esse método não existe, então o que a gente vai fazer, vai lá no nosso, aqui, vem aqui no nosso getUseCase, que até agora eu esqueci, vamos criar agora o nosso método, execute, perfeito, eu já somei esse erro daqui, importantíssimo, e aqui entra um ponto agora bem importante, que são os dados que eu vou passar para esse execute, como é apenas o único parâmetro, eu poderia vir aqui e falar, vai ter um parâmetro, chamado por exemplo, id, e aqui, nesse id, eu vou passar o id, eu poderia fazer isso daqui, inclusive estou forçando o nome do parâmetro, aí com isso, eu poderia vir aqui, para o teste estar coerente, vai ter um parâmetro do tipo string, que vai ser id, porém aqui é importante trabalhar com um parâmetro, por mais que eu receba um único parâmetro, é sempre interessante a gente utilizar um parâmetro, justamente o DTO, depois eu vou mostrar ele e por que ele vai ser útil, enfim, então, a gente já tem uma dinâmica, esse id aqui eu vou por enquanto passar um valor fixo, só para estar ok, se acontece que vai dar um erro, por que? Não vai dar erro porque eu já defini o nosso id aqui, mas, se eu não tivesse definido o id, ia dar um erro, então aqui já tem algo pronto, a gente vai ter um response, e com esse response, eu consigo obrigar exatamente até que o nosso use case vai retornar, eu podia fazer aqui, um expect o nosso response, aí eu poderia falar o que eu tenho que ser, o toBeInstanceOf, uma instância

**[05:33]** de que? O que eu quero que ele retorne? Eu poderia falar que ele retorne uma instância de um outro DTO, então perceba que eu consigo amarrar no nosso teste, exatamente o que eu estou passando para lá, e o que eu vou receber, então veja que vai ter um teste bem amarrado aqui, de forma que, se eventualmente um dia eu venho aqui e mudo qualquer comportamento neste cara, não vai dar erro, então, o que é que a gente faz agora? Eu deixo isso aqui exatamente como está, está bem encaminhado, o nosso teste está bem babystep, a gente está seguindo bem a risca os princípios do 3DD, e na próxima aula, eu vou mostrar como a gente corrige isso daqui, no caso remove esses warnings, que são bem chatos, e a gente continua trabalhando já com o nosso pattern de DTO, então é isso aí, e bora para a nossa próxima aula.

---

← [Inversão de dependência](../m06-category-application/f339-m06-a04-inversao-de-dependencia.md) · [Desabilitar o php intelephense nos testes do vscode](../m06-category-application/f339-m06-a06-desabilitar-o-php-intelephense-nos-testes-do.md) →
