---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Projeto prático - Python ( Back-end )."
modulo: "Casos de uso - Category - parte 1"
aula: 3
titulo: "Caso de uso create Category"
duracao: "07:16"
status: transcrita
conteudo_id: 12308
video_id: "827692e1-4071-4401-94fc-3715594c75b1"
temas: []
---

# Caso de uso create Category

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Projeto prático - Python ( Back-end ).](../f341-projeto-pratico-python-back-end.md) › [Casos de uso - Category - parte 1](f341-m04-casos-de-uso-category-parte-1.md)

← [Organizando nosso projeto](../m04-casos-de-uso-category-parte-1/f341-m04-a02-organizando-nosso-projeto.md) · [Tratando exceções na aplicação](../m04-casos-de-uso-category-parte-1/f341-m04-a04-tratando-excecoes-na-aplicacao.md) →

## Transcrição

**[00:00]** Vamos partir agora então para o nosso primeiro caso de uso que é o CreateCategory, ou seja, criar uma categoria. E para isso a gente está aqui com o nosso projetinho naquela estrutura que a gente definiu na aula anterior e a gente vai criar primeiro o nosso teste. Então vamos aqui em Test Application e vamos criar o TestCreateCategory.py, perfeito? E aqui eu vou criar um class TestCreateCategory, vamos organizar daquele jeito onde a gente tem a classe para o nosso teste principal e a gente vai ter funções para casos e casos de borda, os nossos edge cases. Então por exemplo, TestCreateCategory e aí a gente pode simplesmente withValidData, eu vou seguir aqui o que ele falou.

**[00:47]** Então aqui a gente já tem o nosso primeiro teste que é, eu vou querer chamar o meu caso de uso e criar uma categoria e eu quero que o meu caso de uso receba algum conjunto de valores, os nossos argumentos, ou o nosso input, e retorne alguma coisa. No caso de criar uma categoria, eu acho que faz muito sentido o nosso caso de uso retornar o id daquela categoria. Você lembra que o nosso id é gerado automaticamente, aquele formato uuid? Então acho que faz bastante sentido que a gente passe um conjunto de dados para o nosso use case, esse use case vai criar a categoria, vai persistir essa categoria, por exemplo, salvá-la num banco de dados e retornar o id da categoria criada. Então a gente vai pensar aqui primeiro em quais são os valores que eu posso passar para a minha categoria. Então vamos fazer algo assim, finge que o nosso método createCategory, vou fazer aqui o category, igual a, finge que já existe esse use case aqui, que por enquanto eu estou fazendo só como uma função, mais pra frente a gente vai mudar um pouco isso, mas pensa na função createCategory e o que ela precisa?

**[01:48]** Ela vai precisar do nome, certo? Então vamos colocar aqui, por exemplo, a nossa categoria filme, ela vai precisar de uma descrição, então vamos colocar categoria para filmes e vamos fazer assim, só pra ficar mais claro, name igual description, description igual, perfeito? E lembra também que a gente tem a opção, o nosso usuário, o nosso cliente, ele tem a opção de dizer se essa categoria vai ser criada ativada ou desativada. Então vou passar aqui também o executive igual a true, por exemplo. Lembrando que isso aqui já é o true por default para a nossa regra de negócio, mas a gente pode até colocar esse default aqui, só pra ficar claro, mas não tem problema nenhum a gente querer mostrar isso aqui também.

**[02:35]** E o que eu quero fazer? Eu quero garantir que a categoria tem um id, tá bom? Então na verdade, ou melhor aqui dizendo, aqui já é o category id, porque eu disse que meu use case vai retornar isso, e eu posso colocar aqui, assert category id, eu posso colocar is not known, ou a gente pode fazer aquele esquema de assert is instance, categoria id, não é de int, é de uuid, beleza? Então vamos adicionar isso aqui, import from uuid, e se a gente tentar executar esse teste, o que vai acontecer? Ele vai falar que name create category não está definido, olha só, is not defined, perfeito, porque realmente a gente não criou essa função, nem importou aqui na verdade. Então o que a gente vai fazer? A gente rodou o nosso teste, nosso teste falhou, vamos tentar corrigir esse nosso teste.

