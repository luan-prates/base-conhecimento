---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Video - Entidade"
aula: 3
titulo: "Criando objeto de valor para Rating do video"
duracao: "06:17"
status: transcrita
conteudo_id: 11964
video_id: "3c680ef5-204d-4e97-b04d-9da3223e4d19"
temas: []
---

# Criando objeto de valor para Rating do video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Video - Entidade](f344-m19-video-entidade.md)

← [Criando entidade Video](../m19-video-entidade/f344-m19-a02-criando-entidade-video.md) · [Sobre criação de objeto de valores para os uploads](../m19-video-entidade/f344-m19-a04-sobre-criacao-de-objeto-de-valores-para-os-uploads.md) →

## Transcrição

**[00:00]** Salve das belezas, continua a nossa saga aqui no nosso CodeFlix, assistindo do catálogo. Um dado que nós vamos precisar ali no vídeo, como eu mencionei na aula passada, é a classificação do conteúdo. Então, a gente tem ali aquelas faixas de valores, se é livre, 12 anos, 14, 16, 18, etc. Então, isso já demonstra um valor um pouco mais complexo, então, o objeto de valor descreve isso. E, se a gente for pensar bem, ele é bem parecido com um Cast Member Type, porque tem ali ator, diretor, por enquanto, depois eu posso ter mais tipos. Então, um rating seria interessante que a gente tivesse um objeto de valor. Então, vamos aqui para o VS Code, que eu já tenho essa implementação, mas aqui eu já levanto um ponto que, como eu falei lá no Cast Member Type, eu poderia ter, não um objeto de valor, e apenas o enum.

**[01:01]** Eu não considero isso aqui errado. O enum, a gente conseguiria fazer validações com ele, conseguir lá passar a faixa de valores para o Class Validator, colocar lá no input do Use Case, ele já vai fazer a validação para mim, eu colocaria ele diretamente com o vídeo. Mas eu considero que, nesse caso aqui, eu posso ter outras regras, então, o objeto de valor já satisfaz essa complexidade que pode ter com as classificações. Então, a primeira coisa é criar ali o enum. Lembrando que eu não posso criar enum com um valor inteiro, por isso que eu coloquei R, que é importante.

**[01:47]** Vocês viram que deu um erro, então, isso aqui vai ser a variável. E os valores que vão ser armazenados no banco de dados. Então, a gente tem esses dois valores aqui. Não sei se tem classificação com três, teria que pesquisar como que é usado. Mas aí ele vai estender do objeto de valor, nós vamos receber aqui qualquer um desses valores, e aí tem o Validate depois do construtor. E a validação está acontecendo aqui, a gente pega todos os valores ali do enum com o Object Valid, e eu quero ver se desses valores tem o valor ali com Includes. Includes funciona tanto com Array quanto com String, então, se eu não tiver, vai lançar o erro que eu já coloquei aqui.

**[02:38]** Ah, o Rating precisa ser um dos valores. Aí passa ali a faixa de valores do Rating Valid, e o valor passado, eu coloco ali para deixar mais informativo o erro. Aí nesse caso, como a gente vai acabar usando lá no caso de uso, o tratamento disso teria que ser com TryCatch, a gente pode usar o Either. O construtor, ele é privado, nós não vamos usá-lo diretamente, então, eu posso criar com Create, passando-lhe o valor, aí eu coloco dentro do Safe, que ele retorna o Rating ou retorna o erro. Também eu posso criar com o If. Eu coloquei aqui, se eu quiser de forma mais fácil, que não retorna nem um Either, ele vai acabar estourando o erro, então, eu tenho opções, e também para cada valor, ali, às vezes, isso aqui é mais útil nos testes.

**[03:37]** Eu estou fazendo o New, eu poderia fazer um If também aqui. Eu passo cada valor ali, e ele faz a criação. Então, eu tenho em Create 18 e tudo mais. Enfim, eu tenho o teste disso também, obviamente, a gente está careca de testar, então, eu passo ali os valores. Aqui nos testes, eu nem coloquei, eu fui testando cada um dos valores, mas não testei com o Either. Eu crio o 18, vou ver se o valor que tem lá dentro é o 18, e todos os testes passaram. Então, nós temos agora um novo dado, que nós podemos passar para o vídeo. Então, aqui, debaixo da duração, por isso que eu deixei esse espaço aqui, a gente vai colocar o Rating, que é do tipo Rating, que vai ser passado ali no nosso construtor.

**[04:27]** Também, na hora que eu estiver criando, a gente vai passar o Rating. E aqui também. Show. Aí, aqui embaixo, a gente vai falar aqui, This Rating é igual ao Props Rating. Maravilha. Aqui na criação, com o Props, ele está passando tudo. O Publish, mesmo se eu tentar forçar, ele vai ser falso. Aí, nós podemos ter também um Change Rating, porque, às vezes, eu posso querer mudar a minha faixa ali.

**[05:12]** Então, eu vou colocar aqui, Change Rating, que vai ser do objeto de valor. Não retorna nada. Inclusive, com esse número de métodos aqui, daria para poder trabalhar com front-party, se eu quisesse fazer um Return This. Eu posso fazer Change, Change, Change, Change, ou um encabeçado também poderia fazer dessa maneira. Pronto. Então, pessoal, o teste está aqui. Obviamente, o vídeo não vai passar por enquanto. A gente vai testar ele depois. Mas já preenchemos aqui a primeira necessidade que a gente tinha. Então, lembrando que aqui poderia ser apenas um Rating Values. O objeto de valor não seria um objeto de valor turista do DDD, mas seria o Enuma, que já descreveria bem.

**[06:04]** Eu não sou contra essa possibilidade também, mas prefiro trabalhar aqui com um Rating que ele garante mais consistência na hora de lidar com essas informações. Então, vamos seguir na nossa saga. É isso aí e até a próxima.

---

← [Criando entidade Video](../m19-video-entidade/f344-m19-a02-criando-entidade-video.md) · [Sobre criação de objeto de valores para os uploads](../m19-video-entidade/f344-m19-a04-sobre-criacao-de-objeto-de-valores-para-os-uploads.md) →
