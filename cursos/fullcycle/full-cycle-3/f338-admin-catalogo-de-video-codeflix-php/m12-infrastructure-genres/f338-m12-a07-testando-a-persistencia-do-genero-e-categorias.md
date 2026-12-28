---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Infrastructure genres"
aula: 7
titulo: "Testando a persistência do gênero e categorias"
duracao: "10:52"
status: transcrita
conteudo_id: 8026
video_id: "c0fdc9b2-2ee2-4761-bd3d-6da2d208a79e"
temas: []
---

# Testando a persistência do gênero e categorias

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Infrastructure genres](f338-m12-infrastructure-genres.md)

← [Testando a persistindo do gênero](../m12-infrastructure-genres/f338-m12-a06-testando-a-persistindo-do-genero.md) · [Testar e implementar o find genre by id](../m12-infrastructure-genres/f338-m12-a08-testar-e-implementar-o-find-genre-by-id.md) →

## Transcrição

**[00:00]** Então, agora a gente vai fazer o nosso teste mais legal, que é o seguinte, se eu passo agora, por exemplo, as categorias que é para persistir no banco junto, ele já tem que persistir, ou seja, criar um relacionamento entre gênero e categorias, já tem que funcionar, e também se eu passo em válido, será que vai absorver o back, o que vai acontecer com a nossa exception, então a gente tem que testar isso. Vou mostrar um novo teste aqui, no nosso gênero-eloquente-repositório-teste, chamar de testInsertWithRelation, beleza, então aqui eu vou criar uma entidade que eu quero que persista dessa vez, o Entity, aí a gente pega aqui a nossa Entity, gênero, vou criar um newEntityGênero, porque eu vou persistir, o name aqui tanto faz, só vou passar o nome válido para não gerar uma exception aqui, beleza, e agora eu chamo o nosso repositor, insert, e eu vou mandar persistir essa entidade aqui, que é o nosso novo gênero.

**[01:20]** Ok, aqui a gente já sabe que vai funcionar, já passou certinho, já testou isso, mas agora, eu vou pegar algumas categorias, vou gerar umas categorias aqui, então eu pego o nosso CategoryVector, vou criar aqui, count, 4 categorias, e mando criar, create, beleza, nesse momento aqui eu tenho 4 categorias, eu posso utilizar aqui o plug, para pegar apenas o ID dessas categorias, e no final aqui, eu passo aqui o array, então eu tenho o array dessas categorias, nem precisa, porque no caso, a gente vai inserir essas categorias, ou seja, simulando como se fosse entrado aqui um usuário, passando o nosso useCase ali, etc, então o que a gente pode fazer?

**[02:29]** Olha só, temos as categorias, a gente põe um loop, um forEach, pega as nossas categorias, joga para a variável categoria, pega o nosso Gen, chama o nosso EdgeCategory, e passa que a gente vai dividir a categoria, então pega a categoria, ID, beleza, e agora a gente tem a categoria Gen, com as nossas categorias, só falta dar um db aqui, um dump, só para ver o que tem, se você quiser, um dump, ou do teste, aqui, as categorias, então veja o que é, beleza, então já estou passando agora para o nosso repository, tanto a categoria quanto os Generas, ou seja, tanto o Genera quanto as categorias que é para testes juntos, então aqui agora muda a implementação, aqui no nosso insert, eu não vou simplesmente inserir a categoria no banco, eu vou agora inserir a categoria, mas também eu vou verificar se existe Generas, ou seja, vou inserir o Genera, que é o que a gente está fazendo aqui, vou chamar de Generas, para não estar confundindo, e também vou inserir o relacionamento, ou seja, se tiverem categorias para serem inseridas juntos, posso ter que no mesmo método, ou separar um método específico para isso, então pega a nossa entidade Generas, nela a gente tem as categorias, categorias, aí diz, só tem a referência, beleza, como isso

