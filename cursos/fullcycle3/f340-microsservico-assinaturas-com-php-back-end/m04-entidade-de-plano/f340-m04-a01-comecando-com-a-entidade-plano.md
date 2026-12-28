---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Entidade de Plano"
aula: 1
titulo: "Começando com a entidade plano"
duracao: "05:52"
status: transcrita
conteudo_id: 12763
video_id: "73d9ee73-d87e-4287-9cc2-f60479af9c34"
temas: []
---

# Começando com a entidade plano

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Entidade de Plano](f340-m04-entidade-de-plano.md)

← [Instalar o mockery](../m03-ambiente/f340-m03-a05-instalar-o-mockery.md) · [Criando as propriedades entidade de planos](../m04-entidade-de-plano/f340-m04-a02-criando-as-propriedades-entidade-de-planos.md) →

## Transcrição

**[00:00]** Então, nesse capítulo a gente começa agora, nessa clássica imagem da CleanArchitecture, justamente para entender como vai funcionar a dinâmica de interação entre os nossos objetos. O ponto importante é que, muita gente quando começa a trabalhar com o domínio de design em CleanArchitecture, já vai pensando nas pastas. Sim, elas tem uma importância, mas não é o ponto principal. O ponto principal é a interação entre os objetos, justamente uma camada não violar a outra. Por exemplo, a gente vai trabalhar agora no coração da aplicação, então vamos trabalhar aqui na parte de entidades. O grande ponto é que uma entidade não pode, de forma alguma, acessar alguma coisa do mundo externo. Por exemplo, uma conexão com um banco de dados, faz o mínimo sentido isso. E o mesmo aqui vale para as demais camadas. Por exemplo, as camadas de fora podem ter acesso aos recursos da camada de dentro, mas a camada de dentro jamais acessa ao de fora.

**[00:49]** Então, por exemplo, a entidade não pode acessar os casos de uso da nossa application, o caso de uso não pode acessar os nossos gators, presenters, controllers e por aí vai. E o mesmo vale para o que é do mundo externo, a interface gráfica, o CLI, enfim. Então, essas camadas tem que ser respeitadas, isso é um ponto que a gente vai bater bastante nesse projeto aqui. Já falamos sobre organização, a gente já tem aqui o nosso source core, onde vai ficar o nosso core do projeto. Aqui dentro eu poderia criar, por exemplo, já pensando em pastinha, mas não é o grande ponto. Já posso criar aqui um novo arquivo para ter uma entidade, vou ter uma entidade agora de plano, vou começar por essa entidade que é a mais simples que a gente vai ter. Então aqui, eu posso definir todos os recursos de plano aqui dentro, ou eu poderia ter um domain, core, teria domain e teria um plano.

**[01:44]** Está certo, não tem erro sobre isso, os dois modelos estão certos. Mas o que é uma tática interessante, eu vou separar os recursos por recurso, então a gente tem um plano, então vou ter um plano, aí dentro de plano, o que é que o plano vai ter? Uma das coisas que o plano tem é o nosso domain, que é justamente o coração, e aqui eu crio a nossa entidade, a entidade mais pura possível. Pronto, já tenho a nossa entidade aqui. Basicamente eu vou seguir essa linha aqui, não quer dizer que se você seguir outra linha está errado, de forma alguma. PHP, defini aqui o namespace, qual que é o namespace daqui? De core, tem o plano, tem de plano, mas esse aqui está dentro de domain.

**[02:31]** E aqui eu já defini a nossa classe, plano. Veja que eu ainda não estou forçando a questão do DDD, não do TDD, mas do TDD, são muitas letrinhas. Eu podia criar o teste primeiro, para forçar, para ver se tem essa classe ou não, para falhar, poderia. Aí na mesma linha que a gente tem a classe, a gente vai criar os nossos testes, por enquanto, testes e unit. Então aqui dentro de unit, vou seguir a mesma linha de orquestração de namespace, vou criar aqui. Poderia criar aqui pelo próprio CLI, poderia criar isso tranquilo, CLI do patch. Então eu vou criar ele dentro de unit, e dentro de unit a gente tem o core, dentro de core a gente tem o plano, dentro do plano a gente tem o domain, que é o que eu vou testar, e dentro do domain a gente tem, basicamente, o nosso plano.

**[03:26]** Não esqueça o sufixo teste. E pronto. Agora com isso a gente já consegue testar o nosso domínio. Então vamos criar o nosso primeiro teste. Passar aqui um it, faz it, teste, está na mesma. Um it. Por ora eu vou simplesmente verificar, depois a gente já fatora esse teste, se criou a nossa entidade. So, exists, entity. Beleza. Function. Se eu tivesse fachado o tdd, eu teria feito esse teste antes de ter feito a implementação. Certo? Então agora eu faço aqui. Plan. Depois a gente vai verificar cada propriedade dela, verificar o acesso, verificar...

**[04:12]** A gente não vai testar a orientação a objetos, um ponto importante também. A gente vai testar o comportamento dessa entidade em específico. New. Plan. Aqui ele já importou pra mim, a gente confere o namespace, porque é aqui que tem que ter o namespace certinho. E beleza. Eu faço um expect só pra não ficar vazio. Expect true. To be. True também. Maravilha. Vou acessar aqui o meu container. O nome do container que a gente colocou, a gente colocou esse container com o nome de app.

**[04:59]** Certo. Todos os meus conteúdos estão rodando. Estou lá dentro. E aqui agora pra testar. O nosso composer test. Test. Teoricamente vai passar, poderia ter feito pra falhar. Uma prática comum dos grandes autores, como por exemplo o próprio Mike Fowler, ele fala muito isso nos seus livros. A prática comum é fazer um teste pra ele falhar. Uma vez que ele falhou, aí sim você valida e faz depois o teste pra passar. Pra ter certeza que esse teste realmente está pegando eventuais bugs. Pegando o grande propósito. Então beleza. Então por hora que a gente precisa é isso. Então a gente já criou aqui a nossa estrutura e a partir dessa estrutura a gente vai começar então a testar o nosso domínio de plano.

**[05:49]** Então é isso aí e bora continuar.

---

← [Instalar o mockery](../m03-ambiente/f340-m03-a05-instalar-o-mockery.md) · [Criando as propriedades entidade de planos](../m04-entidade-de-plano/f340-m04-a02-criando-as-propriedades-entidade-de-planos.md) →
