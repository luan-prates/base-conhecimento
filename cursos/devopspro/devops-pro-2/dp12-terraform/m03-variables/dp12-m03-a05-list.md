---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Variables"
aula: 5
titulo: "List"
duracao: "04:03"
status: transcrita
conteudo_id: 249
video_id: "b163f7db-84be-43d7-b3a7-6a5927762686"
temas: []
---

# List

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Variables](dp12-m03-variables.md)

← [Boolean](../m03-variables/dp12-m03-a04-boolean.md) · [Map](../m03-variables/dp12-m03-a06-map.md) →

## Transcrição

**[00:00]** Então, já mostrei aqui string, number, bool. Agora, eu vou te mostrar um tipo aqui mais complexo. Vou te mostrar o tipo list. O list é uma lista. Não é como se fosse um array, né? Quando se trabalha com programação. E para declarar esse cara, eu vou utilizar aqui o list. E eu vou passar aqui o tipo que eu vou receber de lista funciona se eu colocar aqui sem o tipo funciona e eu tô botando até no lugar errado funciona se eu colocar aqui sem o tipo funciona mas o legal é você colocar aqui ó então vou botar aqui como uma lista de máquinas de máquinas virtuais vou botar aqui máquina 01 vou botar aqui máquina 02 vou copiar aqui máquina 03 máquina 04 certo? E aqui eu consigo aplicar. Lógico que eu não posso botar valor aqui, deixa eu comentar aqui, para não ter nada, certo? Opa, deixa eu deletar aqui e aqui eu executo o apply, olha lá, vamos ver ah, então, o que acontece aqui? no caso aqui eu executei, né? tô passando aqui uma lista para um conteúdo que me espera uma string, ai

**[01:48]** como é que eu faço isso? como é que eu vou fazer para passar esse valor corretamente aqui? aí é que está a parada, o que eu vou fazer? eu vou pegar só um dado, eu vou botar aqui o valor que eu vou usar de máquina, é, e aí, aquele esquema, estou trabalhando com uma lista, com um array, vou colocar aqui um índice, como eu faço em linguagem de programação, fecho aqui, beleza, e aí eu consigo executar de boa. Olha lá, aí beleza. Como eu falei, eu posso colocar aqui sem o tipo, ou eu posso colocar aqui o tipo também, string, aí ele vai aceitar de boa, não mudou nada.

**[02:41]** Posso botar aqui uma lista de valores numéricos também. Aí eu tenho que botar 1, 2, no caso estou utilizando aspas, 1, 2, 4, 5 e aí mesma coisa aqui. aqui, eu executar, ele vai de boaça. Coloco aqui, no caso 1, opa, vou voltar aqui, no caso eu peguei aqui o índice 0, posso pegar aqui o índice 2, aí eu vou mudar aqui também, vou colocar aqui o meu conteúdo igual aqui o meu array com valores, vou botar aqui 10, vou aplicar, beleza, aqui a conteúdo é 10 então eu contigo lista consigo passar aqui uma coleção aqui no caso eu tô trabalhando só pegando aqui com índice mas depois eu vou mostrar como fazer por it dá para fazer por it no terraforme inteirar e os valores tá mas é importante focar aqui nos tipos de valores de

---

← [Boolean](../m03-variables/dp12-m03-a04-boolean.md) · [Map](../m03-variables/dp12-m03-a06-map.md) →
