---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "GraphQL"
aula: 6
titulo: "Criando resolver para Category"
duracao: "10:15"
status: transcrita
conteudo_id: 9886
video_id: "52a3901d-b0a9-4aff-9c86-1e7a528ae4d7"
temas: []
---

# Criando resolver para Category

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [GraphQL](f316-m04-graphql.md)

← [Gerando esqueleto de nossa aplicação](../m04-graphql/f316-m04-a05-gerando-esqueleto-de-nossa-aplicacao.md) · [Persistindo Category via Playground](../m04-graphql/f316-m04-a07-persistindo-category-via-playground.md) →

## Transcrição

**[00:00]** Bom pessoal, agora vamos lá mexer na nossa aplicação, tá? O que eu vou fazer aqui somente para você saber? Vou fechar isso aqui, por enquanto. Ignore esses vermelhinhos aqui, como eu falei para vocês, tá? É loucura, realmente, do Visual Studio Code, que ele não está atualizando. Somente para eu não ficar misturando esse server na raiz eu não gosto eu vou criar uma pastinha que chamada cmd barra grefg uel server chamar de cmd barra chamar vai de cmd barra server aqui pra mim vou jogar esse server aqui dentro. Legal? Só para a gente deixar esse cara bonitão.

**[00:46]** E olha aqui. O Visual Studio conseguiu, inclusive, atualizar aqui. Até parou de ficar tudo vermelho. Então, o que eu vou fazer, pessoal? A gente sabe que o que está nessa pasta Graph é tudo referente a GraphQL. Legal? Agora, eu tenho que pensar o que é dentro da minha aplicação. Então, eu vou criar aqui uma pasta chamada internal. Dentro dessa pasta internal, eu vou criar uma pasta chamada de database. E dentro dessa pasta de database, adivinha só o que eu vou criar. Adivinha só. Eu vou criar um arquivo chamado category. Opa. C category.go e dentro desse category.go adivinha só o que eu vou criar eu vou criar uma struct aqui ó um type chamado category chamado categoria tá ela é interessante porque a extracção no gol ela acaba sendo muito semelhante a uma classe né quando a gente está trabalhando com orientação objetos e como eu vou trabalhar direto com o banco de dados eu vou colocar aqui um bebê tá sql bebê o que isso significa significa que eu vou ter todas as interfaces para trabalhar com banco de dados aqui.

**[02:07]** Mas também, para facilitar um pouco a nossa vida, eu vou colocar um id, que é uma string, eu vou colocar aqui um name, que é uma string, e uma description, que é uma string aqui para a gente. O que isso vai facilitar a nossa vida? Vai fazer com que agora eu possa criar, por exemplo, o meu método create. Eu só vou criar uma espécie de um construtor agora aqui. Eu vou dar um new no category, para toda vez que eu criar uma categoria, eu poder passar a minha conexão com o banco de dados. Então vai ficar dessa forma aqui. Func, new, category, onde eu passo o meu banco de dados tá vendo passo banco de dados retorno aqui a minha categoria tá a se você ainda não está acostumado com ponteiros relaxa com isso não vai fazer diferença no nosso caso mas basicamente eu tô falando que ele vai retornar um apontamento na memória da minha aplicação do do meu computador, aonde está o valor de categoria.

**[03:10]** Mas relaxa com isso, tá, galera? E agora eu vou criar o meu método de create. O meu create aqui vai ser um método atachado a essa minha struct de categoria, que vai fazer o seguinte, vai inserir no banco de dados, tá? O nosso... A nossa categoria. Legal? Então, como que eu vou fazer aqui? Vamos ver se o meu copilot me ajuda. Mas, ó, ele me ajudou um pouco, mas eu quero diferente ainda esse create. Eu quero que esse meu create, ele tenha um name, que vai ser uma string, ele tem um name que vai ser uma string e uma description que vai ser uma string que ele vai retornar e ele vai retornar pra mim uma category e ele vai retornar também um erro tá porque eu vou retornar a categoria porque eu vou ter o id da categoria que eu vou ter que criar legal então é basicamente isso tá então quando eu coloco uma função entre parênteses aqui com o nome da minha categoria que significa que isso é um método legal e agora o que eu vou fazer eu vou colocar e de dois pontos igual e ui de ponto new ponto string e eu vou importar isso aqui de um pacote da google chama a github.com barra google barra uuid isso aqui vai gerar aqueles a aides nexon únicos aqui pra gente e agora com isso tá com como eu já acabei fazendo a geração automática de um id agora eu tenho que apenas dar um exec inserir no banco de dados tá a essa

