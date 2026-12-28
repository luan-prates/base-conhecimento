---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infrastructure genres"
aula: 5
titulo: "Testando e persistindo o gênero"
duracao: "08:06"
status: transcrita
conteudo_id: 8024
video_id: "c67e42b6-6111-4631-92ac-f1d24f1de8b2"
temas: []
---

# Testando e persistindo o gênero

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infrastructure genres](f338-m12-infrastructure-genres.md)

← [Iniciando o repositório de gênero](../m12-infrastructure-genres/f338-m12-a04-iniciando-o-repositorio-de-genero.md) · [Testando a persistindo do gênero](../m12-infrastructure-genres/f338-m12-a06-testando-a-persistindo-do-genero.md) →

## Transcrição

**[00:00]** Então, já vamos começar a trabalhar no mais complexo, que é justamente o nosso Insert, que vai inserir um novo Entity aqui, que no caso é um novo Genre. Beleza! Então vamos trabalhar neste caso agora. Vou fazer o teste aqui primeiro, então vamos testar aqui ó, vamos testar o nosso teste Insert. Vamos chamar de Persistência, tanto faz, então a gente pega o nosso Repositor, aí eu passo para o meu Repositor, que é justamente o nosso MapInsert, neste MapInsert, o que que a gente precisa passar? Precisa passar um novo Genre, ou seja, um Genre que está persistido no banco, agora só que para a gente persistir algo no banco aqui, eu vou precisar criar uma Vector.

**[00:46]** Vamos abrir aqui o meu Terminal, vou criar uma Vector para fazer isso, entro no meu Bash, pego a parte de cima dele, que é dois pontos, Vector, vamos criar aqui o nosso Genre Vector. Vamos ver como é que gerou o nosso Vector, em Database, Vector, está aqui o nosso Genre Vector, ele é exatamente, deixa eu dar um contrapósito para fechar aqui, ele é igual ao nosso Category Vector, não muda nada, só muda ali o descriptor que a gente não precisa. Eu já poderia também inserir, permitir inserir de forma que a gente inserir o relacionamento, ou seja, eu persisti um Genre, ele já gera aqui vários Categorias e vincula também. Por enquanto, eu não preciso disso ainda, vou deixar aqui bem tranquilo. Vamos contar com o nosso ClashSr, que está no Namespace, eu nomeei, que é o suporte, então, ID, Name, Description não precisa, Executive, Control, eu poderia colocar aqui para gerar randômico, ora gera True, ora gera False, e gera um nome randômico, se fosse ímpar, colocava True, se fosse False, colocava False, mas, é irrelevante.

**[02:20]** Então, o que a gente vai fazer? Eu já tenho minha fecha, embora eu não utilize ela agora, eu já tenho ela aqui. Está ok, está bonitinha. Então, para eu inserir os dados aqui, o que o nosso método insert espera? Ele espera justamente a entidade que eu vou persistir. Então, para isso, eu vou criar a nossa entidade aqui. Entity recebe new Genre, onde Genre é a nossa entidade. É isso, cara, que eu vou até chamar com um nome mais coerente, que é o nosso Genre, nomear de As Entity Genre, que vai ficar mais fácil a gente manipular, e saber exatamente o que a gente vai trabalhar. Então, eu vou criar aqui uma nova Genre, só para a gente ter algo que a gente vai trabalhar.

**[03:12]** A única coisa que é ruim de precisar separar, que é obrigatória, é o Name, o resto, o ID, tudo ele devolve para mim. Eu pego esse cara aqui e persisto, ou seja, mando para o nosso Insert, e ele me devolve justamente a entidade. Ele vai mandar uma resposta. A gente pode usar um Dumped nesse Response, só para ver o que nós temos. Depois a gente pode validar item por item, ou seja, verificar que persistiu, se realmente persistiu, se realmente está estudado no banco. Beleza. A gente já criou a entidade, eu vou persistir lá, mandei a entidade para o repositório, e agora vamos ver se ele vai persistir. Agora a gente faz a implementação. Se eu coloco a VMG, não tem nada para acontecer.

**[04:00]** Se eu coloco PRQ, eu tenho uma falha. Não tem problema, porque a VMG não implementou. O que nós vamos implementar? Como a gente vai fazer para persistir? Nós temos aqui um Model, que é o registro que vamos persistir. Vamos chamar o método create, e no método create a gente passa o array com os dados que eu quero que persistam. A gente coloca o id, a gente pega o general id, quero o name, passo o general name, executive, isso aqui, temos o createAt, aqui eu pego o valor de createAt, esse createAt, que se não me engano, deixa eu ver aqui, ele me deu volta, já deu volta no formato americano, tranquilo, então está certo.

**[05:09]** Beleza. E agora a gente retorna a entidade que foi persistida. Para isso, a gente pode dizer exatamente como a gente fez aqui, que é o método true, que é o método que a gente utilizou até agora, no caso a gente vai copiar ele aqui, vamos chamar ele de trueGender, que vai converter o valor que foi persistido no banco, no caso a entidade que foi persistida no banco, vamos chamar de registro, newRegistro, a gente vai converter esse registro, que é um objeto, para a entidade, no caso gender. Então trueGender, a gente recebe um objeto que justamente foi persistido e retorna um entity. Perfeito. Aqui a gente criou um newEntity, passando o id, o name, descriptor não existe, o executivo a gente está passando aqui, e eu posso passar a data, não só posso quando eu devo.

**[06:06]** Então, a gente pega aqui o createAt, no caso o createAt lá, ele espera um newDateTime, onde que a gente passa a data, no caso que a gente pegar a data que foi persistida, que é o objeto, createAt, exatamente isso que a gente precisa. E aqui então, temos o registro que acabou de ser persistido, o dateTime, e eu passo o registro. Maravilha. Volto aqui, coloco o teste, e tem um erro aqui, vamos ver por que.

**[07:06]** Ele está falando aqui que o id precisa ser do tipo valueObject, perfeito, a gente tem que corrigir isso, vamos corrigir sim. Inclusive tem um erro na classe aqui, vamos ver por que. Aqui é deactivate, perfeito. E aqui não, a gente não passa mais um string, agora eu passo um tipo, que é definido, eu passo o new, o id, que é o nosso valueObject, passando aqui a string, agora sim, eu pego o objeto que foi persistido, id, nossa entidade aqui está bem rica, no caso a entidade de gênero. Muito bom. Pronto aqui, rodo de novo, e está passando, veja que já persistiu, o id já retornou para meu nome, temos aqui o id, o idAtive, as categorias, e a data de criação, perfeito.

**[07:57]** Então é exatamente o que a gente precisa, está inserindo com sucesso. Agora basta simplesmente a gente fazer nossos acertos, ou seja, fazer as exceções.

---

← [Iniciando o repositório de gênero](../m12-infrastructure-genres/f338-m12-a04-iniciando-o-repositorio-de-genero.md) · [Testando a persistindo do gênero](../m12-infrastructure-genres/f338-m12-a06-testando-a-persistindo-do-genero.md) →
