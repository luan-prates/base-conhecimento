---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Trabalhando com Genre"
aula: 15
titulo: "Teste Gênero Lista 2"
duracao: "09:56"
status: transcrita
conteudo_id: 9917
video_id: "4ab45b7b-a758-4ce2-b476-3f831f22827c"
temas: []
---

# Teste Gênero Lista 2

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Trabalhando com Genre](f332-m05-trabalhando-com-genre.md)

← [Teste Gênero Lista 1](../m05-trabalhando-com-genre/f332-m05-a14-teste-genero-lista-1.md) · [Video types](../m06-videos/f332-m06-a01-video-types.md) →

## Transcrição

**[00:00]** Fala galera, como é que vocês estão? Eu espero que vocês estejam muito bem. Eu estou muito bem, seja muito bem-vindo, seja muito bem-vinda a mais uma aula aqui. Galera, pra você que me conhece, pra você que não me conhece, prazer, meu nome é Vitor Lenhard, sou engenheiro de software com mais de 10 anos de experiência, atualmente trabalhando e morando aqui em Berlim, na Alemanha. E vamos dar continuidade, pessoal, à fase de teste do nosso molde de gênero. A gente fez aqui juntos a primeira parte da página de listagem, que era a última página que estava faltando pra gente cobrir o crude do nosso módulo de gênero. E a gente fez metade dos testes, a gente chegou em 55 ali, mas eu quero sempre deixar os nossos arquivos ali verdinhos, então a gente tem que testar o máximo possível. E agora a gente vai cobrir o resto das funções pra que a gente consiga tratar tanto a parte de filtragem como a parte também de deleção, o sucesso e o erro dessa página.

**[00:52]** Tá bom? Então vem aqui comigo, a gente vai dar uma olhadinha no que ficou faltando na última aula. Olha só, a gente tá aqui no coverage e tem algumas funções que a gente vai tratar, tem algumas funções que a gente não vai tratar tanto. Então, vamos dar continuidade nos nossos testes, tá bom? E o próximo eu quero que lide com o meu page change, tá certo? Então, igual como a gente fez nos outros módulos, eu vou trazer esse teste pra cá, primeira coisa. E aí a gente vai fazer o seguinte, primeiro a gente vai renderizar o nosso gênero aqui. E aí, o que eu vou fazer é simplesmente, eu vou esperar que os elementos estejam na página, então eu vou até limpar isso aqui por enquanto, porque não faz sentido.

**[01:37]** Eu vou esperar que os elementos estejam na página, então olha só, eu tenho um item aqui que deve coincidir com o meu mock. Então, eu vou vir aqui na minha resposta, olha só, exatamente o name que tá dentro da minha resposta de gênero, tá bom? Então, eu vou esperar que ele esteja na página, quando ele estiver na página, a gente começa a tratar ele, que é o que? Eu vou clicar no botão de próxima página, e a gente já viu que ele tá aqui nesse keyboard arrow right icon. Então, esse é o ID que o material.py provém pra gente. Logo em seguida eu vou clicar nesse botão, pra ele de fato mudar a página. Então, ao clicar nesse botão, deixa eu vir aqui mais pra perto, o que que vai acontecer? A gente vai mudar pra página 2, e aí eu espero que o elemento que esteja na minha página agora, seja o elemento da página 2.

**[02:32]** E aí, esse elemento, ele tá aqui com o mesmo nome, só que com o número 2, porque na página aqui do meu response page 2, que a gente criou, eu criei esse mock aqui pra gente tratar ele, a única diferença que eu coloquei foi o ID 2 e o nome 2. Beleza. Então, vamos ver agora se o nosso teste vai estar passando. E aí, tudo passando direitinho, vou vir aqui no meu coverage, e agora o nosso handle, um page change, tá coberto. Beleza. Agora, o que a gente pode vir fazer? A gente pode fazer aquele tratamento do filter, né? Então, a primeira coisa que eu posso fazer aqui, eu vou trazer esse filter change pra cá.

**[03:22]** E aí, a gente vai renderizar a nossa lista, como sempre. O próximo passo, de fato, é esperar que esse elemento esteja na página, e aí a gente tem o nosso input, que a gente vai pegar pelo nome ali do placeholder text, então aqui, no caso, eu vou ter esse input vindo do meu screen.getByPlaceholderText, que é justamente o texto ali do campo de busca. Aqui, eu vou modificar ele, tá? Aliás, eu vou modificar esse elemento de change completamente, aqui eu vou colocar exatamente o nome do elemento que deveria aparecer na página, por quê? Porque agora eu só preciso esperar que ele chame um progress bar, né? Que a minha barra de carregamento apareça, que aí a gente já consegue tratar aqui, olha, eu ativei minha busca, né?

**[04:15]** Então, com isso, a gente cobre pelo menos mais da metade da função de busca também, a parte mais importante. Beleza, olha só, perfeito. Aí, agora, a gente pode partir pra um próximo teste, a gente pode partir agora pra ver se a gente vai, de fato, conseguir deletar esses elementos, isso é muito importante ali, a parte de deleção, ela chama diretamente aqueles elementos dentro do nosso slice, né? Então, pra isso, vamos vir aqui e adicionar também o teste pra deleção. Pra isso, eu vou vir aqui, adicionar a minha função, o meu assertment, né? Que é a minha função de teste, que vai ser, ele deve lidar com a deleção de gênero quando ela for sucesso.

