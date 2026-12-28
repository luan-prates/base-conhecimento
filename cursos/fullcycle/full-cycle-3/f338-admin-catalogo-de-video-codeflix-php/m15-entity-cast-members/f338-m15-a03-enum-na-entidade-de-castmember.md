---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entity cast members"
aula: 3
titulo: "Enum na entidade de castmember"
duracao: "06:11"
status: transcrita
conteudo_id: 8058
video_id: "33e884ae-32e6-4e0a-a714-7789b97d88e3"
temas: []
---

# Enum na entidade de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entity cast members](f338-m15-entity-cast-members.md)

← [TDD na entidade de castmember](../m15-entity-cast-members/f338-m15-a02-tdd-na-entidade-de-castmember.md) · [Testando os atributos da entidade de castmember](../m15-entity-cast-members/f338-m15-a04-testando-os-atributos-da-entidade-de-castmember.md) →

## Transcrição

**[00:00]** Continuando a nossa modelagem da nossa entidade de Cast Member, vem aqui nela então, a nossa implementação real, agora eu vou criar o nosso ID, caso eu não tenha recebido esse ID, porque nem sempre eu vou receber esse cara aqui, porque é no caso que eu estou considerando que, por exemplo, eu estou editando uma Cast Member, nossa entidade, mas em alguns momentos eu não vou passar isso, então eu tenho que me devolver esse ID, a gente já viu essa dinâmica antes, ou seja, eu tenho que gerar esse ID para a gente automaticamente. Aqui é bem simples, eu pego o nosso ID e faço, se o ID que ele tem for igual a NULL, porque é permitido um valor NULL, já que a gente fez dessa forma aqui, se ele é diferente de NULL, recebe ele, se o ID é diferente de NULL, recebe ele, o valor que ele tem, a gente é um objeto de valor, caso contrário, a gente vai gerar aqui o nosso ID, que é o nosso objeto de valor, e lá tem um método random, que vai gerar um ID before, perfeito.

**[00:57]** O mesmo a gente tem que fazer para o nosso Date, o nosso Date diz createAt, recebe, aí eu verifico, se o nosso createAt for diferente de NULL, beleza, recebe ele mesmo, caso contrário a gente era o new DateTime, perfeito, é isso que a gente precisa, agora está gerando para a gente, certo? Isso não muda nada no nosso teste, a gente pode rodar o nosso teste só para validar se continua tudo ok, mas está tudo certo, eu vejo, está tudo encaminhando, e o que é que a próxima coisa que a gente pode validar aqui? Agora, eu vou definir aqui um menu, para a gente ter dois tipos específicos, aí sem pensar em modelagem de tabela ainda, que depois você pode trabalhar com cúmulos de Penomem, ou tipo SmallInteger, enfim, a gente não tem que pensar em banco de dados ainda, mas de certa forma, como a gente já pensou em quantidade certa, ela vai ser persistida no banco, então a gente acabou pensando sim, em banco, mas enfim, vamos lá, agora a gente tem um outro aqui bruto, nessa nossa CastMember, chamado por exemplo, CastMemberTypes, e esse cara aqui, ele tem que ser de um tipo enum, chamado CastMemberTypes, por que eu estou utilizando enum?

**[02:19]** Simplesmente para a gente ter uma modelagem bem rica, e eu saber exatamente, através do meu domínio, nossas entidades aqui, quais tipos que eu posso passar, no caso a gente vai ter dois tipos apenas, então, eu vou ter esse CastMemberType, CastMember, e aqui eu vou ter o nosso enum, aí eu poderia até colocar aqui CastMemberType enum, mas como eu vou ter esse lindo namespace aqui, vai ter enum, então já vai ficar óbvio que é um enum para a gente, mas, saiba que tem as opções, e aqui nós vamos ter as opções, aí eu poderia fazer um teste para esse enum, para garantir as opções, mas, de certa forma, a gente precisa de uma cobertura de teste, que eu pego os dois tipos, um eu pego o tipo ator, outro eu pego o tipo diretor, e fechou para a gente, é exatamente o que eu preciso, então aqui eu passo um ator, diator, obviamente por exemplo, porque esse enum não existe, então roda o teste, obviamente vai passar, ou não vai passar, então deixa eu impartar esse enum, para não depender, inclusive o namespace dele, ele tem que estar dentro aqui, de core, domain, quando vai estar ligado com o domain, então vai ficar dentro do domain, dentro do namespace enum, o nome de CastMemberType, então vamos trazer o nosso enum aqui, justamente para parar de dar erro aqui no nosso teste, então aqui vai ficar dentro de core, domain, dentro do domain eu vou criar um novo diretório, chamado enum, e dentro eu crio o nosso CastMemberType, vamos definir o namespace dele, e a corredor aqui com o nosso teste, então aqui já é um ponto bem interessante do PHP 8, que ele já permite

**[04:13]** trabalhar com o enum, isso aqui fazia muita falta, o nosso CastMemberType, enum, CastMemberType, e aqui a gente faz a assinatura do nosso enum, eu posso falar que o tipo dele é cliente, e aqui a gente passa as nossas opções, então case, vamos ter um ator, que vai receber 2, e o botão diretor, director1, então o nosso enum está pronto, vamos ver aqui, ainda continua dando erro, porque, porque, vou colocar ator em português, aqui já pode dar erro, agora a nossa entidade também, obviamente a gente não criou o nosso CastMemberType, então aqui na nossa entidade agora, para ela passar pelos nossos testes, eu venho aqui, e crio o nosso tipo enum, justamente o nosso CastMemberType, aí ele tem esse penteamento obrigatório, e o nome do parâmetro que eu deixei aqui, do atributo, eu coloquei de CastMemberType, se a gente pensar no ClientCode, ficou ruim, se não deixava apenas o type, eu venho aqui, e falo que ele é do tipo CastMemberType, e o nome Type, perfeito, ainda tem erro, não

**[05:59]** tem erro mais, roda o teste de novo, e está passando, ou seja, está rodando amarelinho, porque a gente não fez nenhum tipo de verificação, mas não tem erro, é o que importa para a gente, então, bora continuar.

---

← [TDD na entidade de castmember](../m15-entity-cast-members/f338-m15-a02-tdd-na-entidade-de-castmember.md) · [Testando os atributos da entidade de castmember](../m15-entity-cast-members/f338-m15-a04-testando-os-atributos-da-entidade-de-castmember.md) →
