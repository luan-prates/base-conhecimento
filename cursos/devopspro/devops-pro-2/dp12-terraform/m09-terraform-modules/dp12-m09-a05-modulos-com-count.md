---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Terraform Modules"
aula: 5
titulo: "Módulos com count"
duracao: "04:29"
status: transcrita
conteudo_id: 274
video_id: "bff77f56-cb9c-4910-822f-5829ebf4059e"
temas: []
---

# Módulos com count

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Terraform Modules](dp12-m09-terraform-modules.md)

← [Módulo com depends_on](../m09-terraform-modules/dp12-m09-a04-modulo-com-depends-on.md) · [Criando um módulo na prática](../m09-terraform-modules/dp12-m09-a06-criando-um-modulo-na-pratica.md) →

## Transcrição

**[00:00]** Posso também utilizar o meta-argumento count. Então, eu vou dar um clear aqui. Vou executar o destroy. Já destruiu aqui. Beleza. E eu vou fazer o seguinte. Eu vou matar aqui esse depends on. Eu vou matar esse segundo módulo aqui. Porque eu vou criar dois módulos de uma forma inteligente. Eu vou utilizar o count, que é o meta-argumento em que eu defino a quantidade de recursos que eu quero criar. Vamos botar aqui, sei lá, quatro. E aí, no caso aqui, eu vou mudar. Eu vou colocar aqui o count.index. E agora, eu aplico novamente opa, cadê aqui? vou botar aqui o apply. Ah, deu erro aqui no output, né?

**[00:58]** porque eu alterei aqui e não alterei o output. O output eu posso até fazer uma alteração aqui interessante vem aqui ele vai me dar agora a lista de nomes de cada um. Vem aqui, opa beleza aplico aqui, vão apply, quero, yes. Ele me dá a relação de nomes do patch 1, patch 2 e aqui ó, arquivo 0, 1, 2, 3 e por aí vai. Então eu posso utilizar o depend zone, posso utilizar um count e também posso utilizar o for it. Para isso eu vou fazer o seguinte, eu vou vir aqui e vou criar aqui, vou tirar aqui esse count, vou usar aqui o for it, no caso aqui eu já vou declarar, não vou botar aqui 4, 0203 e aqui eu vou botar o it.key dessa forma, deixa eu ver aqui, tá tudo certo e aqui no output, para não dar esse mole novamente, eu vou fazer essa alteração aqui. Beleza? E agora eu vou aplicar. Vamos ver o que vai acontecer.

**[02:49]** Vamos Apply. Olha aqui que interessante. Olha, eu estou utilizando aqui o for it, só que eu tenho que especificar o uso de um map ou um set de strings. Aqui não fica claro, pode ser uma lista, e ele só funciona com set ou com map. Então eu vou utilizar aqui a função toSet, que a gente define essa lista aqui, ou esse valor aqui, como um set. Se eu olhar lá na documentação do Terraform, tem lá esse cara, que transforma aqui num set para mim. Então, dou um apply, funcionou. Dou um yes aqui. E aí vai lá e me mostra o resultado, nome do patch, aí me mostra aqui no caso como um map, como uma coleção aqui para mim né e define como na verdade ele dá uma lista com os sete né com maps na verdade onde eu tenho aqui ó aqui o nome de cada um.

**[04:08]** Nome patch 2 e por aí vai. Beleza? Então, eu consigo utilizar todos esses recursos com o módulo. E isso, cara, facilita muito, porque você tem esse reaproveitamento e você ainda pode utilizar os meta-argumentos. Mas a gente vai ver isso agora na prática, porque a gente vai criar um projeto do zero utilizando o conceito de módulo.

---

← [Módulo com depends_on](../m09-terraform-modules/dp12-m09-a04-modulo-com-depends-on.md) · [Criando um módulo na prática](../m09-terraform-modules/dp12-m09-a06-criando-um-modulo-na-pratica.md) →
