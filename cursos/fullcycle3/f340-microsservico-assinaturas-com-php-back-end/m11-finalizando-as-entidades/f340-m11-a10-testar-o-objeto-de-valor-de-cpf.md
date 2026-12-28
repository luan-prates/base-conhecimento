---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 10
titulo: "Testar o objeto de valor de cpf"
duracao: "04:30"
status: transcrita
conteudo_id: 13460
video_id: "0a92aeff-3e15-40e0-8c56-a039633e098d"
temas: []
---

# Testar o objeto de valor de cpf

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Criar objeto de valor de cpf](../m11-finalizando-as-entidades/f340-m11-a09-criar-objeto-de-valor-de-cpf.md) · [Criar objeto de valor de cnpj](../m11-finalizando-as-entidades/f340-m11-a11-criar-objeto-de-valor-de-cnpj.md) →

## Transcrição

**[00:00]** Então agora vamos testar o nosso objeto de valores de CPF. Vamos lá. Esse aqui. Vamos ficar aqui dentro de testes. Feature, não feature, que é um unit test. Dentro de core. Feedworks. Objeto de valores. Então a gente criou o nosso novo teste. Para CPF. PO. Teste. Beleza. E vamos. Ficar aqui. A gente criou um novo CPF.

**[00:47]** Aqui. Eu estou passando um CPF no formato. O formato em si está correto, mas as especificações dele estão erradas. Não vai passar. A gente tem que usar um exception. Show. Will be able to create new CPF. Nesse caso eu vou criar um CPF válido. Certo. Então vamos criar um CPF válido. Então para isso. Vamos gerar aqui. Gerador. CPF. Porto o dev que gera o nosso CPF no formato válido. Tem um qualquer aqui. E joga aqui. Isso que é um CPF no formato válido. Certo. Vou dar um look aqui. Para testar apenas esse cara. Vou dar aqui.

**[01:34]** E vamos ver. Ele vai dar um warning. Porque não tem nenhum tipo de exceção. Mas veja que já deu certo. Vamos rodar um DD aqui. Só para ver o nosso CPF. E já retorna o próprio value. Veja só. Retornou aqui o nosso value. Bonitinho. Maravilha. Então se eu fizer um string. Fazer um caching dele. Também continua sendo válido. A gente tem aquele true string ali. Veja só. Que legal. Então eu tenho o próprio valor do CPF. Vou fazer isso aqui. Expect. Faça aqui o nosso valor do CPF.

**[02:23]** To be. String. E. Além disso eu posso verificar se está retornando o valor correto. Verificar se esse valor não foi mutado. Mutado. Em algum momento. Então roda aqui. Vamos ver. Passou bonitinho. Então já está validando certinho. Quando eu passo, o CPF é válido. Beleza. Então agora aqui. Vamos criar um key. Outro. Então se eu tentar. Criar um CPF inválido.

**[03:12]** Ele não vai aceitar. Então eu vou passar aqui. Um CPF inválido. No formato correto. Veja. Para mim não importa o formato. Mas ele me cita errado. E agora que eu posso até validar aqui. Criar a variável. Close. Valid. Argument exception. Maravilha. Vamos rodar aqui para ver. Se quebrou alguma coisa. Está tudo ok. E se eu quisesse, por exemplo. Validar a mensagem. Eu poderia também. Verificar aqui.

**[03:57]** Aqui ele retorna o próprio nome do nosso objeto de valor. Da class. E o valor não é possível. E passa o próprio valor em si. Então se eu quisesse validar isso. Eu poderia. A mensagem. Mas enfim. Dessa forma que a gente conseguiu validar. Se eu passo um CPF correto. Ele está aceitando. Retorna exatamente o que eu preciso. E se eu passo um CPF inválido. Ele fala. Não dá certo. Esse valor para mim não serve. E está inválido. Quando você passa o valor correto. Então a gente definiu também. O nosso objeto de valor. De CPF. E validou. Isso aí. E bora continuar.

---

← [Criar objeto de valor de cpf](../m11-finalizando-as-entidades/f340-m11-a09-criar-objeto-de-valor-de-cpf.md) · [Criar objeto de valor de cnpj](../m11-finalizando-as-entidades/f340-m11-a11-criar-objeto-de-valor-de-cnpj.md) →
