---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "DML"
aula: 7
titulo: "AND, OR, NOT"
duracao: "06:53"
status: transcrita
conteudo_id: 19064
video_id: "58c9ae25-3504-440b-adcf-2f3ce3911c63"
temas: []
---

# AND, OR, NOT

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [DML](f427-m04-dml.md)

← [BETWEEN, IN, NOT IN LIKE](../m04-dml/f427-m04-a06-between-in-not-in-like.md) · [Order By](../m04-dml/f427-m04-a08-order-by.md) →

## Transcrição

**[00:00]** Agora eu vou mostrar outros operadores bem legais aqui também, que é o AND, OR e o NOT. Então vamos lá. Aqui, então, SELECT, utilizando as tabelas de CUSTOMERS. Aqui eu vou fazer um WHERE, vou utilizar aqui a coluna, por exemplo, quero trazer todos os registros, cuja, por exemplo, a gente já tentou um exemplo aqui de AND aqui em cima, cuja a idade, por exemplo, posso utilizar a idade, posso utilizar o estado, qualquer coisa que eu quiser. Então quero utilizar agora o STATE. cujo estado é igual a, por exemplo, SP, e a cidade seja São Paulo. Então, nesse caso aqui, eu estou trazendo para os usuários cuja cidade é SP e a cidade é São Paulo.

**[00:54]** Então, a gente tem que atender os dois critérios. Então, se o registro for, por exemplo, o estado do usuário tiver SP, mas a cidade tiver outra cidade, Ribeirão Preto, enfim, não importa, ele não vai trazer. Então, a gente tem que atender os dois critérios que a gente definiu aqui. É o nosso AND. Não precisa nem comentar porque está bem claro. Da mesma forma que a gente tem um AND, eu tenho aqui o OR. Então o OR aqui, para ficar um exemplo mais interessante, eu vou pegar apenas os registros do estado de São Paulo e do estado do Rio de Janeiro. Então nesse caso aqui eu estou analisando apenas os registros de São Paulo ou do Rio de Janeiro. É um ou outro. Então se o usuário for São Paulo ou Rio de Janeiro, vai retornar para mim.

**[01:40]** Não é a combinação nesse caso, mas agora atendendo algum dos critérios que eu defini aqui. Obviamente eu podia utilizar o IN também, seria válido. Mas eu queria só demonstrar que tem várias formas de você conseguir chegar no mesmo resultado. Beleza? Então essa aqui é uma das formas. Da mesma forma a gente tem o OR e o AND, a gente tem o NOT. Ou seja, que não atenda... um certo critério. Então, por exemplo, quero trazer todos os usuários que não sejam de São Paulo, por exemplo. Eu posso. Agora quero trazer aqui todos os usuários que não sejam de São Paulo. Poderia fazer diferente, mas eu posso aqui, com um NOT, isso aqui é válido. Então, por exemplo, estou fazendo todos os usuários que não sejam do estado WHERE, no caso aqui, NOT, São Paulo.

**[02:44]** Então, em vez de trazer usuários cujo ID, ou seja, cujo estado é de São Paulo, vou trazendo todos que não são de São Paulo. Se você quiser testar isso daqui, para validar que a query está certa, basta simplesmente dar aqui. Porque a gente tem o igual, certo? Mas, eu posso negar essa operação. Então, a gente tem o NOT também. NOT tem suas particularidades no sentido de ser utilizado, que às vezes nem sempre faz sentido utilizar ele. Porque em vez de utilizar aqui o NOT, muitas vezes você pode simplesmente fazer um que é diferente de São Paulo. Que o resultado obviamente seria o mesmo. Mas como eu disse, aqui a gente está chegando em diferentes formas de ter o mesmo resultado. Certo? Então, da mesma forma, a gente tem o AND, o OR, você tem o NOT.

**[03:31]** A gente ainda pode, nós podemos aqui, combinar. Então, por exemplo, como que eu combinaria valores aqui? Isso que vai muito do... cenário específico que você estiver trabalhando, depende muito do caso. Deixa eu pegar esse caso aqui. Se eu quiser combinar, quero trazer apenas do estado de São Paulo, ou seja, vou até jogar esse cara aqui para baixo para ficar mais fácil de ler. Isso aqui é uma formatação bem comum também, você faz SELECT, estereoscópico, você passa ali todas as colunas que tem aqui, FROM, aí o fontes pode deixar assim também, e fica bem separadinho. E o WHERE, e aqui a gente faz o nosso WHERE abaixo. Então, para mim, combinar, eu posso fazer isso aqui.

**[04:19]** Veja que interessante. Vou fazer aqui abaixo. Veja nesse exemplo aqui. Eu estou trazendo todas as colunas da tabela Customers, onde o estado seja São Paulo e, então precisa atender os critérios que estão aqui dentro, desse parênteses, que é bem igual à linguagem de programação, que você já está acostumado com lógica, seja o estado de São Paulo e cidade de São Paulo, ou o estado do Rio de Janeiro. E cidade do Rio de Janeiro. Obviamente aqui dentro eu podia passar um OR também. Dependendo do critério que você precisa. Vai muito do caso, vai muito do cenário que você precisa trazer o resultado. Mas isso aqui é totalmente possível. Então, eu estou trazendo apenas essa combinação. Onde o estado seja São Paulo, cidade de São Paulo. E o estado do Rio de Janeiro.

**[05:10]** E cidade do Rio de Janeiro. Então, veja que tudo isso aqui é possível. Eu ainda poderia combinar mais, obviamente. Fazer mais OR aqui. Fazer agora aqui de... Goiás e aqui a cidade sendo Goiânia. Então, veja que a gente pode ir combinando aqui para trazer vários cenários por cima. Então, trazendo três estados e três cidades desses estados. E aqui dentro a gente podia ir ainda mais longe. Então, por exemplo, agora eu vou até colocar esse cara aqui para baixo para a gente fazer algo mais interessante. No caso aqui de Goiânia, por exemplo, de Goiás, eu não quero trazer só do estado de Goiás, mas eu quero trazer das cidades. Posso ir fazendo aqui mais cidades de Goiânia ou de Anápolis, por exemplo, que é uma cidade de Goiás.

**[05:59]** Então, veja que a gente vai aumentando o leque de possibilidades. Então, de Goiás, eu trouxe tanto a cidade de Goiânia quanto de Anápolis. E, obviamente, a gente pode ir aumentando aqui o leque. Então, vou ficar atrás agora do Rio Grande do Norte. Vou trazer aqui a cidade, por exemplo, de Natal, capital. E deixa eu pensar em outra cidade aqui. Vou mostrar, olha. E eu ainda poderia trazer outras cidades também. Nem sei se existe essa cidade, mas se existir, Vai trazê-la aqui também, porque ela está dentro do nosso critério. Perceba que a gente pode ir combinando aqui vários fatores para trazer o resultado que a gente espera. Então perceba que a gente tem esse AND, OR e o NOT, que você pode combinar no Acquery para no final do dia trazer o resultado que você precisa para montar um relatório, para trazer uma informação, enfim. Então é assim que a gente pode...

**[06:49]** lidando e combinando aqui com vários cenários possíveis.

---

← [BETWEEN, IN, NOT IN LIKE](../m04-dml/f427-m04-a06-between-in-not-in-like.md) · [Order By](../m04-dml/f427-m04-a08-order-by.md) →
