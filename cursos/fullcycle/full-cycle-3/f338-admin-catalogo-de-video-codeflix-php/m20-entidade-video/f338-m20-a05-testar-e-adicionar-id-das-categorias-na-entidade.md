---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entidade vídeo"
aula: 5
titulo: "Testar e adicionar id das categorias na entidade de vídeo"
duracao: "09:52"
status: transcrita
conteudo_id: 8205
video_id: "74d3a925-2bc4-4606-9188-6460c81f7120"
temas: []
---

# Testar e adicionar id das categorias na entidade de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entidade vídeo](f338-m20-entidade-video.md)

← [Testar atributos da classe e usar o objeto de valor de uuid](../m20-entidade-video/f338-m20-a04-testar-atributos-da-classe-e-usar-o-objeto-de.md) · [Testar e adicionar id dos genres na entidade de vídeo](../m20-entidade-video/f338-m20-a06-testar-e-adicionar-id-dos-genres-na-entidade-de.md) →

## Transcrição

**[00:00]** A nossa entidade de vídeos aqui, ela tem muitas questões que a gente tem que trabalhar nelas, ou seja, tem muitas propriedades lá, muitos atributos. Então, um deles que a gente vai trabalhar agora é justamente, porque a nossa entidade de vídeo aqui, ela vai carregar o ID das categorias que está relacionado, vai carregar também o ID dos journals, cast members, ou seja, todas aquelas outras entidades que a gente já fez antes, a gente vai utilizá-las agora de alguma forma aqui, ou seja, pelo menos o ID delas, a referência daquela entidade. Então, a gente vai utilizá-las aqui agora. A gente já fez algo semelhante no nosso módulo de journal, foi bem importante, e é isso que a gente vai fazer agora. Então, eu vou criar um novo teste aqui, o nosso video image test, justamente para adicionar um atributo, como eu já defini o atributo que a gente tem que ter, este vértice, então atributo, método e tudo mais.

**[00:48]** Eu poderia receber esses valores no consultor, seria uma alternativa, você receberia um array com todos os valores, mas eu posso ter um método que adicione isso para mim automaticamente, ou seja, adiciono um por um. Eu vou criar aqui um teste, add categories, vídeo, colocar aqui o vídeo, a gente já está no teste vídeo, então fica meio redundante, lembrando do conceito do, não da arquitetura do livro plain code, optimize, ele bate muito nessa tecla, a gente tem muita essa mania, a gente já está dentro de uma classe que se chama vídeo e coloca ainda a assinatura do método com o nome de vídeo, então não faz tanto sentido.

**[01:37]** Então aqui, o que a gente vai fazer, eu vou ter a entidade normal, vou criar uma entidade tranquila, do jeito que a gente criou aqui, e eu vou definir que a nossa entidade, vídeo, vai ter um método chamado addCategory, ou seja, adicionar a categoria, e nele vai ter um parâmetro chamado categoryId, onde a gente passa o id da categoria que é para adicionar. Eu vou gerar esse id sendo um id, mas pode ser qualquer valor, porque a ideia é simplesmente receber um string, mas eu vou gerar aqui um valor real, vocês estão vendo que eu gero um id real, esse é o id da categoria, idCategory.id, e eu venho aqui e passo esse valor. Se eu rodo aqui, obviamente vai falhar, falhou, e agora eu vou lá então na nossa entidade de vídeo e criar então nosso addCategory.

**[02:31]** Então vejam o que eu estou falando aqui, eu vou passar um parâmetro, cujo nome é este, e esse parâmetro serve do tipo string, se eu rodar agora, simplesmente vai passar, mas lembrando que o nosso próximo teste que eu vou fazer, para verificar se a gente adicionou, ele vai falhar. Se eu rodo aqui de novo, beleza, já não falha, mas não está funcionando. Eu já posso fazer funcionar, bem simples, a gente já fez isso lá no nosso modo de general. Então aqui eu vou criar essa propriedade fora do construtor, vai ser um array, infelizmente não me permite, vou colocar um array de string dessa forma, para que nossa categoria id, depois de full vai ser um array vazio, legal.

**[03:40]** Então quando eu mando essa nota adicionar aqui, o que eu já vou fazer é passar o próximo teste, que é quando a gente verificar se esses valores realmente estão aqui. Eu passo aqui um disso, categoria id, e vou abrir um array push também, eu passo um array push, este, vou fazer um array push no categoria id, adicionando este novo array de aqui, só isso. Se você quiser fazer o teste falhar, o nosso próximo teste, é isso que a gente vai fazer. Eu vou agora pegar, para verificar se realmente funciona essas categorias, passo aqui um disso, o nosso chartCount, como eu adicionei apenas uma, vou adicionar duas vezes, não tem problema, enquanto que a gente espera que tenha uma categoria no nosso vídeo, e aqui eu passo um intervalo, ou seja, as categorias do vídeo, como a gente utilizasse o trait aqui, método de magic trait, e a gente deixou esse cara como proteger, então eu consigo ter acesso a categoria id.

