---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Usecase de gêneros"
aula: 5
titulo: "TDD usecase de cadastro de genre"
duracao: "11:44"
status: transcrita
conteudo_id: 7941
video_id: "3179e4c3-c9f6-4ddd-84c0-e2a1ee9e1df8"
temas: []
---

# TDD usecase de cadastro de genre

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Usecase de gêneros](f338-m11-usecase-de-generos.md)

← [Criando interface de transactions de banco de dados](../m11-usecase-de-generos/f338-m11-a04-criando-interface-de-transactions-de-banco-de.md) · [Usecase de cadastro de genre e alterar repositório de categoria](../m11-usecase-de-generos/f338-m11-a06-usecase-de-cadastro-de-genre-e-alterar.md) →

## Transcrição

**[00:00]** Agora então, nós vamos começar a trabalhar com primeiramente o nosso teste para registrar uma nova Jammer. Então, vamos fazer isso, inserir um novo Django aqui no nosso projeto. Então, vamos criar o nosso teste, com o CTRL J aqui para Burnout ou Minking Bash, vamos criar o nosso teste, o nosso teste de Create Jammer, o nosso teste foi criado, com o idên de testes, Unity, Use Case, Jammer, Create Jammer, perfeito. Vamos criar o nosso teste de Create, novamente a gente vai seguir os mesmos procedimentos que a gente fez até então, então, Use Case recebe new Create and Use Case, eu vou definir um namespace para esse cara, sempre coloco o app, porque é o default do Largo, Use Case, Jammer, então vamos criar agora o nosso Use Case, bem de tabs mesmo, vou colocar aqui um namespace, até o construtor, e agora o Create, aqui a gente vai injetar mais coisas, eu prefiro

**[01:47]** deixar aqui na linha de baixo, porque agora muda alguns pontos, vamos respeitar os PSRs, agora sim, já está dando aqui porque eu injetei lá no nosso construtor, antes de fazer aqui, no teste, vamos mostrar o nosso repositor, deixa eu pegar de algum outro lugar, nunca esqueça de importar quando você copiar para não editar erros, importar o nosso cdclass também, quando a gente cria um novo registro, ele retorna para a gente o registro em si, se eu olhar aqui o nosso repositor, quando a gente insere, ele retorna a própria entidade que foi inserida, foi persistida no banco, os dados da entidade que foi persistida, então eu posso pegar aqui o nosso vídeo jammer, porque a gente já tem algo meio que pronto, então eu crio uma nova identidade, vou copiar aqui isso aqui tudo, já adianta para a gente né.

**[03:12]** Eu só vou encontrar o seu id, para gerar um id, paste package, e aqui eu importo o id que é o nosso value object, perfeito, então eu estou marcando a entidade, passando o createAt, se eu quiser marcar o id também posso, tem o nosso repositor, que eu estou marcando ele também, ele vai ter um método insert, que vai retornar para a gente justamente a nossa entidade que eu marquei aqui em cima, ok, então eu rodo aqui o teste sem passar, opa, falhou, vamos ver por que, vamos ver por que, acho que não importa esse cara, não importa o nosso jammer, importa ele e o renomeio, vou copiar o do outro aqui, que é este, vamos ver aqui o nosso import da nossa entidade, perfeito, rodo de novo, passou, não deu nenhum erro pelo menos, legal, vamos chamar nosso método execute, ainda dá tempo,

**[04:57]** no execute a gente passa um DTO com os dados que eu quero que preencha, ou seja, com os dados que eu quero que persista no banco, então temos que marcar um DTO também, vamos mostrar o nosso markup do DTO, o nosso markup do createDTO, o nosso DTO, ele vai ser com o nome de CategoryCreateInputDTO, unido a gente vai passar os dados do nosso jammer, vamos no Category, mas o Category está na minha cabeça, deixa eu ver se tem mais algum Category aqui, é, JammerCreateInputDTO, agora sim, aqui o que nós temos lá no DTO, vamos receber o nome, e mais, EasyActive, só isso que eu preciso, eu passo o nosso markup, já tenho um namespace para ele, então o namespace dele vai ser CategoryCore, EasyActive, DTO, Jammer, Create, JammerCreateInputDTO, perfeito, então vamos

