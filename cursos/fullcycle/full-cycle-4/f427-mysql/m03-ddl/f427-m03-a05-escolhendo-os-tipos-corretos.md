---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "DDL"
aula: 5
titulo: "Escolhendo Os Tipos Corretos"
duracao: "05:29"
status: transcrita
conteudo_id: 19055
video_id: "abb645e0-a92c-46d0-a6c8-eae305ab9de7"
temas: []
---

# Escolhendo Os Tipos Corretos

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [DDL](f427-m03-ddl.md)

← [Constraints](../m03-ddl/f427-m03-a04-constraints.md) · [InnoDB X MyISAM](../m03-ddl/f427-m03-a06-innodb-x-myisam.md) →

## Transcrição

**[00:00]** Continuando aqui, agora eu vou falar de alguns pontos bem interessantes e importantes, se você está bem familiarizado. Vou criar aqui uma tabela de exemplos. Create, Table, Example. Beleza? Então eu vou criar aqui o nosso ID, bem padrão. E eu vou criar outras colunas aqui só para explicar. A gente tem uma coluna, por exemplo, para armazenar VARCHAR e CHAR. Como que é? A gente utilizou aqui o VARCHAR. Então, eu defino que vai ter, por exemplo, 150 caracteres. Mas imagina que eu guardei nesse e-mail aqui apenas 10 caracteres. Então, logo, quando você tem um VARCHAR e ocupa apenas 10 caracteres, ele ocupa só o necessário.

**[00:47]** Ele ocupa só o necessário. Mas, se eu vir aqui e defino, por exemplo, uma coluna F, definir lá com CHAR de, sei lá, vou colocar 20. E eu falar que ela pode ser nula. Beleza? Então, se eu defino ela com 20, vou anotar de novo, melhor. Então vai ser obrigatório informar esse valor. Se eu definir ela com 20, independente se eu guardei, por exemplo, em questão de F, eu coloco G, O, S, P, R, J e por aí vai, eu vou ocupar só dois caracteres. Mas, se eu definir ela com CHAR automaticamente, ele vai sempre guardar em memória, ele sempre vai armazenar 20 caracteres. Então, ele vai ocupar esse espaço.

**[01:35]** Então, quando você tem algo muito bem definido, por exemplo, F, eu vou guardar apenas dois dígitos, então seja bem restrito. Procure utilizar o CHAR, ou seja, procure utilizar CHAR, mas sempre seja bem específico nesse sentido de limitar. Então, nesse caso de F, utilize apenas dois. No caso aqui do e-mail, você pode colocar uns 150, beleza? Mas ele vai ocupar apenas o que for necessário. Beleza? Então, dá essa distinção entre CHAR versus VARCHAR. O próximo a gente tem também... É um DateTime, então vou colocar aqui, ó, Data, chamado do tipo DateTime. Você tem apenas o Date e o DateTime. Qual que é a diferença aqui do Date? O Date, o DateTime, o Date mais comum você armazena sua data, e o DateTime você armazena data e hora.

**[02:28]** Mas, qual que é a diferença dele para esse outro aqui, ó, chamado, por exemplo, CreatedAt, você vai ver muitas colunas com CreatedAt, sendo timestamps. E o valor padrão, quando você não informa, ele vai pegar o current timestamp. Qual que é a diferença do DateTime para o timestamp? Já que ambos são para armazenar data e hora. O DateTime, se você passa uma data para ele, ele não sofre conversão do fuso horário. Ele vai simplesmente pegar aquela data que você passou, data e hora, e persistir ela. Já o timestamp não. Ele pega essa data e hora em UTC e converte automaticamente para o fuso horário da sessão. Que é justamente o fuso horário que está sendo utilizado no projeto. Então, ele faz uma conversão de acordo com o fuso horário, de acordo com o fuso horário.

**[03:16]** Então, ele armazena até um formato um pouquinho diferente ali, Se você ver o dado armazenado em si. Então, se quando você utilizar este e este. Então, imagina que a gente tem aqui um sistema de agendamento. Então, você vai colocar um DateTime, porque ali você tem uma data que não vai sofrer mutação no momento de ser persistida. Vai ser uma data fixa, então um lembrete. Aniversário, algum vencimento, você coloca um tipo DateTime. Agora, imagina que você tem um log ou uma própria coluna chamada CreatedAt. Deixa eu até colocar aqui o nome mais certo: CreatedAt. Que é a data que esse registro foi persistido. Então, nesse caso aqui, não tem nenhum problema você colocar ele com timestamps. Ainda define o valor default para quando não for informado, pegando timestamps atual. Então, sem problema nesse caso aqui. Então, muito comum você ter um CreatedAt e um UpdatedAt também.

**[04:06]** Só que com o UpdatedAt você não coloca nenhum valor default. Assim, você deixa ele sendo não. Beleza? A gente pode até colocar aqui só um update. Sempre que atualizar ali, atualizar o registro, automaticamente ele vai e persiste um valor nessa nossa tabela aqui, nessa nossa coluna. Beleza? Então, essa que é a diferença entre o DateTime, o Time e o Timestamps. Beleza? Outra opção que a gente tem também é o decimal e o float versus decimal. O float, você pode utilizar ele para armazenar valores, mas tem que tomar um cuidado se você estiver trabalhando com um sistema de projeção monetária, ele é o valor aproximado, então ele sofre com arredondamento.

**[04:59]** Já o decimal não, ele é um valor exato. O decimal você define casos decimais, etc. Então, sempre que você tiver um sistema onde você vai guardar aqui, por exemplo, um amount, para guardar um valor, então, procura utilizar decimal. Então, vai ter 10 casas e até 2 vírgulas após a direita. Então, só cuidado quanto a isso. Então, feito isso aqui, está tudo certo. Então, esse aqui é o decimal. Para valores precisos, utilize sempre o decimal.

---

← [Constraints](../m03-ddl/f427-m03-a04-constraints.md) · [InnoDB X MyISAM](../m03-ddl/f427-m03-a06-innodb-x-myisam.md) →
