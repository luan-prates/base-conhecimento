---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Agregado de genres"
aula: 8
titulo: "TDD e adicionar categoria ao gênero"
duracao: "06:02"
status: transcrita
conteudo_id: 7934
video_id: "8360b4c4-28e4-4dde-af7e-8d56790d7cee"
temas: []
---

# TDD e adicionar categoria ao gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Agregado de genres](f338-m10-agregado-de-genres.md)

← [Explicação sobre relacionamento entre agregados de categoria e gênero](../m10-agregado-de-genres/f338-m10-a07-explicacao-sobre-relacionamento-entre-agregados.md) · [TDD e remover categoria do gênero](../m10-agregado-de-genres/f338-m10-a09-tdd-e-remover-categoria-do-genero.md) →

## Transcrição

**[00:00]** Então agora nós vamos começar na prática a criar o nosso método que vai relacionar, ou seja, que vai armazenar o ID de uma categoria no nosso Genre, que é a referência dele, no caso o ID. Vamos começar primeiramente pelo nosso teste Vamos abrir com o nosso GenreUnitTest.b e eu vou chamar aqui de EdgeCategorizedGenre Então eu vou gerar aqui um ID fake, que é simplesmente o ID para uma categoria Lembrando que essas validações, tudo mais a gente faz depois no nosso UseCase, por exemplo, se eu pego um ID e inválido tento adicionar. Não faz muito sentido, como eu estou armazenando apenas referência na nossa entidade, eu validar isso aqui. Não faz sentido. A gente valida isso lá na nossa camada de UseCase. Deixa eu pegar aqui onde eu gerei um ID, nessa lógica aqui, beleza, que é o ID da categoria, vou chamar de EdgeCategorizedID. Certo? Então nós temos aqui o ID da categoria que eu vou relacionar com o nosso Genre. Vamos criar um novo Genre aqui. Bem simples mesmo. Passando aqui um name. Ok. E lá no nosso Genre, eu

**[01:44]** vou criar um método, ou seja, eu estou falando aqui no nosso teste qual o nome do método que eu quero que crie lá, que estou determinando que seja, vai ser EdgeCategorizedID. E o nome do parâmetro que eu quero receber nesse nosso método aqui vai ser CategorizedID, que vai receber o ID da categoria que é para relacionar com o Genre. Beleza. Estou dando erro porque obviamente a gente não tem esse método ainda. Vamos com esse método então. Te convido também a rodar o teste agora para passar para a etapa Red, depois Green, depois a gente refatora, enfim. Aqui estão as nossas visualizações, são realmente fáceis, respeitando as PCRs.

**[02:31]** Vou criar um método Edge, vou colocar o nome que eu tenho aqui, CategorizedID. A gente chama de EdgeCategorizedID, é feita do critério também, mas está bem definido. Vamos colocar o nome do parâmetro que a gente definiu aqui, CategorizedID. Está bem nítido. Então vou receber um string com o ID da categoria. Veja que o nosso teste para de dar erro. E agora eu vou vincular o ID da categoria, que eu estou tratando como string, no nosso Genre. Então para isso, como eu não vou receber esses valores no construtor, eu vou criar uma propriedade fora do construtor. Se eu fosse receber no construtor, aí eu passaria aqui, mas eu quero passar para aquele método lá, que talvez depois você queira validar, que não é o caso aqui, vou acessar essa opção, vai ser um array com os CategorizedID.

**[03:36]** E o valor de full vai ser vazio. Então por de full, esse gênero não tem nenhuma relação com categorias. E agora o que a gente faz? Eu posso fazer um ArrayPush no nosso CategorizedID. Apenas isso já vai dar certo. Então eu faço um ArrayPush, vou pegar o nosso Array, que é o nosso de CategorizedID, e vou adicionar nele esse novo ID que eu recebi. O que a gente pode fazer de teste para validar aqui? Que interessante fazer isso. Então eu vou publicar um antes, o que eu tinha de categorização, e o que eu tenho depois, por exemplo, quantidade, coisas do tipo. Então antes, se eu quiser que eu tenha CategorizedID, vou botar um Array vazio. Então passamos dis, vou testar dis, passo certe, temos acesso de Array, várias validações, você pode verificar, verificar se é um Array, se é um Array vazio, ou se o Array é simplesmente um Array para definir o tipo. Beleza, já vai passar, isso que é um Array. Posso fazer um count, para validar a quantidade. Então um count aqui, tem que ser, aqui eu vou no count, o que que a gente faz? O que que é esperado, seja a quantidade tem que ser zero, que é a quantidade de itens. Então eu vou contar a quantidade de itens que tem nesse Array, que no caso vai ser zero, e depois que eu adiciono uma,

**[05:16]** a quantidade tem que ser uma, mas aqui eu já vou adicionar algumas. No caso o valor tem que ser dois, se a quantidade de itens que tem depois que eu adicionei duas categorias ao nosso January, passa para dois. Roda o nosso teste, opa, alguma coisa falhou, faço certe count, passa o valor inteiro, ok. Sempre fiz isso, porque aqui eu não preciso fazer o count, faço o Array, o próprio Array em si que vai inteirar. Roda de novo, e passou certinho. Então veja que nossa lógica para relacionar a referência da categoria no nosso January, funcionou certinho. Então é isso aí, e bora para a nossa próxima aula.

---

← [Explicação sobre relacionamento entre agregados de categoria e gênero](../m10-agregado-de-genres/f338-m10-a07-explicacao-sobre-relacionamento-entre-agregados.md) · [TDD e remover categoria do gênero](../m10-agregado-de-genres/f338-m10-a09-tdd-e-remover-categoria-do-genero.md) →
