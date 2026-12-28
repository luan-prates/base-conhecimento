---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Repositório"
aula: 4
titulo: "Criando erro personalizado para quando a entidade não existir"
duracao: "05:49"
status: transcrita
conteudo_id: 11501
video_id: "0858a07d-69db-45f3-bf9a-455c87668383"
temas: []
---

# Criando erro personalizado para quando a entidade não existir

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Repositório](f344-m05-categoria-repositorio.md)

← [Criando abstração para repositórios em memória](../m05-categoria-repositorio/f344-m05-a03-criando-abstracao-para-repositorios-em-memoria.md) · [Testando abstração do repositório em memória](../m05-categoria-repositorio/f344-m05-a05-testando-abstracao-do-repositorio-em-memoria.md) →

## Transcrição

**[00:00]** Saudades, beleza? Continua essa saga aqui no nosso CodeFlip, nosso último do catálogo. Agora, nós vamos fazer uma pequena mudança ali no nosso repositório em memória, que vai servir também como base de referência para quando a gente implementar o repositório com o banco de dados. A gente tem ali certos momentos no repositório, por exemplo, quando se atualiza o registro no banco de dados ou no nosso storage, ou faz a exclusão, nós temos que pesquisar antes se ele existe, porque se não existir, a gente vai acabar lançando um erro. Isso é interessante, porque quem está usando aquele repositório sabe se aquele registro existe ou não, e a gente poderia fazer o tratamento de erro. Então, vamos dar uma olhadinha aqui no VSCode, que antes a gente estava lidando aqui com um erro genérico, e aqui vem uma dica muito importante, que isso não tem a ver necessariamente com o Clean Architecture, com o Domain-Domain Design, mas com tratamento de erro mesmo.

**[00:57]** A gente vai ver isso bastante aqui durante o nosso módulo, porque ter um erro genérico faz com que você consiga tratar esse cara de uma forma mais complicada, porque quando você vai fazer um try-catch, você vai receber aqui um E, e você não sabe o que é esse E no JavaScript, não tem nem, como tem em outras linguagens, a gente falar assim, aqui eu recebo um type error, não existe isso aqui. Então, saber a classe do erro é essencial. Então, eu acabei criando aqui um Not Found Error, isso é o que é muito comum para repositórios, esse erro está aqui dentro do Domain da Shared, porque é um erro que pode servir tanto para esse repositório, como para outros, como para outras situações também, o intuito é mostrar a relação que não existe ali aquela entidade, inclusive, a gente até poderia colocar um Not Found Entity ou algo do tipo também, estaria legal.

**[02:02]** Então, é um erro que vai ficar aqui nessa pastinha que a gente depois agrega esses erros mais genéricos. Eu quero receber o ID, ou uma coleção de IDs que possam não existir, isso aqui serve para mais adiante no nosso curso, porque às vezes a gente está querendo fazer uma pesquisa, quero ver se três IDs de categorias, três IDs de vídeos, por algum motivo qualquer, eles existem. E aí, se eles não existirem, eu poderia lançar esse erro, então, por isso que eu recebo aqui essa coleção ou um só. E aqui, como a gente não sabe exatamente o que pode vir, deixa como N no final das contas. Então, aqui na montagem, nós vamos já pegar ele em formato de string, a gente, inclusive, poderia até mudar isso aqui se a gente quisesse para IDs, str também, não estaria errado.

**[02:54]** Se ele é um array, a gente vai fazer um join para poder fazer isso aqui, na verdade, com espaço. Caso contrário, vai ser um ID só. E aí, a gente pega a classe que eu estou exigindo aqui, que seja uma entidade, a gente vai trabalhar sempre o NotFoundError com a entidade. Então, tem que ser um construtor que devolve o entity. Aí, ele vai pegar o nome da classe NotFound com o ID, passando ali a leva de IDs. E o nome também aqui, fácil, do erro. Então, isso aqui consolida que a gente possa simplesmente fazer aqui o NotFoundError. E aqui, eu faço um entity ponto, entity ID. E aqui, no caso, como a gente está recebendo esse...

**[03:46]** ID aqui, que é genérico. Eu vou fazer a mudança aqui também. Tem uma coisa bem importante que nós podemos fazer em relação a esses IDs, que eles vão acabar sendo um objeto de valor. Tem que tomar o cuidado, porque como a gente vai mandar para cá? Se eu tivesse a categoria aqui, eu poderia colocar ponto ID, que eu já pegaria o valor string. Mas dessa forma, que ele é um objeto, ele vai ficar concatenado errado aqui. Então, a gente poderia chegar lá no nosso UID, aqui. A gente poderia criar aqui um true string.

**[04:38]** E aí, faria um desid aqui. Então, na hora de fazer aqui, na hora que ele passar, ele vai concatenar aqui, ele vai forçar, ele vai forçar para id. Na verdade, aqui ele já vai forçar para id. Ou se for um valor comum, na hora que joga ele para cá, ele vai forçar para id. Então, a gente não tem preocupação quanto a isso. Então, tanto na exclusão, quanto no update, a gente lança esse erro. Isso aqui vai facilitar demais nas camadas superiores. Você tem que ter erros específicos, não use erro genérico. Inclusive, tem até regra no SLint, que se você estiver usando o erro genérico, ele vai ficar lá te pentelhando.

**[05:26]** Olha, não usa erro genérico, crie um erro. Porque quando a gente vai saber exatamente qual... Você vai ficar verificando pela mensagem? Mensagem pode mudar a qualquer momento. Esse texto aqui, daqui a pouco a gente tem uma outra necessidade, que é melhorar um pouco mais. Isso aqui é passível de mudança. Maravilha, pessoal. Então, vamos seguindo aqui na nossa saga de repositórios. É isso aí e até a próxima.

---

← [Criando abstração para repositórios em memória](../m05-categoria-repositorio/f344-m05-a03-criando-abstracao-para-repositorios-em-memoria.md) · [Testando abstração do repositório em memória](../m05-categoria-repositorio/f344-m05-a05-testando-abstracao-do-repositorio-em-memoria.md) →
