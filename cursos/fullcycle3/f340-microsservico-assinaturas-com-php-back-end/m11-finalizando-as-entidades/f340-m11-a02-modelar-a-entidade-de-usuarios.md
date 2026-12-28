---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Finalizando as entidades"
aula: 2
titulo: "Modelar a entidade de usuários"
duracao: "05:56"
status: transcrita
conteudo_id: 13452
video_id: "2e29aa67-c310-46b3-88af-23994b0ad525"
temas: []
---

# Modelar a entidade de usuários

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Finalizando as entidades](f340-m11-finalizando-as-entidades.md)

← [Boas-vindas a modelagem das entidades](../m11-finalizando-as-entidades/f340-m11-a01-boas-vindas-a-modelagem-das-entidades.md) · [Validar a entidade de usuário](../m11-finalizando-as-entidades/f340-m11-a03-validar-a-entidade-de-usuario.md) →

## Transcrição

**[00:00]** Então vamos lá, começa agora na prática a modelagem da nossa entidade de usuário. Eu já poderia trazer os pontos, talvez as próximas entidades, como a gente abordou bastante assuntos, eu posso trazer os pontos, mas por enquanto vou fazer aqui manualmente. Poderia obviamente começar por teste, tudo aquilo que a gente já viu, forçar bastante os TDDs da vida e por aí vai. Vamos lá, então aqui dentro de Core, eu vou criar o nosso novo módulo de User, podia ser User, a gente não faz, aí dentro de User a gente tem Domain, dentro de Domain a gente tem nossas Entities, e aqui dentro de Entities a gente tem o nosso User, se eu colocar o PS, beleza, só para ver se eu sigo a mesma linha, Domain, Entities, está certinho, e o nome da nossa entidade, porque um agregado ele pode ter mais de uma entidade comum.

**[00:52]** Beleza, então a gente tem o nosso User aqui, aqui por enquanto eu vou simplesmente definir o namespace, etc, para facilitar, eu vou fazer bastante isso, então a gente pega aqui do nosso plano, que já está pronto, não do model plano, mas do nosso plano, este, ctrl ctrl c, vou fechar aqui, e agora que a gente coloca o que é desse cara, então aqui não é desse namespace, mas o namespace User, o nome da classe é User, ele vai ter o objeto de valor, e o que a gente tem aqui no nome, então temos o nome, o lastname, esse fullname é um virtual field, o endereço, que é um objeto de valor, a idade, e um type, aqui está puxando muito o typescript, mas enfim, então vamos lá, name, lastname, lastname, o próximo aqui vai ser o endereço, então eu vou trabalhar esse objeto de valor depois, eu vou colocar aqui o nosso próximo sendo idade, int, esse é do tipo integer, caso int, beleza, e depois a gente faz esses dois objetos de valores, então é isso, aqui para setar o nosso objeto de valor, aqui para atualizar, o que a gente vai atualizar, o nome, o lastname, e a age, lastname, aqui eu vou brigar em formar, o que vai atualizar, eu vou brigar em formar o nome, o lastname, aí fica o seu critério, que é obrigar um valor ou não, lastname,

**[02:39]** e eu vou brigar em formar também a age, age, o age aqui vamos deixar assim, vou deixá-lo como no web, certo, então o que a gente faz aqui, eu recebo o name e o lastname, sempre obrigado a informar eles, no update, e no age, eu vou verificar se informou uma age, se não informou, eu pego o disage, perfeito, o update está ok, aqui o nosso validate para validar o nome, eu vou duplicar esse aqui, para validar o lastname, esse daqui para validar o lastname também, aqui para description, description posso remover, assim já vai me atender por hora, depois a gente pode fazer uma validação para verificar se o, por exemplo a idade está dentro do range, no mínimo 0 e no máximo 100, no máximo 120, uma idade máxima possível, eu posso até criar o nosso domain validator só para isso, por exemplo aqui, eu teria que fazer um teste para o domain, deixa eu pegar um aqui, este por exemplo, vamos criar uma nova validação no nosso domain, aqui de age, validação de age, aqui recebe um int, sendo a própria idade, vamos validar age, age should be valid

**[04:26]** ou simplesmente age, age is valid, eu pego a idade que a pessoa informou, verifico se ela não é maior do que 0, vou colocar 30 parênteses, e menor do que 150 por exemplo, eu vou falar aqui que a idade é inválida, age is invalid, certo, a gente cronou a validação depois a gente pode testar ela, é importante isso, a gente tem um domain validator test, e aqui eu valido ele também, então eu faço um domain validator, eu pego age is valid, aí aqui eu passo nosso age, maravilha, o próprio objeto de valor se valida e as validações que eu preciso são esses, se valida, se esse cara é válido ou não, aqui está ótimo, já vai atender super bem, então com isso, teoricamente a nossa entidade está pronta, eventualmente vai ter alguma coisa que vai faltar, lógico que faltou os objetos de valores, a gente vai ver depois, mas no geral, ok, é isso aí que a gente precisa e bora continuar.

---

← [Boas-vindas a modelagem das entidades](../m11-finalizando-as-entidades/f340-m11-a01-boas-vindas-a-modelagem-das-entidades.md) · [Validar a entidade de usuário](../m11-finalizando-as-entidades/f340-m11-a03-validar-a-entidade-de-usuario.md) →