**[04:13]** aqui é um array, possui um count, se a quantidade for maior do que 0, que é a quantidade de eu vou pegar o Genera que acabou de ser persistido no banco, e aqui nesse momento eu vou utilizar o relacionamento que a gente tem lá no modo de Genera, eu pego o Categories, e a gente pode utilizar o Sync, Sync para todos os casos, então o Sync vai sincronizar no banco esses categorias, então o Sync eu passo as categorias que é para sincronizar, ou seja, vincular o Genera com essas categorias que eu tenho aqui, só isso e nada mais, o Laro vai de graça para fazer isso, mais fácil do que isso eu sinto muito, perfeito, e a gente vai inserir o relacionamento de menos para menos, vamos passar isso para cá, agora a gente tem aqui o nosso Response, e eu vou dar um debug nisso, o Response vai me retornar simplesmente o Genera, se eu puder fazer o Genera retornar também já com as categorias, aí fica a teu critério também, por exemplo aqui, observa que a gente tem as categorias, inclusive as categorias que vão persistir no banco e tudo, mas eu não estou retornando nessas categorias aqui, mas se for uma informação relevante, vai sentir dependendo colocar, aí vai de cada caso, porque vai retornar apenas isso, ou seja, apenas o que foi persistido, opa, deu uma falha aqui, vamos ver o porquê, está passando um NULL e ele espera um interval,

**[06:05]** está errado aqui, vamos ver se isso aqui é para, ok, agora é outro erro, não estou conseguindo pegar o ID, vamos ver aqui, não estou conseguindo pegar o ID, porque agora eu converti ele para array, vou dar um debug só para ver o que tem aqui mesmo, um array, perfeito, aqui para pegar um array, como eu converti para array, faço assim, agora de novo, agora é um outro erro, pelo mesmo interval, tem um erro na aliança 63, nosso gender, aqui que pode estar errado, vou dar um debug nesse cara aqui, para ver o que ele está me retornando, porque teoricamente, categorias id, teoricamente não, é um array, olha, tem um NULL, vamos ver se vai pegar o ID mesmo, vamos categorizar id, o que a

**[08:03]** gente pode fazer aqui, vou verificar se estou conseguindo recuperar aqui o nosso gender que eu recebo aqui, vamos deber nele, volto aqui, rodo o teste de novo, só para ver o que tem lá, certo, temos sim o categoria id, realmente existe, inclusive eu tinha que ter feito esse debug antes e ele tinha pegado mesmo, só que não estou conseguindo, se eu fizer aqui, categoriza id, eu vou conseguir pegar, porque aqui embaixo eu não consegui, porque a gente renomeou a variável, vou chamar aqui gender db, para não ter confusão, para não ter erro, eu vou chamar db, é isso, agora sim, o Diana acabou de ser persistido no banco, pego ele aqui, faço o sync, agora sim, vou remenhar aqui, rodo de novo, beleza, passou, está só o nosso debug aqui, perfeito, exatamente como tem que ser, veja que persistiu lá no legal, já está dando certo aqui, e agora o que a gente pode fazer, a gente pode verificar se realmente inseriu esses relacionamentos, porque a gente já sabe que, por exemplo, se eu quiser verificar se inseriu esse registro no banco, eu posso verificar, por exemplo,

**[09:46]** as respostas, id, e verificar se realmente persistiu ele, rodo aqui, passou, perfeito, está lindo, e agora vou verificar também se persistiu as categorias, vamos fazer a situação database count, então o que a gente pode fazer, tabela, no caso qual tabela, categorias, não categorias, aqui relaciona a categoria com o gender, e aqui eu passo a quantidade de registros que tem que ter lá, quantos registros tem que ter lá, quantas categorias a gente passou? 4, então tem que ter 4 lá, vou verificar, tem 4 registros lá, se tiver, inseriu certinho, se não tiver 4 registros nessa tabela, passou, perfeito, então veja que a gente inseriu o gender, e eu inseri também, no caso aqui, as categorias do gender, funciona perfeito.

---

← [Testando a persistindo do gênero](../m12-infrastructure-genres/f338-m12-a06-testando-a-persistindo-do-genero.md) · [Testar e implementar o find genre by id](../m12-infrastructure-genres/f338-m12-a08-testar-e-implementar-o-find-genre-by-id.md) →
