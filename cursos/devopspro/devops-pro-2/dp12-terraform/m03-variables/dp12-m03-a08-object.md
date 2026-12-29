---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Variables"
aula: 8
titulo: "Object"
duracao: "03:44"
status: transcrita
conteudo_id: 252
video_id: "e71b1786-ce38-4b97-ad58-fae234cf1742"
temas: []
---

# Object

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Variables](dp12-m03-variables.md)

← [Set](../m03-variables/dp12-m03-a07-set.md) · [Tuple](../m03-variables/dp12-m03-a09-tuple.md) →

## Transcrição

**[00:00]** E agora eu tenho também um outro tipo, que é o tipo objeto. Esse cara, eu posso colocar valores mais complexos nele. Como assim, Fabrício? Desse jeito aqui, eu vou botar aqui o object, certo? E a declaração aqui do meu objeto, eu vou mudar. Eu vou declarar aqui por exemplo região e vou dizer que a região é um string vou botar aqui que a opção de máquina é aqui uma string também certo e que sei lá fazer backup é aqui um tipo booleano.

**[00:48]** Eu estou especificando aqui um tipo complexo de parâmetro. E aqui na hora de declarar, eu vou fazer a declaração da mesma forma que eu fiz ali, ou melhor, parecido ali com o map, só que respeitando aqui esses parâmetros que na verdade eles esses valores aqui esses campos eles não são chaves necessariamente são propriedades né quem trabalha aí com orientação objeto já tá um pouco mais acostumado com esse tipo de estrutura né parecido também com o struct vai em estrutura de gol do até de ser né então aqui eu coloco deixa eu botar aqui New York se diz um posso colocar aqui sei lá botar uma vírgula aqui e botar a opção de máquina Opa botar aqui opção de máquina, opa, botar aqui opção de máquina, aí eu boto, sei lá, máquina média, só para a gente ter aqui como exemplo aqui fazer backup eu boto como não, boto aqui falso beleza, e agora eu consigo trabalhar também com esses dados aqui, só que agora eu consigo trabalhar também com esses dados aqui só que agora vou fazer o seguinte eu vou pegar aqui na minha configura conteúdo. Var.conteudo.

**[02:27]** Ponto. Deixa eu pegar aqui. Ponto região. Certo? Pegar aqui, região. Botar aqui os outros campos. Região, opção de máquina, beleza, fazer backup, certo? Isso tudo, coloco dessa forma. Posso vir aqui, botar aqui no tf-vars também. Vou deletar esse carinha, aí eu altero aqui, mas você já entendeu, né, que eu posso botar também tfvars, e aqui eu vou pegar aqui, terraform, fmt, deixa eu dar uma formatadinha, né, porque ficou meio bagunçado, e agora terraform apply, aplico, ah lá, yes. Vamos ver aqui. Olha lá. Ele me mostrou aqui os valores.

**[03:31]** Então, consigo adicionar esses tipos complexos. Caso queira especificar valores que estão relacionados num bloco só, faz sentido utilizar o Object.

---

← [Set](../m03-variables/dp12-m03-a07-set.md) · [Tuple](../m03-variables/dp12-m03-a09-tuple.md) →
