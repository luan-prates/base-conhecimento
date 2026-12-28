---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura em camadas e MVC"
modulo: "Camada de Persistência - Gerenciamento de Dados"
aula: 1
titulo: "O que é a Camada de Persistência no MVC"
duracao: "03:17"
status: transcrita
conteudo_id: 16025
video_id: "76edf836-0404-485d-9c46-da7097e274d7"
temas: []
---

# O que é a Camada de Persistência no MVC

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura em camadas e MVC](../f415-arquitetura-em-camadas-e-mvc.md) › [Camada de Persistência - Gerenciamento de Dados](f415-m05-camada-de-persistencia-gerenciamento-de.md)

← [Ligando Services Como Usar Dependências em Múltiplos Contextos](../m04-camada-de-negocios-implementando-a/f415-m04-a05-ligando-services-como-usar-dependencias-em.md) · [Implementando um Repositório para funcionário](../m05-camada-de-persistencia-gerenciamento-de/f415-m05-a02-implementando-um-repositorio-para-funcionario.md) →

## Transcrição

**[00:00]** E aí pessoal, agora vamos conhecer uma nova camada aqui do nosso projeto, onde a gente vai conseguir saber como a gente vai tratar o dado, como a gente vai persistir as informações que a gente já está registrando, que a gente está criando, ou atualizando, ou até removendo. A gente vai aprender aqui como funciona uma camada de dados, e a gente vai entender que uma camada de dados nem sempre precisa ser um banco de dados externo. Para a gente acelerar o processo, a gente vai utilizar um banco de dados, entre aspas, em memória. Então a gente vai aprender aqui juntos a criar um projeto bem simples mesmo, como já era a ideia aqui desde o início, onde a gente vai focar na arquitetura e como a gente veio criando as camadas sem necessitar de a outra camada estar pronta. Então a gente conseguiu criar o controller sem o service estar pronto conectando a uma interface. A gente conseguiu criar o service sem o repositor estar pronto conectando a uma interface e agora a gente cria o repositor em si, que realmente é onde a gente vai persistir o dado e ter as informações guardadas ali do que a gente for criando conforme fomos utilizando o projeto.

**[00:57]** Então aqui o que a gente fez até então, basicamente a gente criou aqui o nosso Employee Routes, a gente criou o nosso Employee Controller que vai validar os dados e chamar o nosso service. A gente criou os nossos services aqui, então por exemplo do Create, fizemos validações de documento, fizemos a liquidação se já existe ou não, criamos o nosso recurso dentro do repository. Aqui na parte do Delete também, buscamos se já existe, se não a gente retorna um erro, por exemplo aqui no employee, aí o update é a mesma coisa, então se a gente volta aqui, a gente tem lá na parte do company, temos o service também, ele vai ter o create que vai verificar se é NPJ, vai verificar se já existe, então tudo isso foi criado sem precisar de um banco de dados sendo rodando já atualmente ou do repository estar certo. E geralmente a gente vai criar o repository para que com o repository certo a gente pode criar o service que vai conectar no repository, aí com o service e o repository prontos, a gente chamar o controller.

**[01:55]** Só que não precisa. A gente pode começar pela validação e recebimento dos dados e partir até o repository e realmente receber o que a gente já esperava. Então fica até mais simples. A gente poderia por exemplo se vocês conhecem outras formas de teste como o tdd vocês poderiam facilitar para vocês dessa forma então conseguir testar primeiro criar um cenário de teste e valide aquela camada sem precisar das outras então você consegue criar mox consegue criar outros tipos de código que vai facilitar o seu teste como a utilização das interfaces que fizemos aqui. Então agora basicamente a gente vai partir para uma outra parte do nosso curso que é a última camada que a gente vai trabalhar, que é onde a gente vai ter aqui dentro de interfaces os repositories e os services. Só que são as interfaces apenas, então vocês podem ver que aqui não tem aquele i aqui do lado de ir para a implementação, como a gente tem aqui no service, por exemplo, que a gente já criou os métodos.

**[02:47]** Então, agora a gente vai criar os métodos para implementar create, findAll, findByCNPJ, todos os métodos de company, e também vamos fazer a mesma coisa para o employee, para criar todos os métodos de employee, tá? Então, assim a gente vai conseguir fazer a implementação e tirar esse erro aqui do routes, né? Porque a gente precisa do Employee Repository que a gente não tem ainda e a gente precisa também do Company Repository pra poder passar pro service que ainda a gente não tem, beleza? Então, vejo vocês na próxima aula pra gente começar a criar aqui juntos esse fluxo.

---

← [Ligando Services Como Usar Dependências em Múltiplos Contextos](../m04-camada-de-negocios-implementando-a/f415-m04-a05-ligando-services-como-usar-dependencias-em.md) · [Implementando um Repositório para funcionário](../m05-camada-de-persistencia-gerenciamento-de/f415-m05-a02-implementando-um-repositorio-para-funcionario.md) →
