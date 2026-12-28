---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Categoria - Entidade"
aula: 1
titulo: "Sobre definição e modelagem de entidades do DDD"
duracao: "06:47"
status: transcrita
conteudo_id: 11475
video_id: "33b96457-f8e6-49f7-b53e-a8cddd3dc754"
temas: []
---

# Sobre definição e modelagem de entidades do DDD

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Categoria - Entidade](f344-m04-categoria-entidade.md)

← [Criando projeto Node.js mais TypeScript](../m03-preparacao-do-ambiente-de/f344-m03-a05-criando-projeto-node-js-mais-typescript.md) · [Criando a entidade Categoria](../m04-categoria-entidade/f344-m04-a02-criando-a-entidade-categoria.md) →

## Transcrição

**[00:00]** Continuando a nossa saga aqui no nosso admin do catálogo, nós vamos começar agora a trabalhar com entidades. Então, essa aula é muito importante para que você entenda, vá entendendo a toada, a dinâmica de se trabalhar com essas entidades. Lá nos módulos de Domain Viewing Design ministrados ali pelo Wesley, o Wesley mostrou uma abordagem de como a gente cria essas entidades. A gente vai discutir isso aqui nessa aula. E também eu quero falar, relembrar o conceito de entidades. Então, vindo aqui para o VS Code, eu vou pegar um arquivo qualquer aqui para a gente poder conversar sobre isso. Pegando os conceitos básicos de DDD, uma entidade é algo que nós queremos manipular, que seja um arquivo, queremos manipular que seja único através de uma identificação.

**[00:58]** Ela vai se diferenciar de outras entidades da mesma categoria por essa identificação. O segredo é a gente encontrar qual é o ID. Quando eu estou falando, por exemplo, de uma pessoa que eu quero lidar no meu sistema, ao longo do tempo, eu quero ver, essa pessoa vai mudando ali o endereço, vai mudando outras coisas que possa ter ali dentro, mas eu quero preservar a identidade dela. E qual seria a identidade de uma pessoa? Um RG seria muito falho, porque no momento a gente consegue ter 27 RGs. Poderia ser, talvez, um ID do próprio banco? Sim, isso não tem problema nenhum.

**[01:44]** Inclusive, isso é até importante a gente mencionar, a gente não pode negligenciar banco de dados, a nossa modelagem com o DDD, a gente tem que considerar o seguinte, que o ID lá é muito importante para que a gente possa relacionar com os outros registros, fazer a captura dessa informação mais rapidamente. Mas o que seria elegível, como uma identidade mais palpável, mais real para a pessoa? A gente poderia colocar um CPF, porque no Brasil, pegando o caso do Brasil, a pessoa não pode ter dois CPFs, mesmo que ela perca o CPF dela, o CPF vai ser... vai continuar sendo o número que ela já tem, então poderia ter o CPF, mas a gente tem esse ID também, que ele vai ser conveniente por conta do banco de dados.

**[02:34]** E no caso, lá no banco de dados, esse CPF poderia ser um UNIC. E aqui eu tenho a chave primária. Tá? Mas quando eu for lidar ali com o DDD, eu posso lidar com o CPF para poder fazer algumas verificações, ou mesmo com a identidade ali do banco. Inclusive, tem um capítulo do Verum que ele fala sobre ID substituto, que é justamente esse cara aqui. A gente tende, às vezes, a trabalhar de forma padrão ali com esses IDs, que eles facilitam, mas é importante que a gente saiba, de fato, o que diferencia essa pessoa de outras, porque vamos pegar um sistema jurídico.

**[03:21]** Para que eu consiga criar um processo ali, eu tenho que saber o CPF da pessoa, porque o CPF é uma informação importante que a gente consegue, de fato, não processar a pessoa errada. Sem o CPF, a gente não conseguiria fazer nada. Se eu delimitasse uma identidade que pudesse ser repetida, eu estaria processando uma pessoa errada. Outra coisa também sobre a questão das entidades, não existe somente uma forma de a gente modelar isso na nossa aplicação, isso vale para qualquer linguagem de programação. A gente pode utilizar uma abordagem purista, fazendo com que as nossas entidades fiquem o mais livre possível de LIBs e framework.

**[04:15]** Então, o máximo possível, ele tentando trabalhar com o mínimo de coisas, justamente para que o que é mais valioso para o nosso software, que são as regras de negócio, elas sejam mais estáveis ao longo do tempo e essas transformações que vão acontecer no software de troca de LIBs e etc., não afetam o nosso núcleo. Mas a gente pode ter um mix, vou chamar aqui de... um mix, porque aí eu posso ter as minhas entidades misturadas com o URM no meio. Mas nesse caso aqui, a gente está buscando mais uma modelagem rica. Nós vamos ter os dados convencionais de URMs, mas os motivos para mudanças, as operações, os comandos vão estar dentro dessa própria entidade.

**[05:04]** Então, está tudo misturado. Também isso aqui está valendo dependendo do contexto. Essa abordagem aqui, ela seria bem simples. Depois, se vocês tiverem dúvidas, a gente pode criar algum exemplo sobre isso, mas você vai fazer uma modelagem com o URM ali e vai transacionar com os métodos que vão operacionalizar com os dados. Porque uma entidade anêmica, que é o que normalmente a gente faz com os URMs, nós modelamos apenas os dados. Não tem ali motivos para mudança, não tem método. SETTER e GETTER não são regras de negócio. Então, isso aqui que a gente não quer, porque vocês já sabem trabalhar com isso, você já fez isso alguma vez. A gente quer agora expressividade dentro do nosso domínio. Então, nós vamos trabalhar com a forma purista aqui no curso e vai ser uma abordagem que eu já tenho utilizado durante muito tempo, uma abordagem que vai tornar o uso dessas entidades muito simples e você vai poder usar outras libs de URM que não sejam as que eu estou utilizando aqui.

**[06:11]** Por exemplo, a gente vai utilizar o SQLite depois para poder fazer a nossa modelagem, mas se você quiser usar o Prisma Type URM, essa abordagem que a gente vai utilizar aqui vai ser compatível também. Então, eu queria deixar esclarecido essa aula para a gente poder começar a valer a meter a mão na nossa entidade de categoria, que é a primeira entidade que a gente quer armazenar os dados ali e eu quero um identificador para que a gente diferencie uma categoria da outra. Então, pessoal, vamos seguir a nossa saga. É isso aí e até a próxima.

---

← [Criando projeto Node.js mais TypeScript](../m03-preparacao-do-ambiente-de/f344-m03-a05-criando-projeto-node-js-mais-typescript.md) · [Criando a entidade Categoria](../m04-categoria-entidade/f344-m04-a02-criando-a-entidade-categoria.md) →
