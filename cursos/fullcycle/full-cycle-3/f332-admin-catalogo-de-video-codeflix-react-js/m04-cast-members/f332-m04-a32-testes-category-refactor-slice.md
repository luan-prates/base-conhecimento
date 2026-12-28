---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - React.js (Front-end)"
modulo: "Cast members"
aula: 32
titulo: "Testes-category refactor slice"
duracao: "06:42"
status: transcrita
conteudo_id: 9638
video_id: "b2822093-e056-4f84-adf9-18b71999f817"
temas: []
---

# Testes-category refactor slice

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - React.js (Front-end)](../f332-admin-catalogo-de-video-codeflix-react-js.md) › [Cast members](f332-m04-cast-members.md)

← [Testes-category create error](../m04-cast-members/f332-m04-a31-testes-category-create-error.md) · [Testes category edit](../m04-cast-members/f332-m04-a33-testes-category-edit.md) →

## Transcrição

**[00:00]** Fala pessoal, como é que vocês estão? Espero que você esteja bem. Eu estou muito bem, seja muito bem-vindo, seja muito bem-vinda a mais uma das nossas aulas. Para você que me conhece, para você que não me conhece, meu nome é Vitor Alencar, eu sou engenheiro de software com mais de 10 anos de experiência, atualmente trabalhando e morando aqui em Berlin, na Alemanha. mandar continuidade aqui aos nossos testes, né? Uma das coisas que eu queria fazer antes da gente continuar, né? Porque basicamente tá faltando uma página pra gente testar e essa página vai ser bem rapidinho também. Mas antes que a gente chegue lá, eu queria aproveitar esse momento que a gente já tá fazendo aqui, mais ou menos que uma refatoração, né? A gente tá preparando ali os nossos testes, tem muita coisa que na verdade a gente não está mais precisando e aqui que é interessante a gente deletar do nosso projeto. Então eu queria pegar esse momento rapidamente para gente fazer essa limpa para que o nosso, a nossa porcentagem de linhas cobertas também seja influenciada. Então é muito importante quando a gente chega nesse momento de aplicação que a gente pare, analise o que a gente está tendo dentro da nossa codebase para que a gente não fique ali com código que não está sendo utilizado e para deixar o nosso projeto sempre atualizado e sempre em dia.

**[01:22]** Dito isso, uma das coisas que a gente pode fazer agora é retornar ali no nosso Category Slice, por exemplo, e ver todas as funções que a gente não tá mais utilizando e como elas vão influenciar no nosso teste, beleza? tá ok, falta o edit category que a gente vai testar e como vocês sabem é muito parecido com os testes que a gente tava fazendo já aqui dentro do do nosso dentro do nosso create category também, a única diferença aqui e aqui que vai tá o ponto de dificuldade vai ser que a gente tem o user effect então esse user effect aqui ele tá vendo se eu tenho ou não a categoria que ela está me retornando, e aí sim ele está performando esse Set Category, tá bom?

**[02:11]** Então, a gente vai vir aqui. Antes disso, eu queria vir aqui no nosso Slice, olha só, tem muita coisa aqui que a gente não está utilizando, né? Então, eu queria tomar esse tempo rapidamente para a gente vir aqui e apagar todas essas coisas antes da gente continuar, tempo rapidamente para a gente vir aqui e apagar todas essas coisas antes da gente continuar para que a gente não precisa estar lidando com elementos que não precisam estar na nossa aplicação. Dito isso, vamos aqui, já estou aqui dentro do nosso Store, por exemplo, e a primeira coisa que eu posso fazer aqui é dentro do nosso root reducer, eu posso deletar, olha só que beleza, agora a gente só tem as API slices, tá certo? Com isso eu vou organizar os meus imports Que esse atalho do VS Code vai deletar todas as importações que não estão sendo utilizadas Eu vou salvar E agora dentro do meu category slice Olha só, a gente vai vir aqui e vai começar uma deleção em massa Primeira coisa, a gente está utilizando esse category aqui, tá?

