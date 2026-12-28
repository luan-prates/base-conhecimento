---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entidade categorias"
aula: 8
titulo: "Aumentando a cobertura de testes na entidade de categoria"
duracao: "03:45"
status: transcrita
conteudo_id: 7514
video_id: "ce22556c-f57c-4b3f-91f4-a4b15ee422d1"
temas: []
---

# Aumentando a cobertura de testes na entidade de categoria

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entidade categorias](f338-m03-entidade-categorias.md)

← [TDD e validação do domínio](../m03-entidade-categorias/f338-m03-a07-tdd-e-validacao-do-dominio.md) · [Trabalhar com objeto de valor em entidades](../m03-entidade-categorias/f338-m03-a09-trabalhar-com-objeto-de-valor-em-entidades.md) →

## Transcrição

**[00:00]** Agora a gente tem que dar uma refatorada aqui no nosso teste de categoria, porque entrou mais funcionalidades, questões de testes e tudo mais, e por exemplo, a gente tem que pegar o máximo de possibilidades possíveis. E lá no nosso Description, por exemplo, agora nós temos uma validação. E se eu passo, por exemplo, menos a Description, será que ele realmente está validando? Se eu passo mais? Então a gente tem que ver todos esses fatores agora e testar o máximo de possibilidades possíveis. E justamente isso é o papel de um tester, então vamos aqui dentro de TestUnit, Domain, Entidade. Beleza, a gente tem aqui a nossa Ception do Name, se eu passo dois caracteres, ele passa, não deveria passar. Aí o que a gente já pode fazer, já pensando nisso, posso lá no nosso teste, Domain Validation, o que vejo aqui, posso verificar, no caso a quantidade mínima, eu estou passando dois, então se eu passo dois, ele deixa passar.

**[00:53]** E se eu faço assim, a quantidade mínima tem que ser cinco, aí você pode colocar o mínimo e o igual, aí fica até o critério. Acho que assim está legal. E dessa forma aqui eu estou garantindo que a quantidade mínima de caracteres, de full, é dois. A gente poderia passar um três aqui só para melhorar, a única coisa que eu melhoro aqui, que eu acho que precisa melhorar, é isso, colocar a quantidade mínima de caracteres é três. Se eu quiser menos do que isso, é uma ou mais, aí você muda conforme o parâmetro que é dinâmico. Está tranquilo? Beleza. Então aqui já vai estourar a Inception e vai cair aqui certinho, beleza, então o nosso teste da Description está ok, eu vou duplicar isso aqui, eu vou criar mais um para o nosso teste de Inception do Description, do teste do Name está ok, então vou passar a quantidade de Name ok para realmente passar, vou passar ok, mas a Description, eu posso passar o valor vazio, eu posso não passar, e ele tem que estar ok, ou seja, não vai estourar a nossa Inception, mas e se eu passar uma quantidade maior de caracteres que ultrapasse o 255?

**[02:01]** Ele tem que estourar. Então para isso eu vou utilizar uma função do PHP, a de strBytes, deixa eu ver o que esconde na tela, strBytes, na realidade não é essa, é randomBytes, isso aqui, ela vai gerar caracteres que bytes, os aleatórios para a gente, um encode, então aqui eu vou passar um valor bem grande para estourar ali a quantidade de 255, então ele tem que gerar essa Cepion aqui para a gente, e ok, a gente não precisaria pegar essa variável aqui, mas eu vou deixar aqui, não muda nada para a gente, óbvio, se você não utilizar, pode deixar o teste um pouco mais leve, eu faço assim mesmo, deixa o nosso teste uma gotinha mais leve, quanto mais leve o teste, ou seja, menos memória ele consumir, melhor.

**[02:47]** Ok, CTRL J, veja que está passando, então está ok, está pegando certinho, se eu passar uma quantidade de caracteres na descrição maior do que, por exemplo, 255, ele já vai gerar a Cepion, perfeito. Os demais testes que sobraram para a gente revisar, está ok, ainda tem a questão do ID, que depois a gente vai validar, mas por hora aqui está legal, aqui ó, se está Disable, deixa Disable, mas já para de funcionar, porque lá na nossa implementação, na nossa categoria, está Disable, Disable, agora sim, sempre que fizer uma alteração, seja local for, bota o teste para garantir que está ok, tudo perfeito, e bora para a próxima aula.

---

← [TDD e validação do domínio](../m03-entidade-categorias/f338-m03-a07-tdd-e-validacao-do-dominio.md) · [Trabalhar com objeto de valor em entidades](../m03-entidade-categorias/f338-m03-a09-trabalhar-com-objeto-de-valor-em-entidades.md) →
