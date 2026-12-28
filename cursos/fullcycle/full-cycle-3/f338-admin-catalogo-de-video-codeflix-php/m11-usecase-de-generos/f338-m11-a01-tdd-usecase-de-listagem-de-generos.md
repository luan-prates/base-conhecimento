---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Usecase de gêneros"
aula: 1
titulo: "TDD usecase de listagem de gêneros"
duracao: "10:33"
status: transcrita
conteudo_id: 7937
video_id: "98973a54-cba1-42e7-af1d-722046ceb08c"
temas: []
---

# TDD usecase de listagem de gêneros

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Usecase de gêneros](f338-m11-usecase-de-generos.md)

← [Criar a interface do repositório de gênero](../m10-agregado-de-genres/f338-m10-a10-criar-a-interface-do-repositorio-de-genero.md) · [TDD usecase de listagem de gêneros com paginação](../m11-usecase-de-generos/f338-m11-a02-tdd-usecase-de-listagem-de-generos-com-paginacao.md) →

## Transcrição

**[00:00]** Então agora nós vamos efetivamente criar o nosso primeiro user case para trabalhar com o nosso journal. Aqui tem alguns pontos mais importantes, muita coisa vai ser bem semelhante, vai ser repetitivo, a gente pode copiar, aproveitar, porque a gente não é bobo, claro, mas, por exemplo, na parte de criação vai ter um nível mais de complexidade, a gente vai poder trabalhar com transactions, vai ter alguns pontos de detalhes um pouco mais avançados. Então vamos começar pelo nosso de listagem, nosso user case de listagem de journals, vai ser mais fácil da gente ir trabalhar, praticamente vai ser a mesma implementação que a gente fez de categoria, muda pouca coisa. Então como a gente começa sempre o teste para seguir o TDD, eu vou criar aqui o nosso ClashTest, vai ficar aqui dentro de testes, vai ser um teste de unidade, em user case, e vamos ter um subdivisão de journal, então vamos criar isso.

**[00:49]** Vai ter a headset, meio de dois pontos, teste, lembra que podia criar manualmente também, tanto faz, mas agora a gente já está com o árvore na mão, vamos abusar dele. Então ele vai ficar dentro de user case, dentro de journal, e vai ser o nosso list journals user case. Aí eu vou colocar o sufix unit test, lembrando que unit não é obrigatório, mas eu gosto de colocar para indicar que é um teste de unidade, e test porque precisa do teste para passar pelo teste. Em menos, menos, e unit, para criar esse teste como teste de unidade, e aqui. Perfeito. Ctrl J para fechar o nosso terminal, e vamos implementar o nosso primeiro teste.

**[01:42]** Então o que nós vamos fazer? Primeira coisa que a gente cria, eu vou obrigar a criar o nosso ClashUserCase. UserCase, recebe, e eu vou colocar o nome do nosso UserCase, o mesmo nome do nosso teste, sem o sufix unit test. List journals user case. O que eu já vou obrigar também a criar? Não só o Clash da Clash. Posso começar a criar na Clash, para fazer o base test, ou seja, eu vou definir então o namespace dela, qual vai ser o namespace dela? Vai ser, claramente, core, user case, case, journal, com o nome de ListJournalsUserCase.

**[02:27]** Este vai ser o namespace. Perfeito. Bom, já para parar de dar erro aqui, dessa Clash, eu vou então, criar ela neste namespace. Então eu vou no namesource, core, domain, user case, cria aqui um novo diretório, vou já postar um arquivo que eu já criei tudo uma vez. Com o nome de... Desculpa. Volto aqui de novo. UserCase. Agora sim.

**[03:20]** Aqui eu indico o namespace, que é exatamente o namespace que a gente definiu aqui. De forma que se o nosso teste for errado, está tudo errado. Ok. Aqui já tem que parar de dar erro. Próxima coisa que eu vou obrigar a implementar lá. Eu vou injetar no construtor o nosso repositor. Como a gente está no teste de unidade, então tem que criar um mock dele. Para isso eu vou utilizar o mockery. Mockery. Importa este package. Como eu já estou no importe ali, já vou fazer o close aqui embaixo, para não esquecer. Mockery, close.