**[04:46]** Então logo a gente vai ter um registro lá, e não zero, porque o meu valor é de full. A gente pode fazer até um antes e um depois, antes tem um zero, quando adiciona, passa a ter um, roda aqui, e falhou, vamos ver porque, porque, porque, aqui, falhou, porque atual tem zero, e esperado um, obviamente porque eu comentei aqui, o propósito, roda de novo, e passou, e só para deixar esse cara aqui um pouco mais complexo, vou adicionar mais outro, ou seja, adicionando a mesma categoria, só para fazer mesmo, e agora a quantidade tem que ser 2, para testar que quando eu adiciono mais de uma, realmente está funcionando, se realmente está incrementando, a gente acredita que sim, mas não tem dúvida, maravilha.

**[05:43]** Eu já vou então criar o nosso que remove, vou criar aqui, vou colocar aqui esse método, agora, test, remove, categoria id, vou colocar aqui categoria id, e aqui também, a gente vai trabalhar apenas com a referência, com a id da categoria. Vou botar aqui um id, aleatório, cria a nossa entidade, adiciona aqui, não vou verificar a quantidade, que a gente já verificou, vou adicionar uma vez apenas, ou duas, tanto faz, e agora eu coloco a nossa entidade, vai ter um método lá, formado, não diz entity, esse método tem que ter na entidade, entity, formado, remove, categoria.

**[06:35]** Esse fenômeno que eu também não estou gostando, na verdade, categoria, eu não estou passando a categoria em si, eu estou passando o id dela, vou deixar o nome bem diferente. Agora sim, vai quebrar o teste ali, mas a gente vai corrigir isso, coisa fácil. Bem que a gente tem categoria, dou um ctrl d, e mudo para a categoria id, vai dar o teste novo e vai ver que continua ok. Agora sim, ficou mais coerente, embora o parâmetro aqui também está bem coerente, mas é interessante assinar todo do método o nome realmente do que eu estou fazendo, a gente está adicionando apenas o id da categoria. Ok, vamos continuar a minha explicação então, estou falando que lá tem um método chamado removeCategorId, e se você quiser também deixar removeCategor, tanto faz, porque eu me incomodei. Eu vou falar que ele tem um parâmetro chamado CategorId, vou fazer uma verificação antes aqui, antes de remover, como eu adicionei duas vezes, criei a categoria, assiste, criei o nosso vídeo, adicionei duas categorias ao vídeo, ele tem dois, vai ter dois, a gente já fez o teste, está ok.

**[07:39]** Mandei remover, depois que eu remover, remover no caso, estou usando a mesma categoria, vou colocar aqui um valor diferente, vai ter duas categorias diferentes, vou passar um outro id, aí eu tenho que ter apenas uma, eu poderia ter um clear para limpar todas, enfim, removeCategorId, está dando errado realmente porque esse método não existe, a gente vai criá-lo agora, vamos criar, eu chamo ele de remove, o nome do parâmetro que a gente definiu lá está certinho, e para remover, a primeira coisa que a gente faz, exatamente como a gente já fez nos outros modos, primeiramente eu vou encontrar nesse nosso array aqui, o índice, ou seja, a categoria que bate com a categoria que a gente recebeu com o id, vou fazer com o array, search, vou passar o array e o que eu quero encontrar, ok.

**[08:43]** Esse array search me retorna o id, mas aqui na realidade é o contrário, o array search, o primeiro parâmetro é o que eu quero encontrar e o segundo é o array, errado, eu quero encontrar o id, ou seja, a categoria que bate com este valor, neste array de categorias, perfeito. Isso que me retorna o índice que encontrou, logo, eu passo um exemplo aqui, um índice, categorizeId, no índice que acabou de encontrar, e para remover, simplesmente faço um set, obviamente existem outras formas de fazer isso, eu estou usando a forma mais simples, aí a gente poderia passar uma opção de caldeira, aí tem várias opções, aí é questão de implementação em si, e agora a gente vai validar se está certo, inclusive, eu podia, não só podia, vou fazer o teste falhar, né.

**[09:36]** Volto aqui, tento falhar, falhou, vou vir aqui agora, faço a nossa implementação, vamos ver se ela realmente funcionou, e passou, lindo, maravilhoso, deu certo, e agora para os nossos próximos artigos.

---

← [Testar atributos da classe e usar o objeto de valor de uuid](../m20-entidade-video/f338-m20-a04-testar-atributos-da-classe-e-usar-o-objeto-de.md) · [Testar e adicionar id dos genres na entidade de vídeo](../m20-entidade-video/f338-m20-a06-testar-e-adicionar-id-dos-genres-na-entidade-de.md) →
