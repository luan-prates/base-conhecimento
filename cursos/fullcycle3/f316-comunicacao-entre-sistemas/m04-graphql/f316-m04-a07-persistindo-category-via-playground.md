---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Comunicação entre sistemas"
modulo: "GraphQL"
aula: 7
titulo: "Persistindo Category via Playground"
duracao: "08:31"
status: transcrita
conteudo_id: 9887
video_id: "79fc80cd-73ad-48d1-93be-f1cd3722c4b4"
temas: []
---

# Persistindo Category via Playground

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Comunicação entre sistemas](../f316-comunicacao-entre-sistemas.md) › [GraphQL](f316-m04-graphql.md)

← [Criando resolver para Category](../m04-graphql/f316-m04-a06-criando-resolver-para-category.md) · [Fazendo queries de Category](../m04-graphql/f316-m04-a08-fazendo-queries-de-category.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente viu aqui o nosso processo de criação. Mas, Wesley, como que a gente junta essas peças agora aqui? Bom, a primeira coisa que nós vamos ter que fazer, tá? É dar um GoModTide para ele baixar as dependências. GoModTide, ele vai baixar as dependências do UUID. E o meu VS Code parou de ficar bravo comigo. Agora, o que eu vou precisar? Eu vou precisar de inicializar a minha conexão com o banco de dados aqui. Esse arquivo aqui é o arquivo que inicializa o meu programa. O meu pacote main. Ou seja, quando eu rodo a minha aplicação, vai rodar esse meu main.

**[00:46]** Mas para fazer isso, o que eu quero fazer? Eu quero abrir a minha conexão com o banco de dados. Então eu vou criar aqui uma variável db e error, e eu vou falar o seguinte, que é sql.open, e aqui eu vou fazer o seguinte, eu vou utilizar o SQLite mesmo, que é o mais fácil aqui para a gente. Se tiver algum erro, vou matar a aplicação aqui mesmo. E esse defer.close vai finalizar a conexão com o banco de dados quando? Por último. Depois que tudo isso acabar, ele vai finalizar, fechar a minha conexão com o banco de dados. Agora que eu tenho a minha conexão com o banco de dados. Agora, agora que eu tenho a minha conexão com o banco de dados, adivinha o que eu vou fazer? Eu vou criar aqui o meu category DB, dois pontos igual a database new category, passando a minha conexão com o banco de dados aqui.

**[01:42]** Legal? Lembra que esse nosso category aqui, quando a gente criou, eu precisava passar a conexão para funcionar? Então, foi isso que eu acabei fazendo. Agora que eu tenho esse category DB, lembra que a gente tem esse resolver, que a gente injeta ele aqui dentro? Aonde que está esse resolver? Aqui. Olha só. O graph.resolver, lembra? Graph.resolver. Então, a única coisa que eu vou fazer, eu vou dar um enter e vai ter o meu category DB que eu estou injetando. E agora, as coisas, espero que estejam fazendo mais sentido para você. Então, aqui, abrimos a conexão com o banco de dados. Então aqui, abrimos a conexão com o banco de dados. Criamos o nosso arquivo de categoria que mexe no banco de dados, que vai inserir os dados.

**[02:37]** E aqui a gente tem o nosso resolver. O nosso resolver, a gente está injetando essa nossa categoria aqui para ele. Legal? E agora, pessoal, o que vai acontecer? Eu posso rodar minha aplicação, mas tem uma pegadinha aqui. Como eu vou trabalhar com banco de dados, o Go, aqui, ele fornece para mim apenas as interfaces para abrir a conexão, mas eu preciso do driver do Cicolite. Como é que eu faço? É esse cara aqui. Esse é o link que eu tenho que importar. Tem que colocar um underline aqui, porque ele não está sendo chamado diretamente. Vai ser chamado indiretamente para conseguir trabalhar. Então, o que eu vou fazer agora aqui? Eu vou dar um go, mod, tide, para ele baixar esse nosso módulo do Cicolite.

**[03:24]** E aparentemente está tudo certo. Então, o que nós vamos fazer agora, pessoal? Agora que a gente tem tudo isso, eu vou botar a nossa aplicação para rodar. Legal? Então, eu vou dar um gorun server.go e ele tem que subir o nosso playground aqui para a gente. E agora que a gente subiu esse nosso Playground, o que eu vou fazer? Eu vou dar um Enter aqui. E nós vamos criar, fazer a chamada do nosso Create Category. Como que é o Create Category? Como que a gente cria? Ela é uma Mutation, lembra? Então eu vou colocar assim, mutation, eu vou chamar o nome dessa mutation de create category, e o que vai ter dentro dessa mutation? Deixa eu jogar esse cara mais para cá. O que vai ter dentro dessa mutation?

**[04:17]** Vai ter o meu create category, que é, ele faz parte desse esquema aqui que a gente criou, ó. Create Category. Que recebe esse input, legal? Então, o que eu vou fazer? Eu vou fazer o seguinte aqui para mim. Eu vou colocar esse input. Então, eu vou colocar assim, ó. Input. Dois pontos. E eu vou colocar aqui, input, dois pontos, e eu vou colocar aqui, name, e eu vou falar o nome da minha categoria, vou colocar, vamos lá, tecnologia, e eu vou colocar minha description, que vai ser cursos de tecnologia legal e assim que eu terminar né esse nosso cara o que eu quero ter de retorno eu quero que ele retorne pra mim o meu id, o name e a description.

**[05:26]** Então, eu vou colocar, eu quero que ele retorne para mim o id, o name e a description. Então, essa que é a ideia. Deixa eu diminuir um pouquinho só o playground para você ver melhor. Então, agora, eu vou criar uma categoria e como resultado dessa categoria, eu vou querer o resultado do id, name e description aqui pra gente. Vamos ver agora. Eu vou dar um play. Ele vai ver que eu tenho o meu create category. Vou dar um enter. Enter não. Vou clicar. E ele falou, ó. Deu um erro. No such table categories. Então, aquele nosso erro que a gente tá trabalhando tá funcionando. Concorda comigo? Aquele nosso erro que a gente está trabalhando está funcionando. Concorda comigo? Aquele nosso erro que a gente passou para cima está funcionando. Então o GraphQL está pegando o nosso erro.

**[06:15]** Agora a gente precisa criar a nossa tabela mesmo do banco de dados. Vamos criar rapidinho aqui. Vou dar um Enter. Vou dar um SQLiteTree, se você não tem, instala. Data.db, né? E agora eu vou dar um create table category, onde tem um name, que é uma string, tem um id, que é string, name, que é string, id, name e description, né? Description, que é uma string aqui pra gente. Prontinho, criei. Por enquanto ela está vazia, né? Select asterisco from category e está vazia. Agora vamos ver o que acontece. Agora vai, galera. Vamos lá. Create category e ela está dando o mesmo erro ainda?

**[07:06]** Será que ficou em algum cache? Alguma coisa assim? Pera um pouquinho Só pra ver se não tá dando ruim mesmo, galera Era pra tá... Esse negócio Pera aí Calma aí Deixa eu subir isso aqui de novo Vamos ver se vai E não foi? Que loucura! Ah! Galera, eu criei a tabela chamada Categories, e não Categori, que nem eu coloquei aqui. Vamos lá. Categories, no plural. Categories No plural Categories Beleza?

**[07:54]** Agora tem que ir Vamos lá, agora virou questão de honra Vamos lá Agora sim, galera Olha só que interessante A gente criou a categoria e retornou e de o neme ea descrição agora se eu der um select asterisco from category e no plural a gente tem o resultado aqui fechou próximo vídeo a gente vai continuar com essa nossa saga tá pra fazer a mesma coisa com o curso e depois a gente vai ter que falar também em relação a relacionamentos, tá bom? Então, vamos nessa!

---

← [Criando resolver para Category](../m04-graphql/f316-m04-a06-criando-resolver-para-category.md) · [Fazendo queries de Category](../m04-graphql/f316-m04-a08-fazendo-queries-de-category.md) →
