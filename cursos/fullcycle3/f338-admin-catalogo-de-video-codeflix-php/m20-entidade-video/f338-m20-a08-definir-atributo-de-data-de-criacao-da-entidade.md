---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Entidade vídeo"
aula: 8
titulo: "Definir atributo de data de criação da entidade"
duracao: "04:31"
status: transcrita
conteudo_id: 8208
video_id: "dc10928b-4343-46fa-a301-a2bbf6a26908"
temas: []
---

# Definir atributo de data de criação da entidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Entidade vídeo](f338-m20-entidade-video.md)

← [Testar e adicionar id dos cast members na entidade de vídeo](../m20-entidade-video/f338-m20-a07-testar-e-adicionar-id-dos-cast-members-na.md) · [Objeto de valor vs entidade](../m20-entidade-video/f338-m20-a09-objeto-de-valor-vs-entidade.md) →

## Transcrição

**[00:00]** Seguindo aqui a nossa modelagem da nossa entidade de vídeo, o que eu vou fazer? Eu vou trabalhar também, assim como a gente fez nas outras entidades, com o createAt. Esse valor vai ser bem importante para a gente persistir depois no banco, embora a gente não tenha que pensar em banco ainda, mas acaba no fim que é um vício que a gente tem, que pelo menos eu tenho, é normal. Quando você está trabalhando com o CleanArc, com o CBD, você ainda acaba pensando nas entidades uma hora ou outra. Ela vai se tornar uma persistência no banco. Mas a gente precisa gerar isso de qualquer forma, porque a nossa entidade tem essa responsabilidade de gerar isso. Isso é basicamente como a gente fez no ID, ou seja, eu posso passar o valor, uma data que já existe, aí eu tenho que continuar com essa data. E outro cenário também é que eu, por exemplo, não passo essa data, então eu tenho que devolver a data.

**[00:51]** Por exemplo, nesse caso aqui de baixo, nesse teste que a gente tem aqui, eu não estou passando nenhum ID, nem a data. Então logo ele gera um ID novo, que é uma entidade nova, e gera para a gente também uma data nova. Então a gente tem que trabalhar justamente com essa ideia. Eu vou começar fazendo o nosso teste, então aqui eu vou passar a data. Então eu vou testar os dois cenários, um que eu passo a data e o outro que eu não passo a data. Aqui eu vou passar um created, aí eu vou passar aqui que vai ser um new DateTime, e eu vou passar o TimeZone, que no caso vai ser um, posso deixar assim que ele passe o Now, mas no caso eu vou passar uma data específica, simulando como se tivesse uma data que foi persistida no banco, então eu teria aqui um string, e nessa string eu teria a data.

**[01:43]** Então eu vou passar aqui que é com ano, mês, dia, hora, minutos, segundos. Estou dando erro por quê? Obviamente porque a gente não tem o nosso createApp lá na nossa entidade vídeo. Se eu rodo aqui, vai falhar, e tem que falhar mesmo, maravilha. Vou lá na nossa entidade vídeo, e vou então criar esse cara do tipo DateTime. Então eu vou criar aqui, vou botar o atributo, protegido, que vai ser do tipo DateTime, com o nome de createApp. Temos a nossa createApp. Salvo aqui, aqui já tem que parar de dar erro.

**[02:30]** Ainda estou dando erro. Está dando uma série de erros aqui. Ah tá, porque eu não deixei esse parâmetro como opcional, e tem que ser, porque nem em todos os casos eu vou passar ele. Então para não deixar ele opcional, faço assim, e falo que o valor de if é NULL. Agora sim. Rodo esse teste aqui de novo, parou de falhar, e para a gente testar também o nosso update, ou seja, a nossa data ali, eu vou pegar o nosso createApp, e vou verificar se esse valor não é NULL. Na realidade esse cara aqui, como eu já passei a data, eu nem preciso verificar, eu vou fazer essa verificação neste de baixo. É este de baixo que a gente vai chamar de teste ID, uma teste ID, and createApp.

**[03:21]** Eu vou testar os dois. Porque nesse caso eu não passei nenhum título, e nem a data. Então logo, a nossa data, aquele createApp, não pode ser vazia. Ou seja, não pode ser NULL. Dessa forma aqui, não vai funcionar. Veja que não funcionou, porque justamente que o valor lá está NULL. Esse valor não pode ser NULL. Por quê? Quando eu não passo nada, ele vai assumir o valor de if que é NULL. Ou seja, eu deixei essa propriedade como opcional. Esse tributo está opcional. Então logo eu tenho que fazer a mesma lógica aqui. Pego a nossa data, verifico, olha. Informou. O nosso createApp está lá. Informou essa data, ou seja, passou um valor, e esse é o único valor que vai ser possível, o createApp, ou NULL.

**[04:08]** Se passou, beleza. Eu vou assumir que eu tenho esse valor. Caso contrário, eu vou criar uma nova data. Então eu passo NULL, dateTime, e ele vai gerar uma data atual com o time de tempo atual. Perfeito. Então com isso a gente gera a nossa data. Se eu voltar aqui agora, e logo o nosso teste passou. É exatamente isso que a gente precisa. Então é isso aí, e bora para a nossa próxima aula.

---

← [Testar e adicionar id dos cast members na entidade de vídeo](../m20-entidade-video/f338-m20-a07-testar-e-adicionar-id-dos-cast-members-na.md) · [Objeto de valor vs entidade](../m20-entidade-video/f338-m20-a09-objeto-de-valor-vs-entidade.md) →