**[03:04]** E esse category não está sendo utilizado mais em local nenhum. Então, é muito fácil da gente vir aqui e fazer essa deleção. Também é fácil da gente vir aqui e deletar esse estado inicial. Não estamos mais precisando deles, tá? Outra coisa que a gente não vai mais precisar do nosso slice em si tá esse catégorico aqui ele não tá sendo utilizado né gente utilizou logo nas primeiras aulas para gente tem uma noção de como criar esses elementos né antes de adicionar API e agora que a gente já tem a P que nós para gente já não precisa mais dele então eu vou vir aqui e vou deletá-los também logo em seguida esses seletores eles não estão mais sendo utilizados e consequentemente esse return statement também não precisa mais tá aqui por último não menos importante tem mais algumas Actions que a gente pode estar aqui deletando.

**[04:07]** E fora isso, uma das coisas que a gente pode estar fazendo para finalizar aqui agora é deletar esses elementos aqui também que a gente não está importando mais. Com isso eu vou salvar, vou esperar os meus testes aqui. Agora que a gente tem teste bom aqui, a gente pode ver na hora se deu alguma coisa errada ou não Nossos testes passando Eu quero voltar aqui E ver a diferença que eu fiz Ao deletar todos esses elementos aqui Que não estavam sendo testados E olha só Antes eu tinha 73.52% E agora eu tenho 95% de teste Só porque eu me livrei de código antigo Então por isso que é bom a gente sempre tirar um tempinho E agora eu tenho 95% de teste, só porque eu me livrei de código antigo. Então por isso que é bom a gente sempre tirar um tempinho, fazer essa prática de estar sempre limpando a casa, para que a gente possa vir aqui. E de fato, o único item que não está sendo testado aqui agora é a única das funções que a gente não utilizou ainda dentro dos nossos testes, mas que a gente vai utilizar agora, que é o TakeCategoryMutation.

**[05:06]** Então quando a gente vai utilizar agora, que é o Take Category Mutation. Então, quando a gente estiver entrando ali dentro do Edit, que a gente chamar essa função, a gente vai estar cobrindo 100% do nosso Slice e com isso a gente vai ter uma cobertura de teste mais do que excelente, mais de 90%, beleza? Esses testes aqui, essas bifurcações, a gente nem precisa testá-los, mas caso você estiver interessado, é simplesmente testar se os parâmetros aqui existem, se eles estão sendo passados, tá? Se eu voltar aqui dentro do meu teste, você vai ver que essa é a única parte em vermelho, e é simplesmente por conta dessa função, tá? Que nem está sendo tão importante assim, mas olha só, a gente passou ali de ter um slice praticamente não testado pra ter um slice que agora o único arquivo que não tá sendo testado já tem cinquenta por cento de cobertura de testes, beleza? Então, com isso a gente já tem tudo que precisa partir pra próxima e fazer o nosso teste final do nosso edit category, com isso a gente vai ter basicamente todo o nosso crude já testado e no final a gente vai retornar até para os testes aqui que estão faltando.

**[06:07]** Para a gente conseguir o máximo, mais próximo de 100% possível. E com isso a gente vai ter uma confiança no nosso código muito mais alto. Beleza? Então é isso galera. Essa aula foi rapidinha, mas eu espero que você tenha gostado. Se ficou alguma dúvida, não deixe de me mandar. Tá bom? Vou ficar muito feliz de receber todas as suas dúvidas. Me adicione em todas as redes sociais pra quando você quiser mandar essas dúvidas. Você vai me achar em todos os locais como vitormlk. Me adiciona lá, tá bom? Eu vou ficar muito feliz de responder você. Eu vou ficando por aqui, mas eu vejo você na próxima. Até mais.

---

← [Testes-category create error](../m04-cast-members/f332-m04-a31-testes-category-create-error.md) · [Testes category edit](../m04-cast-members/f332-m04-a33-testes-category-edit.md) →
