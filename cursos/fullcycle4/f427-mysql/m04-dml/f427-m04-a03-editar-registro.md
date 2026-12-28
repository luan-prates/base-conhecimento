---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "MySQL"
modulo: "DML"
aula: 3
titulo: "Editar Registro"
duracao: "03:48"
status: transcrita
conteudo_id: 19060
video_id: "04fa3ef5-572c-4518-9437-547e3267cfff"
temas: []
---

# Editar Registro

[Full Cycle 4.0](../../00-full-cycle-4.md) › [MySQL](../f427-mysql.md) › [DML](f427-m04-dml.md)

← [Select](../m04-dml/f427-m04-a02-select.md) · [Deletar Um Registro](../m04-dml/f427-m04-a04-deletar-um-registro.md) →

## Transcrição

**[00:00]** Então agora, o próximo passo, pensando em DML, nós vamos editar um registro. Então, por exemplo, eu tenho um registro lá que por qualquer motivo ele foi inserido de forma errada. Ou simplesmente quero alterar alguma informação. Então eu vou criar aqui um outro registro, chamar aqui de joindoe2. joindoe2, tudo aqui eu mudei para outras informações. E ele está inativo, eu posso mandar qualquer coluna que eu quiser, beleza? E como que eu faço pra atualizar? Então eu faço um update, customer, set, aí que eu passo o nome das colunas que eu quero alterar, então eu tô alterando apenas o status, passando ativo, e qual que é o critério de seleção? Esse work é extremamente importante, por isso existe muita piadinha no nosso meio da tecnologia que é o update sem where, porque se eu rodo só isso daqui, e no caso aqui o workbench ele não vai aceitar, porque ele tem por padrão uma travinha aqui que não permite um update geral, então se eu tentar rodar aqui ele tem um...

**[01:01]** Uma trava. Eu tenho um safe update ativado. Mas dependendo de onde você estiver rodando, isso aqui não existe essa trava. E mesmo aqui no Workbench tem como você desativar essa trava. Então muito cuidado com o update sem where. Porque esse work é importante. Eu estou falando apenas do registro de ID. E aqui eu pego o ID que eu quero editar. Então eu vou inserir esse registro aqui. Primeiro. Só para eu ter o ID dele. Vou inserir. Beleza. Inseri. Bonitinho. Vou selecionar aqui. eu posso usar com esse mesmo, é bem simples, tem que vai ver dele que é o 4 e ok, então que eu vou alterar o registro cuja a coluna ID é igual a 4, obviamente eu podia utilizar qualquer coluna que o valor é um, podia utilizar o e-mail aqui, seria uma alternativa também, já que o e-mail é único, daria certo sem problema se o e-mail for mais fácil de identificar, porque normalmente na maioria dos sistemas, aí não tem uma estatística exata, mas eu chuto que acima de noventa por cento, a maioria dos updates, deletes, etc, é em cima da coluna ID.

**[02:03]** É mais uma facilidade, no sentido de comodidade. Certo? Então eu vou dar aqui a coluna status. Se eu quiser alterar outras colunas, eu também posso. Então eu vou rodar esse aqui primeiro. Primeiro eu vou deixar até aqui acima. Vou rodar só esse daqui de cima. Rodou com sucesso. Uma linha alterada. Roda a linha de baixo agora. E veja que mudou o status dele para ativo. Antes ele estava com o status inativo. Ah, mas agora eu quero mudar não só o status, eu quero mudar o nome dele também. Quero mudar aqui o name para John Doe 2. John Doe Updated. Eu quero mudar também, então vai colocando vírgula e as colunas. John Doe Updated.

**[02:50]** Então veja que eu posso ir colocando aqui todas as colunas que eu quero editar. Vou colar aqui, rodo só isso daqui. Vou selecionar novamente para conferir. E beleza. E esse mesmo select aqui também, o mesmo R que eu apliquei ali em cima, eu posso aplicar aqui também. Trazer apenas o nosso registro cujo ID, a coluna ID, é igual a 4. Posso fazer isso. Está aí. Perfeito. Então veja que ele alterou com sucesso os registros. E é bem simples o update. Sempre cuidado, obviamente, para colocar o R. Aqui no caso do Workbench, ele tem uma trava. Mas como eu disse, se você tivesse um CLI, não pegar o PMID, Min, Ou mesmo no Workbench, tem como você manipular isso e desativar essa trava.

**[03:37]** Então, sempre muito cuidado quando você for usar um update, delete, etc. Operações mais rigorosas, sempre se atente para rodar com o Air. Beleza?

---

← [Select](../m04-dml/f427-m04-a02-select.md) · [Deletar Um Registro](../m04-dml/f427-m04-a04-deletar-um-registro.md) →
