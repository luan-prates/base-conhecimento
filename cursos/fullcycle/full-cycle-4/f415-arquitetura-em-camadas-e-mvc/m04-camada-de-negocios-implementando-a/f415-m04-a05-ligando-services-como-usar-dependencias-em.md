---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Arquitetura em camadas e MVC"
modulo: "Camada de Negócios - Implementando a Lógica"
aula: 5
titulo: "Ligando Services Como Usar Dependências em Múltiplos Contextos"
duracao: "04:30"
status: transcrita
conteudo_id: 16024
video_id: "3d279755-d0f5-48a0-989e-df56d8611b32"
temas: []
---

# Ligando Services Como Usar Dependências em Múltiplos Contextos

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Arquitetura em camadas e MVC](../f415-arquitetura-em-camadas-e-mvc.md) › [Camada de Negócios - Implementando a Lógica](f415-m04-camada-de-negocios-implementando-a.md)

← [Criando o CompanyService](../m04-camada-de-negocios-implementando-a/f415-m04-a04-criando-o-companyservice.md) · [O que é a Camada de Persistência no MVC](../m05-camada-de-persistencia-gerenciamento-de/f415-m05-a01-o-que-e-a-camada-de-persistencia-no-mvc.md) →

## Transcrição

**[00:00]** E aí, pessoal? Agora vamos continuar aqui a parte do nosso service, onde a gente já criamos o nosso Employee Service, já criamos o nosso Company Service. E agora vamos entender o que criamos aqui. Vamos realmente a gente partir para a próxima camada. Mas antes, a gente esqueceu de um pontinho de validação, que é o seguinte. Na hora que a gente está criando a companhia, a empresa, a gente verifica se já não existe um CNPJ com aquela empresa e quando a gente vai atualizar a empresa, a gente verifica se o ID que está sendo enviado realmente existe e se o CNPJ bate com o ID do registro que está no nosso banco de dados. Então a gente faz esse tipo de validação. Só que na hora que a gente vai criar o nosso funcionário, a gente não está validando se a empresa que a gente mandou pelo companhia ID existe. E isso é o que a gente vai fazer aqui junto.

**[00:45]** Só que, já que eu tenho o nosso Employee Controller, que chama uma interface que cai no service, na hora que eu chego aqui no nosso service de Employee, eu vou ter que verificar se a empresa existe, certo? Então, eu preciso verificar se o ID que foi enviado existe. Só que, como eu vou fazer isso? Eu vou chamar o banco de dados da nossa companhia? Eu vou chamar o controller da nossa companhia? Eu vou chamar o método direto da nossa companhia? E não. O que a gente vai fazer? A gente vai chamar a nossa interface. Então lembra que a nossa interface está do lado de fora? Então a gente consegue chamar ela, tá? Então o que a gente vai fazer aqui? Da mesma forma que a gente recebe o nosso Private Region ali, Employee Repository e a gente vai receber também aqui o nosso Company Service, tá? Que vai vir de quem? Company Service, que é a nossa interface, tá?

**[01:32]** Então, a gente vai importar a nossa interface de Company Service, mas quem, o que que é Company Service, o que que ele faz por baixo? Não importa, ele tem esses métodos aqui que vai te retornar alguma coisa, mas não importa o que realmente eles fazem, então a gente chama uma interface e assim a gente consegue conectar dois atores aqui, que é a companhia e o funcionário, tá? Então a gente consegue deixar isso bem modular bem legal aqui de utilizar agora com esse company service a gente vai ver aqui no create, depois de validar o cpf que é mais fácil já validar o cpf primeiro, a gente vai colocar, por exemplo, aqui um const company, tá? A gente vai colocar um await. Vamos colocar um this.companyService.findById, né? Que é o que a gente tem em mãos, é o ID da empresa. E vai vir de onde? CreateTheEmployDTO.companyId, tá?

**[02:21]** Então é o que a gente vai mandar pra frente. Caso essa empresa não exista, então se essa empresa não existe, a gente vai colocar um throw, vamos colocar aqui um throw new not found error, tá? E vamos colocar aqui a empresa enviada e vamos colocar aqui o id por exemplo, o id da empresa enviada não existe, tá? E aí, assim, a gente tem uma outra validação que realmente, para um usuário ser criado, um funcionário ser criado, a empresa realmente precisa existir para que dê certo, tá? Então, a gente coloca aqui uma outra validação juntamente com a do CPF que já tínhamos adicionado anteriormente, beleza? Então, aqui no nosso route, o que a gente vai ter que fazer agora? A gente vai ter que fazer agora A gente vai ter que implementar Como a gente não está utilizando nenhum injetor de dependência A gente vai ter que fazer isso manualmente A gente vai colocar aqui um const company repository Então company repository E vamos colocar para ele ser implementado A partir de um new company repository Que não existe Então a gente vai só deixar aqui já criado E depois a gente vai colocar um company service Que é onde vai realmente ser implementado, tá?

**[03:26]** A gente vai colocar aqui um new company service que vai receber aqui supostamente o company repository. Um company service a gente vai passar pro employee service aqui. Quem que o employee service precisa? Ele precisa aqui do nosso employee repository e do nosso company service. Que no caso a gente não vai ter, então vou colocar aqui um nu, por exemplo, vírgula company service e no caso a gente não vai ter então vou colocar aqui um novo por exemplo vírgula company service beleza só para a gente ter alguma coisa aqui para o parâmetro mas a gente não tem ainda e nem acompanha repositor não é seria em ploy repository a gente tá no fluxo de funcionário Beleza então é que em ploy repository em ploy repositor tá isso a gente vai criar depois mais para frente junto Beleza então aqui a gente vai criar depois, mais pra frente, junto Beleza? Então, aqui a gente já conseguiu criar a nossa regrinha de negócios As nossas validações Caímos num cenário legal de um módulo ter que utilizar o outro Ou precisar consultar informações do outro Que é o cenário aqui do funcionário E aí a gente conseguiu aprender aqui juntos como funcionaria E quais regrinhas a gente poderia ter dentro de um módulo aqui De uma parte de service, beleza?

**[04:27]** Então, a gente vai aprendendo aqui juntos no curso.

---

← [Criando o CompanyService](../m04-camada-de-negocios-implementando-a/f415-m04-a04-criando-o-companyservice.md) · [O que é a Camada de Persistência no MVC](../m05-camada-de-persistencia-gerenciamento-de/f415-m05-a01-o-que-e-a-camada-de-persistencia-no-mvc.md) →
