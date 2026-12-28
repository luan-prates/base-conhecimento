---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Validação do Domínio"
aula: 2
titulo: "Criando um domain exception com tdd"
duracao: "03:45"
status: transcrita
conteudo_id: 12770
video_id: "b2fac7da-acfa-4d4e-b500-b3dcd29263b1"
temas: []
---

# Criando um domain exception com tdd

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Validação do Domínio](f340-m05-validacao-do-dominio.md)

← [Criando um domain validator com tdd](../m05-validacao-do-dominio/f340-m05-a01-criando-um-domain-validator-com-tdd.md) · [Customizando a mensagem de excessão do domain validator](../m05-validacao-do-dominio/f340-m05-a03-customizando-a-mensagem-de-excessao-do-domain.md) →

## Transcrição

**[00:00]** Continuando aqui, o que a gente tem que fazer agora? Eu não vou trabalhar com esse exception dessa forma. Eu vou trabalhar agora com o exception personalizado. Então, para isso, o que a gente vai fazer? Dentro do nosso core, eu vou criar aqui em seedwork, já que é algo que eu vou reutilizar, esses exceptions. Eu vou criar aqui, ó. De domain mesmo, já que é algo específico de domain. Vou chamar ele de, por exemplo, exceptions. E aqui dentro a gente vai ter um entity, por exemplo, pode ser esse nome, validation exception. Beleza, então a gente tem o nosso entity validation exception. E como que a gente implementa esse cara? É extremamente simples. Então, o que a gente faz é a implementação dele.

**[00:47]** Ele é uma classe com o nome de entity, validation. Vou botar novamente o namespace dele aqui também. O namespace. Eu poderia até definir esse namespace pelo teste, tanto faz. O namespace dele é core, seedwork, domain, caso não é validators, mas sim exceptions. Perfeito. Definimos o namespace dele. E pra esse cara aqui ser um exception, basta simplesmente extender, extense, o PHP é bem fácil fazer isso, a nossa exception. Só isso e nada mais. Poderia customizar, poderia fazer mais coisas, mas isso aqui já vai super atender a gente. Maravilha. Então a gente já tem essa implementaçãozinha, uma exception personalizada.

**[01:33]** E agora o que muda? Aqui no nosso teste, vamos começar por ele. Eu vou falar aqui que eu não quero mais essa exception genérica. Eu quero uma EntityValidationException. Vou rodar, tem que falhar. Eu espero que falhe mesmo o meu teste. Olha só, falhou. Aqui a gente fala que está esperando uma EntityValidationException, mas recebeu simplesmente uma exception. Beleza. Então já está falhando. Pra passar, agora eu venho aqui na nossa implementação e faço a alteração. Então vou utilizar mais exception, vai ser nossa EntityValidationException. Isso aqui é até bom pra gente saber de onde está vindo esse erro. Saber que é um erro que está no core da nossa aplicação.

**[02:20]** Veja que passou. Maravilha. E o que eu posso inclusive, até interessante, a gente validar a mensagem. Vou verificar se a mensagem aqui também está coerente. Você poderia até deixar aqui diferente só pra falhar. Olha aí as práticas dos grandes autores. Espera que falhe. Opa. Aqui. Aqui a mensagem saiu errada. Deixa eu ver por quê. Por qualquer coisa, isso aqui não pode passar. Porque a mensagem está inválida. Depois a gente valida isso. Veja por isso que é bom a gente testar a falha também. Porque mesmo passando a mensagem aqui, veja que está errado.

**[03:08]** Nossa exception message. Deixa eu passar a mensagem aqui. Enfim, aqui a mensagem, veja que não está pegando. Então na próxima aula o que a gente vai fazer? A gente vai dar a possibilidade de customizar essa mensagem aqui. Pra verificar se está passando ela. E especialmente a gente vai validar isso aqui. Quando eu passar uma mensagem errada, ele não pode passar. Vou deixar aqui por enquanto a mensagem certa. E depois a gente valida isso aqui pra garantir que vai funcionar certinho. É isso aí e bora continuar.

---

← [Criando um domain validator com tdd](../m05-validacao-do-dominio/f340-m05-a01-criando-um-domain-validator-com-tdd.md) · [Customizando a mensagem de excessão do domain validator](../m05-validacao-do-dominio/f340-m05-a03-customizando-a-mensagem-de-excessao-do-domain.md) →
