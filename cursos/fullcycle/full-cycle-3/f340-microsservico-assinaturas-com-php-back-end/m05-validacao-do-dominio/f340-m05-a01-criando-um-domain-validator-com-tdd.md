---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Validação do Domínio"
aula: 1
titulo: "Criando um domain validator com tdd"
duracao: "07:42"
status: transcrita
conteudo_id: 12769
video_id: "64503873-0baa-4d60-84d3-cd98c3ae2487"
temas: []
---

# Criando um domain validator com tdd

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Validação do Domínio](f340-m05-validacao-do-dominio.md)

← [Validando uuid na entidade de plano](../m04-entidade-de-plano/f340-m04-a06-validando-uuid-na-entidade-de-plano.md) · [Criando um domain exception com tdd](../m05-validacao-do-dominio/f340-m05-a02-criando-um-domain-exception-com-tdd.md) →

## Transcrição

**[00:00]** Um ponto importante em que a gente tem que validar nosso projeto aqui é nunca permitir que crie uma entidade em um estado errado, quer dizer que toda vez que eu dou um nil na nossa entidade de plano que a gente tem aqui, se eu não valido ela, tem a chance de criar um plano com valores errados, seja com a quantidade de caractere, seja com informações que não são válidas, então para isso a gente tem que criar um validator, para esse caso a gente pode criar um validator personalizado, o mais simples possível, e eventualmente depois a gente pode até trabalhar com os padrões para utilizar validators externos, bastante cuidado em relação a isso, beleza, feito esse disclaimer, vamos aqui na prática ver como isso vai funcionar, eu vou começar aqui com um teste para a gente forçar bem o TDD, como esse é um validator eu vou utilizar ele em várias entidades, então eu vou deixar dentro de unit, dentro de core e de work, então tudo que a gente está reutilizando eu vou deixar dentro de work, vou criar um novo diretório chamado por exemplo validators, validator, tanto faz o nome que você vai colocar, validators, para ter todos os validators, eu vou chamar esse cara aqui de Domain Validator, beleza, e no nosso Domain Validator, a primeira coisa que eu vou fazer aqui, eu vou dar um use em uma classe que ainda não existe, então essa vai ser a ideia mesmo, realmente dar erro, onde vai estar essa classe? Ela vai estar dentro de core, dentro de core, ela vai estar dentro de domain, nem é dentro de domain, porque isso não faz parte do domain, faz parte do nosso seed work, aí dentro do seed work, aí eu posso falar que esse seed work específico, ele está dentro de domain,

**[01:40]** seed work que eu vou reutilizar em domain, em domain, em domain ele vai estar dentro de novelo objects, então a gente já tem um, vai estar dentro de validators, e dentro de validators, a gente vai ter a nossa classe chamada Domain Validator. Aqui, esse cara tem que colocar o sufixo test, nunca esqueça isso, eu me exercei esquecendo agora, vai dar um erro obviamente porque essa classe não existe, não tem problema, e o nosso primeiro teste, vamos criar aqui o nosso teste, vou criar aqui com teste mesmo, posso criar com it, com teste, tanto faz, e eu vou falar assim, show, show, ou seja, precisa lançar um exception, quando, novelo, quando a gente formar um valor, no. Beleza, então aqui a gente vai fazer a nossa avaliação, então vai ter que lançar um exception quando eu passar um valor para o nosso Domain Validator dentro de algum método cujo o valor é no.

**[02:57]** A gente vai fazer esse teste aqui, vamos criar essa classe, neste namespace, deixa eu ver se o namespace está certinho, está certinho, vamos lá, acabei colocando dentro de core, main, veja que aqui a estrutura está diferente, o nosso value object, o ideal é que o teste esteja na mesma estrutura da implementação, enfim, então feito esse disclaimer, bora continuar aqui, agora dentro de source, feedwork, temos o Domain, temos o nosso value object, agora a gente quer também os nossos validators, pode ter vários, pode ter validators bem específicos, validators, dentro de validators nós vamos ter o nosso Domain Validator, beleza, então já defini aqui o namespace dele, que é justamente este, maravilha, definido aqui, agora se eu vier aqui, já tem que dar certo acessar ele, já deu certo, maravilha, perfeito, já estou conseguindo acessar corretamente o nosso Domain Validator, então agora eu vou fazer um teste para falhar, vamos pegar o nosso Domain Validator, eu vou ter um método chamado not null, onde eu vou passar um valor, vou ter um parâmetro chamado value, vou até

**[04:41]** definir o nome do parâmetro pelo nosso teste, e eu vou passar null, quando eu passar isso eu quero que ele dê um exception, por hora, estou testando aqui porque esse método nem existe, não é isso mesmo, se eu rodar o nosso teste que vai falhar e tem que falhar mesmo, vamos ver aqui, vai funcionar, tem que ser o nosso método estático, public static function, o nome que a gente definiu aqui é not null, not null, ele faz um return void, não precisa retornar nada, e aqui então, só de definir esse cara, já não tem o nosso valor, já está dando erro o nosso value, não precisa definir aqui, eu posso deixar um valor de full, de null, eu posso deixar assim, esse valor ser opcionalmente, pode passar ou não, quando eu passar null, o que tem que fazer, tem que estourar um exception, que por enquanto, só para você passar, eu posso estourar um exception, e aqui eu só vou falar que a gente espera um exception, eu espero que ele estoure, uma truce, por enquanto uma exception, depois a gente vai ter excepções especificas do domínio, exception, maravilha, e vai falhar, vamos ver esse teste aqui, composer test, eu sempre falo isso,

**[06:22]** as grandes literaturas sempre recomendam que você faça o teste primeiramente falhar, para depois ver se ele vai funcionar, então veja que falhou, então nossa setup é ready, agora a gente faz ele simplesmente passar, e depois a gente vai refatorando e melhorando esse teste aqui, então agora o que eu vou fazer, aqui eu posso verificar se esse valor é igual a null, por exemplo, então faz um if, empty, value, que é o nome do nosso parâmetro, se esse valor for igual a null, aí por enquanto eu vou estourar um exception aqui, então true, new, e eu vou estourar uma exception mesmo, exception, por enquanto o próximo é a gente falar aqui, not be empty, ou null, beleza, vamos rodar agora, tem que passar, olha só que passou, então agora a gente já tem o nosso teste passando, atendendo a expectativa aqui, a nossa implementação atendendo a expectativa do teste, e na próxima etapa a gente vai refatorar esse nosso teste, e consequentemente também a nossa validação, é isso aí, e bora continuar.

---

← [Validando uuid na entidade de plano](../m04-entidade-de-plano/f340-m04-a06-validando-uuid-na-entidade-de-plano.md) · [Criando um domain exception com tdd](../m05-validacao-do-dominio/f340-m05-a02-criando-um-domain-exception-com-tdd.md) →