**[05:05]** Então, pra isso, vou vir aqui, e aí, logo em seguida, a gente renderiza com todos os nossos providers o nosso componente, a gente vai dar o mesmo weight aqui, tá? Então, eu preciso esperar pra que esses elementos estejam na tela, e eu vou esperar pra que esse elemento esteja aqui, seja encontrado na tela. Não só isso, eu vou também procurar os botões de deletar, tá? E aí, eu vou utilizar esse getAllByTestID, ou seja, eu vou pegar todos os botões de deleção, vou pegar o primeiro, clicar nele, e aí, eu vou dar o meu await for, e eu vou esperar que esse elemento não esteja mais no documento. Na verdade, o que eu vou esperar é a mensagem lá, que o gênero foi deletado.

**[05:52]** Então, aqui, eu vou pegar essa mensagem, e eu espero que essa mensagem esteja presente no documento. Vamos salvar, vamos dar uma olhada se vai dar tudo certinho, se vai dar tudo ok. Beleza, o nosso teste está passando tranquilamente. Vou vir aqui, atualizei, e olha só, a parte de renda de deleção, com sucesso. Agora, a gente vai fazer a parte final, que é a parte de erro. Então, vamos vir aqui agora comigo, e a gente vai criar o teste para o caso de erro. Então, aqui, a gente vai ter o mesmo teste, como a gente fez das últimas vezes, tá bom? Onde a gente vai, primeiramente, trazer o servidor para cá, a gente vai interceptar essa requisição dentro do teste, e agora, eu vou forçar que eu retorne o caso de erro. Então, para isso, eu vou vir aqui, e aí, aqui dentro, ele já, o compiler já me, de tanto eu repetir, eu acho que ele já supôs que é isso que eu queria.

**[06:46]** Então, basicamente, a gente vai interceptar esse delete, a gente vai renderizar o nosso componente, de mesma forma, esperar que os componentes estejam na tela. Depois, a gente vai esperar que o botão de deleção seja clicado, e aí, a gente espera uma mensagem. E essa mensagem, aqui, ela não está correta, né? Na verdade, seria essa mensagem aqui. A gente pode conferir isso na nossa listagem. Então, a gente, list. E aí, a gente vai ver que ela está correta. Vou salvar. A gente vai vir aqui na parte de testes, tá bom? Nosso terminal. E agora, depois disso, todos os testes estão passando. E a gente tem aqui, de fato, o nosso terminal.

**[07:31]** Então, a gente vai ver que ele está correto. E a gente tem aqui, de fato, já mais de 90% de cobertura de teste das nossas funcionalidades. Vamos dar uma olhadinha aqui no módulo em si. Então, aqui dentro do January, a gente já tem quase todo ele sendo testado. Acho que só falta mesmo aqui no Slice. Se a gente quiser tratar aqui algum parâmetro de é ativo, é inativo. A gente pode fazer isso da mesma forma ali na listagem. Então, dentro da listagem, caso você queira, a gente pode vir aqui e passar um parâmetro a mais que vá refletir se eu estou trazendo um gênero que está ativo, que ele está inativo, ali na parte de busca.

**[08:25]** Então, aqui na listagem, eu sei que o que a gente faz aqui com o meu hook, eu posso passar mais uma opção aqui para a minha query, que ela vai esperar que esse isActive ou inActive está ativado ou não. E com isso a gente consegue testar essa parte, tá bom? Mas, para esse vídeo não ficar muito grande, a gente vai ficando por aqui. A gente já está com cobertura muito boa, 96%, 96.29% de cobertura. E a gente vai limpar ali mais um pouco na frente só essas partes que estão faltando. Quando a gente fizer um refactorzinho já no final do próximo módulo, a gente junta tudo e faz tudo de uma vez. Porque da mesma forma que a gente esteve para categorias e para o nosso outro módulo, a gente vai ter exatamente aqui o gênero e o próximo módulo são um pouco parecidos.

**[09:21]** Então, no final deles a gente junta tudo e deixa tudo padronizado, beleza? Então galera, é isso. Eu espero que você tenha gostado. Me fala aí se ficou alguma dúvida, se você quer ver mais testes, inclusive. A gente vai evoluir eles ainda, mas me fala aí se estiver faltando alguma coisa. O feedback de vocês é muito importante, eu fico muito feliz com todos vocês. Falam comigo e trazem o feedback que vocês estão tendo. É muito importante para mim, é muito importante para você. Não deixem de mandar isso, por favor, tá bom? Eu vou ficando por aqui e eu vejo você no próximo. Até mais!

---

← [Teste Gênero Lista 1](../m05-trabalhando-com-genre/f332-m05-a14-teste-genero-lista-1.md) · [Video types](../m06-videos/f332-m06-a01-video-types.md) →
