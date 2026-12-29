---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Meta Arguments"
aula: 3
titulo: "Count"
duracao: "02:29"
status: transcrita
conteudo_id: 257
video_id: "a731d8b5-fc7b-4628-ba48-3712dc865526"
temas: []
---

# Count

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Meta Arguments](dp12-m04-meta-arguments.md)

← [Depends_on](../m04-meta-arguments/dp12-m04-a02-depends-on.md) · [for each](../m04-meta-arguments/dp12-m04-a04-for-each.md) →

## Transcrição

**[00:00]** Agora, um outro carinha que eu quero te mostrar é o count. Com o count, eu já consigo fazer umas mágicas aqui bem iradas. Eu consigo criar aqui uma estrutura de repetição dos meus recursos. Então, aqui no caso, eu vou deletar esse cara. E eu vou fazer o seguinte. Eu vou agora botar aqui o uso do count. Certo? Vou botar aqui o uso do count, certo? Vou botar aqui no caso 4. Digamos que eu quero criar 4 arquivos. E agora eu vou alterar aqui para ao invés dele fazer dessa forma a criação, ele vai fazer o seguinte. Ele vai criar aqui 4 vezes esse recurso. Então agora eu vou mudar aqui um pouquinho a nomenclatura.

**[00:48]** Porque aí eu tenho que colocar o nome criado dinamicamente. E aí eu boto var. Var, no caso. Aqui eu vou botar count.index. Certo? Eu estou trabalhando aqui com count. E aqui, eu vou botar a mesma coisa. Vou agora aqui, ó, aplicar. Terra form, apply. Certo? Don't yes. Aí, criou aqui novamente. E aqui, ó, olha a diferença agora. Ele criou aqui várias vezes, ali, vários arquivos, na verdade, mudando aqui o conteúdo utilizando aqui o count junto com o count.index e aí, eu tinha falado do var, eu posso colocar uma variable, posso criar aqui uma variable count, vou botar aqui contador, melhor, né?

**[01:43]** pra não gerar confusãoão e eu posso especificar aqui ó sei lá 10 né e pegar aqui diretamente ó var.contador e aí aqui eu aplico aplicando aqui ele vai lá e cria vários outros e eu tenho aqui de 0 até 9 se eu quiser botar para ele não começar com o 0 eu posso fazer isso aqui botar aqui index mais 1 a gente vai ver depois sobre essas expressões aritméticas e tal mas eu posso fazer isso aqui também, ele vai lá e recria para mim 1 a 10

---

← [Depends_on](../m04-meta-arguments/dp12-m04-a02-depends-on.md) · [for each](../m04-meta-arguments/dp12-m04-a04-for-each.md) →
