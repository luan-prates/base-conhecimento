---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Testes de integração usecases de gêneros"
aula: 2
titulo: "Testes de integração usecase de criação de gênero"
duracao: "06:04"
status: transcrita
conteudo_id: 8034
video_id: "551dc89e-801a-434d-8b4f-35b6e99ae329"
temas: []
---

# Testes de integração usecase de criação de gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Testes de integração usecases de gêneros](f338-m13-testes-de-integracao-usecases-de-generos.md)

← [Iniciando com os testes de integração de usecase](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a01-iniciando-com-os-testes-de-integracao-de-usecase.md) · [Testes de integração testar as transactions](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a03-testes-de-integracao-testar-as-transactions.md) →

## Transcrição

**[00:00]** Continuando nossos testes, agora a gente vai criar uns testes mais legais, na minha opinião, que é justamente aqueles testes para validar exceptions e tudo mais. Porque tem o seguinte, a gente tem o nosso teste de insert, está funcionando certinho, beleza, tem inserindo o general, mas, por exemplo, a gente tenta inserir as categorias. Ao inserir, eu vou fazer esse teste aqui agora, naquele teste a gente já tem, e depois se eu passar uma categoria inválida, ele vai estourar a exception, a gente vai validar isso a partir de agora. Então, eu vou pegar aquele último teste que a gente fez, aquele teste onde realmente insere os valores e tudo mais, e eu vou incluir aqui também as nossas categorias. Então, para incluir as categorias, eu tenho que persistir as categorias no banco de dados, vou persistir aqui, vou pegar as IDs, recebe. Na verdade, eu vou pegar diretamente as categorias, eu já vou pegar as IDs mesmo, já faço tudo de uma vez só, fica mais fácil para a gente.

**[00:54]** Aqui a gente pega o nosso model categoria, vector, vou criar 10 categorias, quantas você quiser, vou criar 10 categorias, isso daqui já me retorna um objeto, o que a gente pode fazer? Isso aqui pode ficar estranho, deixar dessa forma, ficar muito encadeado, então eu vou simplificar, na realidade, eu vou começar a variar aqui de categorias, para ficar mais bonitinho esse código, categorias mesmo, aqui eu utilizo o float, para pegar apenas a coluna ID, e como eu preciso de um array, eu vou transformar isso aqui para o array.

**[01:39]** Você pode debugar essa variável aqui, vai ver o que é que tem nela, vai mais ou menos aqui na hora da chamada, categorias, IDs, os IDs das categorias, no caso os IDs das 10 categorias que a gente persistiu no banco, e aqui no nosso D2 de entrada, a gente passa o nosso categorias, IDs, categorias, IDs, passando os IDs das categorias. Então, para a gente validar que realmente seria nossa tabela Pivot, a gente já tem esse teste lá na reposita, mas vamos persistir aqui também, ou seja, fazer essa validação aqui também, a gente utiliza aquele assert, database count, qual tabela? Na tabela de categoria general, quantos registros tem que ter?

**[02:29]** Tem que ter 10 registros, porque a gente cadastrou 10 categorias válidas, categorias válidas nesse general, a gente já criou esse relacionamento. Então, no banco tem que existir esse tanto de registros aqui. Modo teste, passou, beleza, simples. Agora, vou repetir essa mesma lógica aqui, eu até poderia jogar isso aqui naquele cerado, o nosso próprio teste case aqui, mas, como a gente está fazendo o bind desses caras aqui, eu estou jogando diretamente a implementação, vai dar alguns erros, então fica mais difícil. Então, o que a gente pode fazer? Vou duplicar esse método aqui e vamos trabalhar nisso. Poderia também testar aqui direto nisso, já que a gente já viu como funcionou, mas é importante você ter testes diferentes para situações diferentes, porque a gente tem uma situação onde realmente cadastra.

**[03:16]** Então, beleza, a gente já fez o cadastro só com gênero, passou, então está ok, a gente fez um cadastro só com gênero, outro cadastro com gênero, com categorias, mas aqui no geral está ok. Esse daqui, eu quero que ele estoura aquela exception, deixa eu só colocar um nome bem interessante para ele aqui, vou chamar ele de teste, em set, gênero, with, categories, IDs, invalid. Agora, a gente vai pegar categorias que não existem, ou seja, nesta rede de categorias aqui, eu vou colocar uma categoria que não existe para ele estourar justamente aquela exception, quando eu mando uma categoria que não existe, o que vai acontecer?

**[04:06]** Tem que estourar aquela exception, aquela notepad exception. Então, o primeiro que a gente faz aqui, vou falar que isso aqui a gente espera, vou colocar o nome do método aqui, aqui espera, expect, exception, vai ser o que a gente espera, também tem a notepad, exception, que a notepad é sempre da nós também. Beleza? Não vai estourar essa exception, se eu rodar, obviamente, não vai estourar, por quê? Porque a gente está passando apenas categorias válidas. Eu posso até tirar essas verificações aqui, porque neste momento aqui, ele tem que estourar uma exception, no nosso método de exercício, por isso que eu vou passar categorias inválidas.

**[04:54]** Como que eu passo categorias inválidas? Basta simplesmente fazer um array push aqui, array push, pega o nosso array de categorias id's, e vou incluir neste array, um valor fake, um fake id. Como eu incluí apenas um, ele vai estourar uma exception, ah, foi uma categoria e tal, que era uma categoria que não foi encontrada. Se eu colocasse várias categorias não encontradas, a nossa exception também estouraria, passaria a quantidade de categorias e tudo mais. Tem toda a pluralização da nossa mensagem de exception. Foda aqui, beleza. Estourou uma exception certinho, então isso é um ponto bem importante. Quando eu passo uma categoria que não existe, o nosso use case vai lá, no nosso repositório de categoria, verifica se não encontrou, se não encontrou, ele estoura a exception.

**[05:44]** E assim tem que ser. Você fala, olha, mandou para mim uma categoria que não está certa. E foda um 404 na cara do usuário. E tem que ser assim. Certinho. É para essa aula que não fica tão longa. Na próxima aula, o que é que eu vou mostrar? Vou mostrar como a gente faz aquele transect, validar se a escrita realmente está funcionando. Vai ser bem legal de fazer.

---

← [Iniciando com os testes de integração de usecase](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a01-iniciando-com-os-testes-de-integracao-de-usecase.md) · [Testes de integração testar as transactions](../m13-testes-de-integracao-usecases-de-generos/f338-m13-a03-testes-de-integracao-testar-as-transactions.md) →
