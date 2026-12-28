---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entity cast members"
aula: 5
titulo: "Validação da entidade de castmember"
duracao: "03:56"
status: transcrita
conteudo_id: 8060
video_id: "004932c6-7df2-480b-aa67-7b6d9611ae1e"
temas: []
---

# Validação da entidade de castmember

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entity cast members](f338-m15-entity-cast-members.md)

← [Testando os atributos da entidade de castmember](../m15-entity-cast-members/f338-m15-a04-testando-os-atributos-da-entidade-de-castmember.md) · [Atualizar a entidade de castmember](../m15-entity-cast-members/f338-m15-a06-atualizar-a-entidade-de-castmember.md) →

## Transcrição

**[00:00]** E o que a gente não pode esquecer de fazer aqui na nossa entidade, não deixá-la anêmica. Embora a gente tenha tipos ali muito bem definidos, nossos atributos, por exemplo, nosso ID, sendo um ID com um LOB, tudo certinho, a gente não pode deixá-la anêmica, e quando eu digo não deixar anêmica a nossa entidade aqui, é justamente ela auto se validar, é bem importante isso. A partir do momento que eu tenho aqui um New Cast Member e ele não estourar um exception, é porque está tudo certo, a entidade está bonitinha e o nosso teste está garantindo mas ainda falta validar, faltam mais esses testes. Vamos ver esse ID aqui, desse outro gesto, e agora eu vou buscar um teste para verificar se ela está auto se validando, ou seja, se eu passo um name com dois cartéis, ela está estourando um exception, tem que estourar. Mais um teste validation, e o que eu vou fazer?

**[00:53]** Eu vou pegar aqui o nosso teste, na verdade, eu vou verificar se vai estourar um exception, vamos pôr aqui em visas, tá, certo. Expected, na verdade. Expected. Exception. Como a gente estoura um exception aqui? Qual que é o exception que estoura quando tem um erro de validação? É justamente o nosso domain exception. Esse é o nosso domain exception mesmo. Vamos ver qual que é o exception que a gente estourou nos outros, só para ter o nosso testinho aqui. Estou dentro de exception, entity validation exception, perfeito. Então tem que estourar um entity, validation exception.

**[01:41]** Então a gente espera que estoura esse exception. Então, para estourar exception, basta simplesmente fazer aqui um new test member. O que é que é obrigatório aqui? Eu tenho que passar o name, mas eu vou passar o name com apenas dois carteis, vazio, enfim. De qualquer forma, eu tenho que passar, porque a própria validação do tipo aqui do PHP hoje já me obriga a passar isso, porque o name é um parâmetro obrigatório. Então eu vou passar aqui apenas os dois carteis, ap, e o test member type também eu preciso passar, senão a gente vai dar um erro. Então vamos passar aqui um test member type. Justamente o nosso type.

**[02:27]** Isso que é o básico para não conseguir criar a entidade, mas para não estar se auto-validando ainda. Se eu rodo agora, ele vai falhar porque não vai estourar esse exception, e tem que estourar. Se eu rodo aqui, falhou justamente porque não estourou essa seta. Então como eu estou passando dados inválidos, ou seja, quantidade de caracteres por um name inválido, eu tenho que estourar essa seta. Como que a gente faz isso? Vem aqui no new test member, aqui no construtor, eu faço um desvalidate, exatamente como a gente fez nas outras entidades. Vou criar esse cara aqui agora, talvez só para você ver exatamente o que a gente fez. Pega a classe de general, por exemplo. Porque tem a questão da visibilidade também, porque essa visibilidade depois pode quebrar muita cabeça da gente.

**[03:12]** Vou ter que copiar aqui o validate, para ter os nomes bem coerentes. Vou copiar aqui e importar nosso nome em validate. E aqui eu estou dependendo da quantidade máxima de caracteres e a quantidade mínima de caracteres. Perfeito. Então se não atende essa quantidade de caracteres que a gente definiu aqui no nosso validate, automaticamente vai estourar essa seta. Agora sim o nosso teste tem que passar. Vou dar um ctrl alt r aqui e passou, estourou nossa seta certinha. E assim que tem que ser. Com isso a gente finaliza a modelagem do nosso domínio, que é da nossa entidade de class member. Foi bem fácil, bem tranquilo, foi bem gostoso fazer essa parte aqui. É isso aí e bora para as próximas aulas.

---

← [Testando os atributos da entidade de castmember](../m15-entity-cast-members/f338-m15-a04-testando-os-atributos-da-entidade-de-castmember.md) · [Atualizar a entidade de castmember](../m15-entity-cast-members/f338-m15-a06-atualizar-a-entidade-de-castmember.md) →