**[03:23]** Vamos lá em application, e criar um novo módulo Python aqui, createCategory.py, beleza? Então a gente vai importar o que? CreateCategory.py, vamos definir o método createCategory, e recebe name, description e isActive, então vamos lá, name, ele até colocou aqui, eu volto completar, deixa eu ver, string, description, string, isActive, bool, perfeito. Então olha só, eu estou colocando aqui o que a gente chama de type hints do Python, tá bom? Então a gente vai falar em mais detalhes sobre isso depois, mas só pra você entender, a gente só está dizendo literalmente aqui pra ele qual é o tipo de cada um desses argumentos. Então aqui o name é uma string, a descrição é uma string, o isActive é bool, e falta uma coisa, falta eu falar que por padrão, o meu caso de uso diz que ao criar uma categoria por padrão, o isActive vai ser true, beleza?

**[04:13]** Mesmo que eu esteja passando lá no meu cliente, e aqui eu tenho que importar o uuid, e vamos rodar e vamos ver o que acontece agora. Vamos rodar o nosso teste, olha só, ele falhou dizendo que não está definido, por quê? Porque eu não importei aqui. Então vamos ver se eu consigo importar agora, tem um command ponto ou control ponto aqui, ou se você clicar nessa luzinha, e aí eu não lembro qual que é o atalho no Windows pra fazer isso, mas vamos verificar, olha só, front, source, category, application, createCategory, import, createCategory. Perfeito. Então assim, esse arquivo aqui a gente pode chamar de createCategory, ou poderia chamar também de createCategoryUseCase, poderia ter o módulo aqui useCases, e dentro dele todas as nossas funções, mas por enquanto a gente vai criar um módulo, lembrando que quando eu falo módulo no Python é um arquivo.py, isso define o módulo, então a gente vai criar um para cada useCase, eu acho que vai ficar mais fácil da gente se organizar, mais fácil de saber que cada arquivo está sendo responsável por exatamente um useCase, cada teste está responsável por testar aquele useCase, então eu vou seguir esse padrão de ter o createCategory aqui, que é o nosso useCase, e o teste createCategory.

**[05:16]** Perfeito. Então agora eu importei aqui no meu teste, tá bom? E se eu rodar, ele vai falhar agora, mas eu espero que tenha dado um erro diferente. Vamos ver qual erro que deu. Olha só. A searchCategory is not known, ele falhou nisso. Por quê? Porque o meu useCase está retornando nada, ou seja, ele está retornando none. Então vamos começar a implementar aqui como que esse useCase vai funcionar. Então a primeira coisa que ele vai ter que fazer é criar uma categoria, seria a nossa EntidadeCategory, lembrando que o useCase aponta para a entidade no sentido de dependência, ou seja, o useCase depende da entidade e não o contrário. Então a gente tem aqui fromSourceCoreCategory, olha que interessante. E aí já começa você ver por que a gente faz essa estrutura de pastas, porque agora fica fácil a gente ver que a nossa pasta Application está importando elementos da nossa pasta Domain, o que é o que faz sentido.

**[06:12]** Application dependendo de Domain. Então agora a gente tem aqui Category, e eu vou passar para ela, name igual a name, description igual a description, eu vou dar um tab aqui para autocompletar essa sugestão, e é exatamente o que a gente está fazendo, criando uma categoria. E falta fazer o que? Fazer que retorne Category.id, e com isso eu acredito que o nosso teste já vai passar, olha só. Perfeito, terminei de rodar os testes, e aqui na direita você vai ver que está verdinho, olha só, porque o nosso teste passou. Então com isso a gente já fez o nosso primeiro useCase ainda, que é muito simples, de createCategory. Faltam algumas pequenas coisas ainda, por exemplo, lembra que quando a gente chama o createCategory, ou melhor, quando a gente instancia uma categoria, tá bom?

**[06:58]** Então o nosso useCase aqui, ele entende a nossa entidade categoria, quando a gente instancia ela, alguma coisa poderia dar errado, como por exemplo, o nome pode ser muito grande, ou o nome pode estar vazio, a gente tem que tratar essas exceções, mas para ver o tratamento de exceções, a gente vai ver na próxima aula.

---

← [Organizando nosso projeto](../m04-casos-de-uso-category-parte-1/f341-m04-a02-organizando-nosso-projeto.md) · [Tratando exceções na aplicação](../m04-casos-de-uso-category-parte-1/f341-m04-a04-tratando-excecoes-na-aplicacao.md) →