**[06:54]** fazer o nosso DTO, onde ele vai ficar aqui, vai ficar dentro de SourceCore, mais fácil de ver, a gente pode acolher aqui também dentro de SourceCore, UseCase, DTO, Jammer, temos um diretório chamado Create, dentro de Create temos o nosso CreateInputDTO, perfeito, vamos ver de um outro, aqui eu atualizo o namespace, atualizo o nome dele, JammerCreateInputDTO, nós vamos receber aqui o Name, que é uma obrigatória, vou passar o Name, então não vou deixar o SpawnDefault, e o EasyActive, que é opcional, EasyActive, vou deixar EasyActive assim, ele vai ter tipo Boolean, então para a minha redação de DTO, ou seja, a minha redação no general, é basicamente isso, e tem também as categorias, que eu posso ou não receber, então vou declarar isso aqui também, vou inserir, as categorias ID e vazio, a única relação realmente obrigatória é o Nome, legal, o que mostra o de Create na realidade,

**[08:34]** Nome, o ID das categorias, e EasyActive, então Nome, ID das categorias, EasyActive, tem um ID na categoria aqui, um ID, posso passar ele, perfeito, lá não tem o método execute, no nosso DTO, nosso UseCase, vamos criar aqui o nosso Execute, e nesse Execute a gente vai receber a nossa DTO adiançada, que é justamente o nosso, esse aqui, GeneralCreator.show, e antes de continuar, tem aqueles pontos, que é justamente o nosso Transaction, porque quando a gente for persistir algo no banco agora, como vai ter persistência em duas tabelas, é importante então a gente trabalhar com o seu Execute, e a gente já tem uma interface que vai obrigar esse tipo de transaction, nós vamos injetá-lo aqui também, mas se eu injetá-lo aqui, eu vou obrigar a injetá-lo através do teste, esse aqui tem que ser, então eu volto aqui no nosso teste, então como que eu vou obrigar, eu vou criar um mock agora dessa, que é para injetar também no nosso repositor, não no repositor, mas no nosso UseCase, vai precisar, além de receber esse mock repositor, a gente vai injetar também um mock transaction, mockDBTransaction, simplesmente mockTransaction, vamos criar esse mockTransaction,

**[10:19]** basicamente é um mockery, vamos mockar, um stdclass mesmo, que a gente não tem essa implementação ainda, e vai implementar a nossa Transaction Interface, bastante cuidado, ver se importou certo, o Transaction Interface está lá no nosso UseCase, perfeito, pronto. Agora já tem que dar erro, porque eu preciso injetar aqui, se eu rodar vai dar um erro, então eu vou precisar injetar agora também o nosso Transaction Interface. Perfeito, vou rodar aqui só para ver se não deu erro, está certinho, nenhum erro.

**[11:19]** A aula está ficando longa, eu vou pausar aqui, mas veja que a gente já está bem encaminhado, a gente já está otimizando o nosso UseCase de Crate categoria, de Crate Genera, duas interfaces, que é a que vai ter o nosso repositor, depois a gente vai fazer o bind, e teremos essa aqui também, e a gente também vai fazer o bind, e o bind desses caras aqui é tão grande que faz sozinha, a gente tem que se atentar depois, mas está bem encaminhado.

---

← [Criando interface de transactions de banco de dados](../m11-usecase-de-generos/f338-m11-a04-criando-interface-de-transactions-de-banco-de.md) · [Usecase de cadastro de genre e alterar repositório de categoria](../m11-usecase-de-generos/f338-m11-a06-usecase-de-cadastro-de-genre-e-alterar.md) →
