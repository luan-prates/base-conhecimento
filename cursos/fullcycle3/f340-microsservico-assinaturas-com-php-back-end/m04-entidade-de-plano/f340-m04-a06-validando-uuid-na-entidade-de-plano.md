---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Entidade de Plano"
aula: 6
titulo: "Validando uuid na entidade de plano"
duracao: "04:14"
status: transcrita
conteudo_id: 12768
video_id: "db784671-006a-42d7-9b2d-bc9dc44ed0b4"
temas: []
---

# Validando uuid na entidade de plano

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Entidade de Plano](f340-m04-entidade-de-plano.md)

← [Usando objeto de valor uuid na entidade de plano](../m04-entidade-de-plano/f340-m04-a05-usando-objeto-de-valor-uuid-na-entidade-de-plano.md) · [Criando um domain validator com tdd](../m05-validacao-do-dominio/f340-m05-a01-criando-um-domain-validator-com-tdd.md) →

## Transcrição

**[00:00]** Continuando então, vamos agora testar outros cenários para a nossa entidade. Vou só reembolar aqui para ficar mais fácil, no Command-B ou Ctrl-B, tá isso? Vou dar aqui o teste no celular para a gente ler aquele warning lá que ele me incomoda, que é esse cara aqui ó. Tá falando que o nosso ID foi declarado antes de uma propriedade que não é obrigatória. Vamos lá no nosso plano. Vamos lá no Refactor, por que? Esse cara aqui não é obrigatório, mas esses outros dois são e a gente declarou ele antes. Então o que que eu faço? Simplesmente, vou mover ele aqui para baixo. Simples assim. Bota aqui ó, vai continuar a passar normal. E agora sem nenhum warning. Pronto. Feito. Deixa mais tranquilo. Vou fazer um commit aqui ó. Refactor. Perfeito.

**[00:51]** Então agora no segundo cenário, eu vou validar se eu passo o ID para cá. Ou seja, agora a gente vai passar esse OID e ele não pode ter um novo. No cenário basicamente é isso. Então o segundo teste é bem fácil. Então vamos abrir aqui o nosso plano. Teste. Esse aqui eu utilizei It. It ou teste. Eu utilizei It. Bem simples esse cara aqui ó. Use. Não deve usar. OID. Você pensa uma descrição melhor que a vontade para colocar ele.

**[01:44]** No segundo cenário então, o que que a gente vai fazer? Na realidade esse aqui, eu passei o OID. No segundo, na realidade eu podia ter feito ao contrário. Vou até refatorar esse cara aqui ó. Eu vou fazer isso aqui no de baixo. Eu vou testar aqui ó. Movo isso aqui para cá. E no de cima. Quem já sabe vai funcionar, porque a gente já validou em cima. Aí no de cima assim ó, para ficar mais tranquilo. Eu não passo o ID. Porque eu estou criando uma nova entidade. Aqui por exemplo, eu estou editando a entidade. Embora eu consiga editar e alterar aqui não faz tanto sentido. Já pensando em entidade, teve mais questão de banco. Enfim.

**[02:29]** Aqui eu estou criando uma entidade nova. Então nem tem esse ID aqui. Já no segundo, eu estou criando uma entidade que já é existente. Aqui eu não valido isso. Isso eu vou validar no de baixo. Aqui eu também não preciso validar isso. Não valido aqui meu nome, minha description. Se eu pego o ID retorna para mim certinho. Enfim. Então é isso aqui que eu preciso. Deu para entender a ideia? Porque basicamente aqui ó. Aqui eu estou criando uma entidade nova. Então ele tem que criar um ID para mim. Aqui eu estou criando uma entidade nova. Então ele tem que criar um ID para mim. Aqui inclusive ó. Eu posso fazer isso aqui ó. Para garantir que ele realmente criou. Eu faço ID. Posso fazer ID string, tanto faz.

**[03:17]** NOT. NOT para negar. O B. NULL. Não pode ser NULL. Para garantir que ele realmente criou. Vamos testar isso aqui. Se tiver alguma eventual falha. A gente já corrige. Olha só que já funcionou. Então basicamente quando eu não passo ID. Ele cria o ID para mim. Eu poderia até verificar se é uma instância de UID. E poderia verificar que ele está retornando para mim certinho. E se eu faço um. Eu pego o método ID. E retorna aqui para mim um string. Aí eu poderia verificar se ele está criando um ID válido. Mas eu não preciso. Porque a gente já tem esse teste. No próprio UID. Nosso próprio objeto de valor. Ele já faz esse teste. Para garantir que o valor realmente está válido. Então acho que não faz sentido eu validar isso aqui. E é isso.

**[04:03]** Então a gente testou dois cenários. Um cenário onde ele criou o ID para mim. E o segundo cenário. Onde eu passo o ID. E ele respeita esse ID. Respeito. É isso aí. E bora continuar.

---

← [Usando objeto de valor uuid na entidade de plano](../m04-entidade-de-plano/f340-m04-a05-usando-objeto-de-valor-uuid-na-entidade-de-plano.md) · [Criando um domain validator com tdd](../m05-validacao-do-dominio/f340-m05-a01-criando-um-domain-validator-com-tdd.md) →
