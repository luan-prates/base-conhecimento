---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: Assinaturas com PHP (Back-end)"
modulo: "Validando a Entidade de Plano + TDD"
aula: 4
titulo: "TDD adicionando comportamento na entidade"
duracao: "06:08"
status: transcrita
conteudo_id: 12779
video_id: "fe590a38-a098-4d8b-b7ca-12f41b8b2928"
temas: []
---

# TDD adicionando comportamento na entidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: Assinaturas com PHP (Back-end)](../f340-microsservico-assinaturas-com-php-back-end.md) › [Validando a Entidade de Plano + TDD](f340-m06-validando-a-entidade-de-plano-tdd.md)

← [TDD validando a description da entidade](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a03-tdd-validando-a-description-da-entidade.md) · [TDD validar a mudança dos valores da entidade](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a05-tdd-validar-a-mudanca-dos-valores-da-entidade.md) →

## Transcrição

**[00:00]** O próximo passo agora para deixar nossa entidade menos anêmica possível é justamente adicionar comportamentos nela. Para isso, a gente adiciona um comportamento onde eu mudo o estado dessa entidade. Que seria, por exemplo, suponho que ela tivesse um ativo e um inativo. Aí eu poderia ter uma função, um método dentro dessa entidade justamente para alterar esse estado dela. No caso aqui, a gente vai ter um comportamento, um método que justamente muda o valor do nome e da description. Pode ser um método para cada, mas aqui já está o suficiente. Então vamos começar primeiramente pelo nosso teste. Vamos abrir aqui o nosso plan test. E vamos trabalhar aqui. Vou utilizar aqui o it, já que a gente utilizou ele nos outros para seguir a mesma linha. Colocamos nesse arquivo de teste aqui.

**[00:47]** Então o que a gente vai fazer? Vamos criar aqui a nossa entidade, novo plano, recebe new plan. Vamos criar aqui um plano certinho. Então aqui eu vou passar um name, um name certinho. A nossa description também passa uma description. Beleza, então teoricamente eu tenho uma entidade aqui no estado correto.

**[01:39]** Então agora o que é que eu vou fazer? Por hora, vou simplesmente rodar o teste para ver se não quebrou nada. É importante a gente ir fazendo assim. Não quebrou nada, só deu um warning aqui porque a gente não fez nenhuma acertação. Mas pelo menos não estourou minha sépia. Então agora eu vou falar que precisa ter um método chamado update. E neste update eu posso passar um parâmetro. Eu vou ter que especificar o nome do parâmetro, name, por um novo nome. Então vou chamar name updated. E eu vou testar um segundo cenário, onde eu vou passar uma description. Eu vou deixar opcional, eu não vou alterar essa description não. A gente vai validar todos os cenários. E nessa description eu vou passar aqui um DESK updated.

**[02:28]** Beleza, ok. Estou dando erro, obviamente, porque o método update não existe. Depois que eu alterar, o que é que eu vou fazer? Agora eu faço a nossa expectativa. Então eu pego o nosso plan, pego o name e verifico. Verifico. Subi. Ele precisa ser igual a este valor que a gente alterou. Para verificar se realmente alterou. Beleza. E o mesmo vale para a description. Nossa description. Deve ser com o nome de DESK updated. Agora seguindo bem a risco o TDD, o que é que a gente vai fazer? A gente vai implementar o nosso update com os parâmetros certinhos.

**[03:14]** Simplesmente para parar de dar o nosso warning. Vamos lá no nosso plan. Vamos implementar aqui o nosso método update. E depois a gente valida também em todos esses pontos. Vamos clicar aqui no public function, exatamente como manda lá. Update. Vamos lá com o retorno avoid. De jeito nenhum retorno. Ainda não está funcionando certinho, porque faltam nossos parâmetros. Vamos declarar aqui o nosso print name. E o nosso string description. Por hora eu vou obrigar os dois. Depois a gente muda esses comportamentos. Então uma vez que tem eles. Veja que aqui já parou de dar o erro. Mas não vai funcionar. Então se eu rodar aqui, agora vai falhar. Tem que falhar mesmo porque a gente não alterou os valores. Vou contar aqui o que tem e o que está esperando.

**[04:01]** Beleza. Então agora o que a gente faz? Nossa próxima etapa do TDD. Então pego o name. Manda receber o name que a gente pegou aqui. E o mesmo eu faço para a description. Depois a gente faz um teste só para validar também. Porque vai que eu coloco um nome com dois caracteres. Ainda não foi validado. A gente tem que garantir isso no teste também. Click, rodo e agora já passa. Maravilha. Então veja que passou seguindo bem a risca os princípios do TDD. A gente já pode validar nesse mesmo teste aqui. Um segundo cenário. Onde eu atualizo agora. Este valor.

**[04:48]** Agora eu quero atualizar apenas o nome. Não quero atualizar a description. Então veja que eu já tenho um erro. Porque a gente deixou a nossa description opcional. Então minha description tem que manter a mesma. Mas o nome, agora tem que receber o nome. Updated. Vou conferir aqui. Vou usar a nossa exceção. Está dando erro porque? Porque a gente obrigou a passar o nosso description. Agora eu posso deixar ele com o valor default de novo. Deixar ele com o valor opcional. Beleza. Veja que já parou de dar o erro aqui. Mas ele vai falhar. Por isso que é importante validar a description depois. Veja que falhou.

**[05:34]** Porque ele tentou aqui. Atualizar a description. Só que a description está com o valor NULL. E aqui é um valor string. Então o que a gente vai fazer? Eu verifico se tem description. Coloca a description. Caso contrário, pega a própria description que já tinha. Apenas isso. Se eu rodo aqui, provavelmente vai passar. Maravilha, passou. Então dessa forma a gente garantiu. O comportamento do nosso update. O que a gente tem que fazer depois? Obviamente agora falta validar. Isso a gente vai fazer na nossa próxima aula. Isso aí e bora continuar.

---

← [TDD validando a description da entidade](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a03-tdd-validando-a-description-da-entidade.md) · [TDD validar a mudança dos valores da entidade](../m06-validando-a-entidade-de-plano-tdd/f340-m06-a05-tdd-validar-a-mudanca-dos-valores-da-entidade.md) →
