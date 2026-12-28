---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Python ( Back-end )"
modulo: "Abstraindo e organizando"
aula: 2
titulo: "Reorganizando pastas"
duracao: "03:53"
status: transcrita
conteudo_id: 14948
video_id: "8775a488-01c2-4847-a8ce-5a415b8fb215"
temas: []
---

# Reorganizando pastas

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Python ( Back-end )](../f342-microsservico-api-do-catalogo-com-python.md) › [Abstraindo e organizando](f342-m06-abstraindo-e-organizando.md)

← [Executando testes com Docker](../m06-abstraindo-e-organizando/f342-m06-a01-executando-testes-com-docker.md) · [Abstraindo Category Domain](../m06-abstraindo-e-organizando/f342-m06-a03-abstraindo-category-domain.md) →

## Transcrição

**[00:00]** Pessoal, essa aula vai ser bem simples, tá? E bem subjetiva também, ok? Por quê? A gente vai agora só organizar um pouquinho as nossas pastas e, geralmente, a gente organiza, inclusive foi como a gente fez no outro projeto, a gente organiza por domínio. Então, eu teria a categoria e dentro de categoria a parte de domínio, a parte de aplicação de use cases, a parte de infraestrutura e tudo mais. Mas esse projeto é um pouquinho diferente e acho que aí começa a ficar importante você entender que ser purista nem sempre é muito bom, tá bom? Como é um projeto que praticamente não tem regras de domínio, ele é um projeto muito voltado só para listagem, você vai perceber que tudo é muito parecido. Então você vai ter listagem de categoria, vai ser muito parecido com a listagem de gênero, com as outras listagens. Então eu acho que faz mais sentido, isso é a minha opinião e como eu achei que ficou mais organizado depois de testar um pouquinho organizar o projeto inteiro em aplicação, domínio e infraestrutura, ao invés de eu não sei se é mais fácil escrever o que eu estou querendo dizer deixa eu abrir aqui um novo texto e deixa eu copiar aqui a estrutura de pasta que eu estou sugerindo eu estou sugerindo essa estrutura de pasta, onde eu tenho application, então aqui eu vou ter list category, depois eu vou ter list genre, por exemplo, aqui eu vou ter a mesma coisa para category, vai ter genre repository, ok? E por aí vai.

**[01:10]** Então, infra, eu vou ter Elasticsearch, aí cada repositório de cada entidade aqui, um do lado do outro, e os meus testes eu vou sugerir só que a gente escreva por enquanto só uma pasta de integration e uma pasta de unit tests, beleza? Qual o que que eu quero dizer? A outra opção seria fazer algo assim, ó, SRC e aqui, por exemplo, você teria algo como category, aí dentro de category, domain, application e infra, OK? E aí, mesma coisa para gênero, mesma coisa aqui. Enfim, eu tô sugerindo assim porque eu acho que nesse projeto vai ficar bem mais organizado, acho que vai ficar bem mais fácil de entender que é um projeto de listagem, não é um projeto com muita regra de negócio, mas mais uma vez isso é subjetivo, depende de onde você está, depende de onde você está trabalhando.

**[01:58]** Nesse caso, eu acho que assim fica muito mais simples, perfeito? E eu acho que você vai concordar comigo depois que a gente começar a implementar as outras coisas. Então, seguindo essa estrutura de pasta, vou até deixá-la aqui para a gente usar de exemplo, a gente vai simplesmente criar aqui dentro de source application para escrever certo, né? E vou jogar dentro dela o nosso list category, por exemplo, perfeito? E aí utiliza a sua própria ts, se estiver utilizando vs code ou outra coisa, para refatorar. Eu vou criar agora a de domain. E aqui dentro vai tanto o meu category quanto a interface do category repository. Perfeito. E vou criar a minha de infra.

**[02:45]** E aqui dentro eu vou ter o Elasticsearch. Tem gente que prefere chamar de DB, e aí dentro de DB colocar Elasticsearch, mas como eu sei que nesse projeto a gente só vai utilizar, e pretende somente utilizar o Elasticsearch, eu acho que posso colocar assim sem problema nenhum, e vou jogar aqui dentro a implementação dele, Elasticsearch Category. E o legal dessas pastas, vamos criar mais uma de testes, né? Tests, e vou jogar integration aqui dentro, e unit tests aqui dentro também. E o legal é que agora você vai perceber que apesar da gente estar utilizando essa estrutura de pasta um pouquinho diferente como a gente fez no outro projeto, a gente continua com a regra de que a camada de domínio não depende da camada de aplicação e nem a de aplicação depende de infraestrutura. Vamos saber que a infraestrutura é que depende da nossa categoria repository, dessa interface definida.

**[03:34]** Então, essas regras continuam valendo. Nada de application pode simplesmente importar alguma coisa de infra e usar... Desculpa, pode utilizar alguma coisa de infra diretamente, tem que sempre ser através de uma interface. A mesma coisa do domain. Então essas regras continuam valendo. E a partir de agora eu vou seguir essa estrutura para as nossas próximas aulas.

---

← [Executando testes com Docker](../m06-abstraindo-e-organizando/f342-m06-a01-executando-testes-com-docker.md) · [Abstraindo Category Domain](../m06-abstraindo-e-organizando/f342-m06-a03-abstraindo-category-domain.md) →
