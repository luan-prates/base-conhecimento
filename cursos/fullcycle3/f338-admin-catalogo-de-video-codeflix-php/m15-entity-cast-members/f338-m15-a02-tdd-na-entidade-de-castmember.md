---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entity cast members"
aula: 2
titulo: "TDD na entidade de castmember"
duracao: "06:54"
status: transcrita
conteudo_id: 8057
video_id: "ed3660d2-9c26-4dae-ac79-a713db149b49"
temas: []
---

# TDD na entidade de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entity cast members](f338-m15-entity-cast-members.md)

← [Boas vindas ao módulo de castmembers](../m15-entity-cast-members/f338-m15-a01-boas-vindas-ao-modulo-de-castmembers.md) · [Enum na entidade de castmember](../m15-entity-cast-members/f338-m15-a03-enum-na-entidade-de-castmember.md) →

## Transcrição

**[00:00]** Vamos começar então. Primeira coisa que a gente faz é criar o nosso teste. Então, para criar o nosso teste, a gente tem que ir dentro de testes. Vai ser um teste de unidade, eu posso criar através do próprio Arch, manualmente, como você quiser, tanto faz. Vamos entrar dentro de testes, Unity, dentro de Domain. Vamos buscar aqui um teste para testar a nossa nova entidade, que é a nossa entidade CacheMember. Então, CacheMember, Unity, teste. Ok. Vamos definir aqui o namespace primeiramente.

**[00:50]** Testes, Unity, Domain Entity. O nome da classe, CacheMember, Unity, teste. Aqui eu tenho que estender o testcase. Muito importante esse testcase, porque dá para não cortar o testcase da raiz dos seus testes, mas esse testcase aqui, o PHP Unity Framework. Perfeito. Vamos fechar. Então, a primeira coisa que eu vou fazer, eu vou obrigar a criar a nossa classe CacheMember, principalmente a nossa entidade CacheMember. Vou criar aqui um public function teste.

**[01:37]** Eu vou testar os atributos da nossa classe. Beleza. Vamos criar aqui a nossa CacheMember. Obviamente essa classe ainda não existe, vai dar erro mesmo, que é justamente essa a intenção. Já vou importar ela aqui, ou seja, já vou definir através do nosso teste qual que é o namespace que essa classe tem que ficar. Ela tem que ficar dentro de Core, Domain, Entity, com o nome de CacheMember. Perfeito. Eu danei erro, obviamente, que essa classe não existe. Vou falar que ela precisa ter um parâmetro id, e esse parâmetro id vai ser do tipo id.

**[02:23]** Então, eu vou passar aqui o new id, que é justamente o nosso objeto de valor. Ele tem que passar aqui o valor, então deixa eu gerar aqui um id. Para gerar o id, eu vou utilizar esse package. Vou renamê-lo de pronome mais interessante, uma vez que é o id, o id. E aqui a gente gera um id before. Perfeito. Então, estou falando que ele tem que ter a nossa CacheMember, precisa estar nesse namespace que a gente já definiu ali em cima. Precisa ter um parâmetro id, que ele é do tipo valueObject, justamente um id. Que é mais que ele precisa ter um name, vou falar que ele precisa ter um atributo name.

**[03:10]** Esse atributo vai ser string, então eu vou passar um string. E posso trabalhar também com um dateTime, então um createAt. Aqui eu passo um new dateTime. Eu posso até passar uma dataFade aqui. Ano, mês, dia, hora, minutos, segundos. E também vai ter um minuto, segundo, depois eu trabalho nele, que é justamente para definir o tipo do CacheMember. Seja se é um ator, se é um diretor, enfim. Beleza, então a gente já tem aqui o nosso Cache criado. Se eu rodar, obviamente não vai passar e não tem que passar mesmo.

**[03:56]** Tem que falhar. Falhou, perfeito. Então vamos agora fazer o nosso Cache passar. Vamos criar essa classe MissingNamespace, que é o nosso CacheMember. Tem que ir agora dentro de source, core, domain, entity. Vamos criar a nossa nova entidade, que é justamente o nosso CacheMember.php. Aí o MissingNamespace você copia aqui do teste, de forma que se o teste for errado, está tudo errado. O nome da classe é CacheMember. Aqui já tem que parar de dar erro em relação à classe, já parou.

**[04:41]** E agora a gente tem que definir esses atributos aqui, porque se eu rodar aqui ainda vai estar dando erro. Outro erro, mas ainda vai estar dando erro. Então agora eu tenho que criar o nosso id, e eu vou criar esse cara no construtor. Vou criar aqui o nosso protected id. Esse id, a gente já definiu que esse id tem que ser do tipo oid, então é um value object. Então o tipo vai ser oid, tem que importar aqui o nosso oid, nosso objeto de valor. Esse cara aqui é opcional, deixo para trás.

**[05:31]** O próximo é o name, é um string name. E nós já temos a data criada também. Que é do tipo dateTime. Então dateTime chamada do item. E também é um parâmetro opcional. Porque a lógica que a gente vai fazer aqui, por exemplo, se eu tenho um id, eu já vou colocar o id que já em algum momento foi persistido no banco. Se eu não tenho id, aí eu tenho que gerar um novo id, exatamente como a gente fez nesse daqui, o de genre. Vamos ver, se eu tenho id, beleza, eu pego simplesmente e atribuo no nosso desid. Se eu não tenho, eu então gero um novo. A gente pode deixar aqui um valor de full, como a gente fez na outra entidade.

**[06:31]** Teoricamente agora, se não tiver errado nada, o nosso teste já tem que passar. Porque a gente já tem o nosso cacheMember, já definiu os atributos aqui certinho. E se eu rodo o teste então, passou. Amarelo é simplesmente que a gente não fez nenhum tipo de assertão, mas já está passando. Ou seja, a gente já fez aqui o nosso ciclo de TDD. Primeiro eu fiz o teste com o BepsTest. Depois a gente fez a implementação para passar pelos testes. Agora é seguir os próximos passos.

---

← [Boas vindas ao módulo de castmembers](../m15-entity-cast-members/f338-m15-a01-boas-vindas-ao-modulo-de-castmembers.md) · [Enum na entidade de castmember](../m15-entity-cast-members/f338-m15-a03-enum-na-entidade-de-castmember.md) →
