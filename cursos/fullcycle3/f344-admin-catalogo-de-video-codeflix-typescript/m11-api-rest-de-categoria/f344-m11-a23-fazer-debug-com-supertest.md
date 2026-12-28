---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "API Rest de Categoria"
aula: 23
titulo: "Fazer debug com supertest"
duracao: "03:27"
status: transcrita
conteudo_id: 11763
video_id: "5358acce-53c3-4156-9031-2b0ee353352c"
temas: []
---

# Fazer debug com supertest

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [API Rest de Categoria](f344-m11-api-rest-de-categoria.md)

← [Criando end to end para criação de categorias](../m11-api-rest-de-categoria/f344-m11-a22-criando-end-to-end-para-criacao-de-categorias.md) · [Configuração para recriar tabelas a cada teste end to end](../m11-api-rest-de-categoria/f344-m11-a24-configuracao-para-recriar-tabelas-a-cada-teste.md) →

## Transcrição

**[00:00]** Salve, Deus! Beleza? Continuando essa saga que nós construímos, faça de mim, do catálogo. Nessa aula, eu quero mostrar uma dica bem simples, mas muito valiosa em relação a debugs ali com o super teste. Porque quando... A gente já tem aqui o cenário ali totalmente testado, com a categoria, já estava tudo ok. Então, os testes passaram de primeira, mas a gente sabe que no mundo real não é assim. E você vai acabar delimitando a entrada da chamada HTTP, vai colocar status code, como está ali a resposta, e você não consegue saber o que está acontecendo. E você vai executando os testes e fica improdutivo, você perde muito tempo para poder debugar o que está acontecendo no final das contas.

**[00:50]** Então, eu quero mostrar nessa aula como a gente pode ser mais produtivo com o super teste. Então, vamos lá para o VS Code. Pegando aqui o caso, por exemplo, do 4.2.2. Se eu coloco aqui um 400, todos os testes vão falhar. Ele vai falar ali, estou esperando aí um 400, mas veio um 4.2.2, todo tipo de teste aqui vai falhar. Mas como que eu avaliaria aqui, às vezes, a resposta também? A gente aprendeu aqui embaixo que dá para poder fazer um await no request e pegar a response. Aí você tem que ficar mudando o código, isso é bem complicado. Então, aqui a gente vai fazer o seguinte, eu vou comentar o que eu tenho, porque senão ele vai ficar mostrando um erro ali.

**[01:45]** Ou eu posso fazer antes aqui, não precisa nem comentar, mas a gente vai colocar um expect, passando um callback e fazendo um console.log do REST. Então, eu tenho acesso à minha response, que é a response retornada. Então, se eu quiser pegar somente o bore dessa response, para poder ficar um pouco melhor, pronto.

**[02:30]** Nesse caso, eu tenho que colocar ele antes do expect que deu erro. Essa aqui é a forma mais produtiva. Se você tiver acesso ao request, aí faz o próprio console.log no bore ou qualquer outra informação. Mas aqui, nesse caso, se ele estiver dando erro no status code, aí você faz o expect na linha anterior. Então, isso aqui é muito importante, porque, com certeza, na hora que você estiver reproduzindo isso aqui, você vai ter erros, não é? Se você vai ter erros, você vai ter erros. E fazer o debug disso tem que ser produtivo.

**[03:18]** Então, já está definido isso aqui. Vamos mandando brasa aí nos outros testes em different, pessoal. É isso aí e até a próxima.

---

← [Criando end to end para criação de categorias](../m11-api-rest-de-categoria/f344-m11-a22-criando-end-to-end-para-criacao-de-categorias.md) · [Configuração para recriar tabelas a cada teste end to end](../m11-api-rest-de-categoria/f344-m11-a24-configuracao-para-recriar-tabelas-a-cada-teste.md) →
