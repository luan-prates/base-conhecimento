---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura Multitenant"
modulo: "Projeto: Arquitetando um app multi-tenant"
aula: 16
titulo: "Testes de Usecases"
duracao: "05:29"
status: transcrita
conteudo_id: 17624
video_id: "3d3f9294-0b14-4fc4-ba69-0f8d4e5348f1"
temas: []
---

# Testes de Usecases

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura Multitenant](../f416-arquitetura-multitenant.md) › [Projeto: Arquitetando um app multi-tenant](f416-m09-projeto-arquitetando-um-app-multi-tenant.md)

← [Testes de Repositories](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a15-testes-de-repositories.md) · [Testes de Controllers](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a17-testes-de-controllers.md) →

## Transcrição

**[00:00]** Olá, pessoal, tudo bem com vocês? Nesta aula, vamos elevar para a camada de domínio. Nós testamos a camada de infraestrutura do nosso projeto, e agora vamos passar para os testes de caso de uso. Observem que o teste de caso de uso, ele também tem aqui um use case test, tá vendo? Mas, diferente do camada de infra, eu não subo nenhum recurso. Por quê? Isso é responsabilidade da camada de infraestrutura aqui. O que eu faço? Eu moco um resultado, um possível resultado da camada de baixo, onde pode vir um sucesso, pode vir um erro, e aí eu vou fazer a tratativa da minha regra de negócio, tá bom? Então eu vou pegar aqui um exemplo do create task use case, né? Eu vou abrir aqui o caso de uso para você ver ele lado a lado. que você vai fazer a validade. Então, vamos começar aqui. O primeiro teste que eu tenho aqui no meu use case é para testar e garantir o meu método construtor se está injetando ali como eu esperava, tá bom? E aí eu começo o teste do execute do meu caso de uso. Primeira coisa, eu crio aqui um controlador para o meu mock, ou seja, o GoMockNewController é o controlador dos meus mocks, tá bom? Eu crio dois mocks, um para o repositório, outro para o producer, Eu digo que é este controlador, eu injeto, no meu caso de uso, os mocs, eu não chamo o método construtor neste caso aqui, por quê? Senão ele ia instanciar ali, devolver um ponteiro dos objetos reais. Eu não quero isso, eu quero injetar os meus mocs para eu poder fazer os meus testes, tá certo? Finalizo ali, no final do teste, a encerramento do controlador.

**[01:31]** Coloca aqui um model para me apoiar nos testes, um model que eu não preciso replicar para cada cenário, não sei que seja necessário para você faça sentido para o teste. No caso nosso não faz sentido, é um objeto só. E o primeiro teste que eu faço é para entrar nesse if aqui. Ou seja, eu devo retornar erro em set task quando ocorrer um erro lá na chamada do repositório. Ou seja, no momento que eu chamar task repositor em set e esse erro vier. não venha vazia, venha com algum valor, eu tenho que devolver esse erro aqui. Então, é exatamente isso que a gente está fazendo. Eu espero esse erro, eu moco ali... o retorno do repositório dizendo que ele vai me retornar um erro qualquer. Eu digo aqui, return new e errors.new qualquer texto, você pode colocar. Vou chamar esse cara uma única vez. E o legal aqui, que é também importante você observar, é que as funções de baixo também você tem que garantir que não vão ser chamadas. Por exemplo aqui, o producer não vai ser chamado se o repositório retornar um erro. Então, garanta aqui no timestamp.

**[02:28]** zero, que ele não vai retornar nada. Chamo o caso de uso e valido. Foi um erro, o erro foi igual a esse, e o resultado tem que vir vazio. Show. Ou seja, agora eu vou... Já testei esse if aqui, já garanti que ele está funcionando, eu vou seguir aqui o restante do meu código. Devo retornar... Devo criar a task e retornar os dados que me retornaram no result. Então, eu espero um valor assim. Eu espero que o histórico que seja lançado aqui na mensageria lá seja deste formato. Eu chamo o nosso repository, dizendo ali o que vai retornar. Eu só testo com este ID, em yield error. Também, caso isso aconteça, eu vou acionar a mensageria ali, o nosso producer. que é o meu caso de uso, não retornou nenhum erro, e o valor que foi retornado aqui, no método, esse valor que foi retornado aqui, é igual ao que veio ali no result do insert, que é esse result aqui, que nós estamos dizendo que está retornando aqui. Está vendo? SpedTechTest está retornando aqui, e eu estou comparando lá no final.

**[03:24]** Beleza, pessoal? Bem tranquilo, né? Bem bacana de fazer. Vou pegar um outro caso aqui para vocês verem. Vou pegar o de Update, por exemplo. Aqui tem mais cenários. Aqui, ó. Valido, tal. Faço a atualização e envio no histórico. Se você olhar o teste do Update, ele vai pegar cada cenário desse. Devo retornar a erro onde existe, quando eu valido lá. Quando eu vou ver o caso que ele é de Existe, ele me retorna um erro. Taxa que não existe, ou seja, não retorna o erro do banco, mas eu vi que não existia, não veio nada, tá? Aposto quando vier nil ou quando vier falsa, aquele if que nós temos lá no código. O onPidateTask, se eu for lá, chamar o repositório para atualizar meu retorno ao erro. E o cenário feliz, ou seja, eu faço todos os cenários de exceção primeiro e, por último, eu faço o caminho feliz para ver que meu método está funcionando todo da forma que esperava. Observe o AAA em ação aqui. Eu consigo aqui, de forma inbox, enxergar o que é o arranjo, a action e o asset. E eu estou garantindo, pessoal, cada...

**[04:23]** ponta do meu sistema, né? Cada eixo ali dele eu tô alinhando pra que não tenha furos no meu sistema. Eu vou sempre pensando no pior cenário, no cenário de erro, no cenário de falha, e no final ali eu faço o cenário todo feliz, como se deveria funcionar, tá bom? Isso aqui é maturidade nos testes. Isso aqui que gera valor. Caso algo seja mexido aqui no teu código, no source, Eu garanto através dos testes que o comportamento está garantido aqui, o comportamento está validado aqui. Se eu alterar alguma coisa lá que está fora do comportamento, eu vou dizer, olha, tem alguma coisa de errado aqui, não deveria ter esse comportamento. E aí, se foi isso realmente que você deveria fazer, você vai lá e ajusta o teste de acordo com o novo comportamento e tudo vai funcionar bem, tá vendo? Observe que aqui eu também tenho a parte de mock, o controlador do mock e os mock, o meu dado ali, que eu vou reutilizar aqui nos meus testes, e todos os cenários possíveis de teste para o teste do execute do update test-case. Entendeu, pessoal? Show, bacana, né? Pessoal, obrigado e vejo você na próxima aula.

---

← [Testes de Repositories](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a15-testes-de-repositories.md) · [Testes de Controllers](../m09-projeto-arquitetando-um-app-multi-tenant/f416-m09-a17-testes-de-controllers.md) →