**[04:53]** informação com id o name e o description então vamos lá vou dar um exec aqui pra gente e vamos rodar aqui o o nosso Copilot inclusive me ajudou um pouco aqui, tá? Deixa eu até deixar aqui para a gente ficar um pouco melhor aqui. O que isso significa, galera? Eu estou dando c.db, ou seja, eu estou acessando esse db que tem a minha conexão, exec, insert into categories, id, name, description, para substituir aqui para mim o 1, 2, o 3, que vai ser esse id, o name e o description, para substituir aqui para mim, 1, 2, 3, que vai ser esse id, o name e o description. Legal? E agora, eu vou verificar se não deu nenhum erro. Como que eu verifico? If error é diferente de new, ele vai retornar uma categoria em branco e o erro para a gente. Agora, caso tenha dado tudo certo, eu quero retornar uma categoria novinha, bonitinha, com o id, com o name e com a description.

**[05:50]** Então, vamos lá. Olha só. Então, eu vou retornar uma categoria que tem o id, que foi gerado, que tem o name, que tem a description, e o erro aqui é em branco. Legal? Por quê? Porque não deu nenhum erro. Então, quando tem erro, categoria em branco e retorna o erro. Quando não tem erro, retorna a categoria com erro em branco. Legal? E agora, eu estou feliz e contente. Aqui, a gente acabou de criar esse camarada. Então, vamos pensar o seguinte. Para que eu consiga fazer isso funcionar, eu preciso dar um jeito de, quando eu estiver aqui no meu GraphQL, quando eu estiver aqui no meu Graphivo, esse meu category DB, que mexe com o banco de dados, para inserir aqui.

**[06:51]** Mas como é que eu injeto esse category DB aqui? Legal? Como que eu faço isso? Agora que fica interessante. Se você perceber, essa mutation resolver aqui, o que ela é? Ela é uma struct que recebe resolver. O que é esse resolver? Olha só, vamos nessa. Se você for aqui, resolver.go, ela é só uma struct vazia, está vendo? Olha só. Então, eu tenho esse resolver e eu tenho o nosso esquema resolver aqui Esse mutation e o query resolver Legal? Eles são É como se eles estivessem estendendo O nosso resolver que está em branco Então o que eu vou fazer aqui?

**[07:40]** Aqui eu vou injetar a dependência Desse meu resolver Então eu vou colocar assim ó categoria db é igual a data base ponto categoria então agora o que vai acontecer quando eu quiser aqui em cima acessar o meu banco de dados eu vou Então, como que vai ficar aqui nesse caso para a gente conseguir trabalhar com esse nosso resolver? Basicamente, vai ficar da seguinte forma aqui. Eu vou pegar, vou colocar aqui category, vírgula error, dois pontos igual a R, que é o nosso resolver. Ponto category DB.

**[08:30]** Isso só está funcionando porque eu injetei ele aqui, né? Category DB, ponto create. E agora aqui eu vou passar o nome e a description aqui para mim. Legal? Como a description está sendo obrigatória, eu vou colocar um asterisco aqui. E de boas aqui para mim. Não está sendo obrigatório, vou colocar um asterisco aqui e de boas aqui para mim não está sendo obrigatório eu não preciso ter essa referência e agora, se tiver um erro eu retorno o erro aqui para mim caso eu não tenha um erro adivinha o que eu preciso fazer eu preciso retornar esse model category que esse model category não é o que a gente criou. É o que foi gerado automaticamente para a gente, aonde? Cadê? Espera um pouquinho. Não é esse. Model que foi gerado automaticamente para a gente, pelo aquele esqueleto.

**[09:19]** Que é esse cara aqui. Então, o que eu vou fazer nesse momento? Eu vou fazer o seguinte, eu vou criar um novo Model Category e retornar aqui para a gente. Model Category vai ter o ID, o Name e a Description que foi criada aqui. Então, olha só que interessante, pessoal. Pelo fato de eu ter injetado essa nossa Category IDB no nosso resolver aqui, eu consigo acessá-la aqui para a gente. E uma vez que eu consigo acessá-la, eu consigo criar ela no banco de dados e depois retornar o resultado no formato que o GraphQL, aquele esqueleto, criou para a gente.

**[10:09]** Legal? No próximo vídeo a gente vai ver tudo isso em funcionamento. Então, vamos nessa!

---

← [Gerando esqueleto de nossa aplicação](../m04-graphql/f316-m04-a05-gerando-esqueleto-de-nossa-aplicacao.md) · [Persistindo Category via Playground](../m04-graphql/f316-m04-a07-persistindo-category-via-playground.md) →