**[04:05]** Perfeito. Mostra que é o nosso mock. Como a gente ainda não tem o nosso repositor, e nem o tem que criar ainda, que é a última decisão que a gente toma, eu implemento nesta declasse. E o que o nosso repositor tem que ter? Ele tem que implementar aquela interface que é a nossa GenoRepositorInterface. Então aqui está o nosso GenoRepositorInterface. Logo, eu tenho uma classe que implementa esta interface. Esse é o nosso MockRepositor. Bem fácil. Injetar bem, acostumado a fazer isso. Injeta aqui no construtor. Agora eu venho de nosso UserCase. Vou deixar ele aqui. Vou criar um novo construtor dele então. Vou injetar aqui o nosso GenoRepositorInterface.

**[05:15]** Perfeito. Próxima coisa que eu vou obrigar o nosso UserCase a ter vai ser o nosso, deixa eu esperar o tempo, ainda dá tempo, metas.execute. Certo. Vejo meu danejo aqui. Você pode estar rodando os testes para ver que vai falhar, realmente tem que falhar, tem que mudar a falha, tem que, não pode passar mesmo. Então agora eu volto aqui e implemento o metas.execute. Parou o erro. Passa aqui, veja que não falhou mais, está dando um metáfora yellow aqui, simplesmente porque a gente não fez nenhuma acertação.

**[06:03]** Não testou nada. Mas não deu erro. O importante é que não deu erro. No execute a gente recebe um DQ de entrada. Como a gente está trabalhando com listagem, vamos criar aqui um mockery para mockar o nosso DQ de entrada. Vamos criar aqui um mock, DQ, input. Um mockery, vou criar novamente um novo mockery, mocks. E esse DQ que eu vou mockar, vou até pegar o nome que a gente deixou no nosso DQ de listagem das categorias, para seguir um padrão. Porque ainda mais depois se você quiser criar, por exemplo, um class, que tem a aplicação dos métodos que você vai utilizar em ambos.

**[06:52]** Mas aí tem que pensar também nos princípios do SOLID, que por exemplo, se você utilizar a mesma class em ambos os lugares, depois você vai mudar para um motivo diferente, você já desrespeitou aí os princípios do SOLID. Então tem que pensar em todos esses pontos. Então, seguindo a nossa implementação de categorias, temos o EditIO, aqui o EditIO de listagem, e eu chamei esse cara aqui de ListCategories. Vou pegar todo mundo mesmo o nome. Um list, só que teve esse list, Gems. Input EditIO. Aqui é que a nossa listagem a gente tem. Este aqui vai ser bem semelhante. Vamos ter o filtro, order, page e total.

**[07:40]** Filtro, order, page e o total. Vamos importar esse cara que ainda não existe. Qual a posição do Namespace? Ele vai ficar dentro de Core, dentro de UseCase, EditIO, Gems, vamos ter aqui o list, pode chamar de ListGems, como a gente fez no local, a gente chamou de ListCategories, mas fica meio repetitivo, já está dentro do Namespace Gems. Um list, dentro do Namespace Gems, um list com o nome de ListGems Input EditIO.

**[08:27]** Pronto, defini então o Namespace. Vou injetar ele aqui, no nosso Execute, agora eu sou obrigadamente no nosso Execute, e utilizar esse EditIO, que é justamente o EditIO ListGems Input EditIO. O dano é realmente que esse cara não existe, vamos criar ele então. Onde a gente vai criar ele? Vou colher aqui como a gente fez, vai ficar dentro de Source, Core, UseCase, EditIO, vou criar agora o EditIO de Gems, EditIO, Gems, com o nome de List, e o nome dele, ListGems Input EditIO.

**[09:17]** Perfeito? O Namespace, que eu vou copiar do nosso teste, de forma que se o teste for errado, está tudo errado. Vou copiar daqui, esse importe aqui que eu vou deixar assim. Aqui eu saio para o Namespace, o nome dele é ListGems Input EditIO. E eu posso ter que copiar aqui do ListCategory, só para adiantar para a gente, o consultor C. Perfeito? Vamos receber o filtro, ordem, page e total per page.

**[10:06]** Legal? Aqui agora o importe, nenhum erro mais, volta aqui ao nosso teste, ele está amarelinho, não tem nenhum erro, perfeito. Então, a gente já tem aqui a pré-implementação, ou seja, a definição do nosso User Case, de listagem de Gems, já com Methods Execute, já com a injeção de dependência diretamente no consultor, seja a injeção do nosso repositório lá, tudo está bem encaminhado.

---

← [Criar a interface do repositório de gênero](../m10-agregado-de-genres/f338-m10-a10-criar-a-interface-do-repositorio-de-genero.md) · [TDD usecase de listagem de gêneros com paginação](../m11-usecase-de-generos/f338-m11-a02-tdd-usecase-de-listagem-de-generos-com-paginacao.md) →
