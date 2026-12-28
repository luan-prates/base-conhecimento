---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Repositório"
aula: 8
titulo: "Testando abstração de entrada e saida de busca em repositórios"
duracao: "06:12"
status: transcrita
conteudo_id: 11505
video_id: "9e1aa7c8-107c-48bb-84af-868f6bc350a6"
temas: []
---

# Testando abstração de entrada e saida de busca em repositórios

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Repositório](f344-m05-categoria-repositorio.md)

← [Criando interface de repositório para buscar personalizados](../m05-categoria-repositorio/f344-m05-a07-criando-interface-de-repositorio-para-buscar.md) · [Criando método de busca personalizado no repositório em memória](../m05-categoria-repositorio/f344-m05-a09-criando-metodo-de-busca-personalizado-no.md) →

## Transcrição

**[00:00]** Salve Zéz, beleza? Continuando essa saga aqui no nosso CodeFlix, o admin do catálogo. Na última aula nós criamos o contrato de busca em repositórios. Daqui a pouco a gente vai implementar ali também no repositório em memória essa parte da busca, mas nessa aula eu quero mostrar pra vocês o teste que eu já fiz ali em cima do search patterns e do search result. São testes simples, então não tem por que a gente refazer do zero. Então vamos dar uma olhadinha nesses casos. O legal também de sempre a gente estar testando é que você lê o teste e entende exatamente a intenção do código. Então eu acabei criando uma pastinha testes aqui nos repositórios. Aí tem o search patterns spec e o search result spec.

**[00:51]** Separei eles. Como nós temos todas as propriedades sendo filtradas, nós estamos aplicando ali as verificações e sempre a gente não é obrigado a passar nada aqui no construtor do search patterns. Então a gente sempre vai fazer a chamada e ele vai retornar um resultado. Eu fiz o teste para cada propriedade. Então tem o teste para o page, pairPage, o sort, o sortDir e o filter.

**[01:40]** Aí fica bem fácil de entender. Se eu chamar o meu sort vazio, então o page tem que ser igual a 1. Mas aí vai ter o caso que eu passar informações malucas no construtor, o que vai ter que acontecer? Então quando o page for nulo vai ter que ser 1, quando for undefined e etc. A única vez que ele vai mudar é se eu passar 2, 3, 4, aí sim ele vai ser exatamente esse valor. Então esse teste aqui fica muito gostoso de fazer, essa palavra mesmo, porque a gente define aqui, fica bem claro. A gente definiu qual é o nosso, tanto aqui é o ArrangeRect, mas tem um Arrange embaixo. E aqui embaixo a gente vai passando os parâmetros. Eu não preciso passar os outros, porque ele é aceita, ele é flexível. Então se eu passar aqui o item page, aí eu quero pegar o page já e ver se é o valor que eu espero.

**[02:38]** Aí vai a mesma coisa para os outros. O perPage, se eu não passar nada, o valor é 15, é um valor aleatório que eu estou definindo. Mas se eu passar um monte de valores, ele tem que converter até um objeto, ele tem que converter para 15. Aí a gente faz a mesma questão. Lembrando que aqui daria até para a gente poder usar o testheet. Até coloquei aqui, se você quiser refatorar e quiser fazer um pull request aí, vai ser ótimo. Porque aqui ele executa de forma sequencial, que é muito rápido, mas com o testsheet seria mais rápido ainda. Aí tem o sort, quando eu passo no Undefined, aí se eu passar zero, ele vai converter para zero string. O que eu passar aqui, exceto no Undefined vazio, ele vai tentar fazer a conversão. Por isso que é bom a gente ter aquele sortable fields lá no nosso contrato, fica bem claro aqui, para ver se o campo que está sendo passado, ele aceita para poder fazer a ordenação. A mesma coisa vai com o sortdir.

**[03:43]** Então eu passo, se eu fizer um sortparams vazio, ele vai ser nulo. Se eu passar um sortnull, também o sortdir vai ser nulo. O Undefined é a mesma coisa. Se for vazio, o sort também é a mesma coisa. Mas aí se eu passar aqui sempre um sort com alguma coisa, que é a minha intenção aqui, se eu passar um sortdir nulo, sendo sort alguma coisa, então ele vai ter que ser ask, que é o padrão que a gente está colocando. Undefined, vazio, zero, fake, também. Agora se eu passar ask, vai ter que ser ask. Se eu passar ask maiúsculo, a gente testa. Então aqui são as testagens convencionais, além do filter que a gente passa. Se for nulo, é nulo. Se for Undefined, é nulo.

**[04:36]** Esses testes aqui são essenciais. Para aquilo ali, se a gente não testar, isso aqui na hora que eu fui fazendo, teve várias coisinhas que eu corrigi exatamente por conta do teste. Sem teste, a gente abriria possibilidades aqui para poder ter resultados inesperados. A mesma coisa a gente tem no sortresult, que na verdade é mais fácil, porque ele não tem essas lógicas de fazer filtro. Então eu passo ali uma entidade, que eu passei apenas uma string, eu passo para ele total de 4, e é bom que a gente testa o last page. Se eu tiver total de 4 com 2 por página, eu vou ter 2 páginas como resultado. Aí sempre a gente está testando aqui o tool.json para ficar fácil de fazer a avaliação do que a gente tem lá. E aí tem, precisa atribuir last page igual a 1 quando per page é maior que o total. Então se eu tiver total de 4, mas o total de registro por página é 15, então é uma página só.

**[05:40]** Eu quero testar o last page próprio quando o total não é o múltiplo de per page. Então eu tenho aqui 101 registros, 20 por página, então vão ser 6 páginas, que é as 5 páginas até os 100, e a sexta que vai ter um registro só. Então estão aqui os nossos testes, que são muito simples, a gente vai vendo isso aqui mais rápido no curso. Então vamos seguir na nossa saga, é isso aí, e até a próxima.

---

← [Criando interface de repositório para buscar personalizados](../m05-categoria-repositorio/f344-m05-a07-criando-interface-de-repositorio-para-buscar.md) · [Criando método de busca personalizado no repositório em memória](../m05-categoria-repositorio/f344-m05-a09-criando-metodo-de-busca-personalizado-no.md) →
