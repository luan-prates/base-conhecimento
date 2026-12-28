---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 8
titulo: "Usar e validar o objeto de valor de endereço"
duracao: "04:44"
status: transcrita
conteudo_id: 13458
video_id: "5bbfac5e-3c91-43d4-89e7-887aadea5dac"
temas: []
---

# Usar e validar o objeto de valor de endereço

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Validações no objeto de valor de endereço](../m11-finalizando-as-entidades/f340-m11-a07-validacoes-no-objeto-de-valor-de-endereco.md) · [Criar objeto de valor de cpf](../m11-finalizando-as-entidades/f340-m11-a09-criar-objeto-de-valor-de-cpf.md) →

## Transcrição

**[00:00]** Continuando agora, a gente poderia já criar o nosso próximo objeto de valor, no caso um de CPF, CNPJ, eu poderia até, por exemplo, pensar aqui em questão de estratégia. Eu poderia ter um específico para os dois, centralizar tanto o CPF e o CNPJ, e ali eu verificaria a quantidade de caracteres, porém, ficaria estranho, o PHP me permite, por exemplo, lá na nossa propriedade, eu falar que ele pode ser um tipo ou outro, então a gente pode trabalhar com essa dinâmica de tipos. Então, na minha visão e na experiência, no que eu vejo por aí, a galera utilizando, eu que normalmente utilizo, eu crio um objeto de valor para cada um, então eu crio um objeto de valor para CPF e um outro para CNPJ, isso facilita muito, muito mesmo os testes, isso facilita também a implementação, isso deixa o código muito mais coeso e a gente segue vários princípios como o do SOLID, como o princípio da responsabilidade única, a gente tem uma classe, um objeto de valor, que vai fazer a única responsabilidade, validar o CPF, validar o CNPJ, então dado estes motivos, a gente vai seguir nessa linha, mas por ora, vamos colocar esse carinha aqui, lá na nossa entidade, vamos abrir aqui o nosso User, isso que vai mudar tudo, porque aqui o nosso User agora, eu vou ter um outro valor que eu realmente preciso dele, um Protected, o tipo dele é do nosso tipo que a gente acabou de criar, AdWords e ele é um AdWords, isso aqui vai quebrar várias coisas, veja que vai quebrar várias coisas, quebrou, quebrou todos os nossos testes ali, da entidade, porque

**[01:42]** eu preciso agora passar o endereço e vamos corrigir, vamos lá no nosso UserTest e veja que eu tenho que passar o endereço, eu vou criar um endereço aqui, como eu vou ter que criar um endereço em todos estes casos aqui, o que a gente pode fazer, eu vou trabalhar com os hooks, os hooks ajudam bastante, então beforeEach, eu poderia fazer um beforeAll, mas ele não aceita no formato que eu vou criar aqui, então beforeEach, eu vou passar uma fn, como eu vou criar uma única vez, eu faço um dis, quando eu faço esse dis, que eu jogo alguma coisa para esse dis, eu consigo pegar ele depois dentro de todos os nossos métodos, AdWords, VO, chamar de VO para saber qual é o objeto de valor, recebe meu AdWords, e aqui a gente passa o nosso endereço, cidade, e está aqui, o formato para não dar exceção é esse aqui, está aqui, a gente criou o nosso objeto de valor, e agora aqui, eu venho onde o nosso user, nosso user, e aqui eu coloco o AdWords, passando o nosso dis AdWords VO, veja que aqui já parou o erro, e eu vou fazer isso em todos que estão dando erro aqui, neste também, e pronto, ainda estão uns erros aqui, vamos

**[03:34]** ver se a gente corrigiu os erros aqui, e vamos só dar para ver se está tudo ok, você vai quebrar alguma coisa, ainda continua quebrando, é importante a gente ler porque está quebrando, aí no caso é o meu objeto de valor que está estourando a exceção, está aqui, passei apenas a sigla, beleza, tudo passou bonitinho, então com isso a gente utilizou o nosso objeto de valor também, legal? Então está tudo certo, este user aqui, veja também que eu acabei criando o user várias vezes, a gente poderia jogar este user aqui para o nosso hook, o nosso beforeEach, onde eu criaria este objeto aqui, antes eu fazia simplesmente um dis user, aí fica a tua criação, eu só não vou fazer assim porque tem variações, alguns lugares fazem de um jeito, outros fazem de outro, então às vezes acaba criando uma dinâmica que não é tão interessante, mas aqui a gente utilizou também o refator da nossa entidade, e definiu aqui o nosso objeto de valor aqui, isso aí, e bora continuar.

**[04:44]** Legendas pela comunidade Amara.org

---

← [Validações no objeto de valor de endereço](../m11-finalizando-as-entidades/f340-m11-a07-validacoes-no-objeto-de-valor-de-endereco.md) · [Criar objeto de valor de cpf](../m11-finalizando-as-entidades/f340-m11-a09-criar-objeto-de-valor-de-cpf.md) →
