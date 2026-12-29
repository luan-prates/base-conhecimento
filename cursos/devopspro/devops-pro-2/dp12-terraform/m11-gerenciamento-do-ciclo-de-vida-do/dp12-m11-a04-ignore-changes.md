---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Gerenciamento do Ciclo de Vida do Terraform"
aula: 4
titulo: "Ignore Changes"
duracao: "05:38"
status: transcrita
conteudo_id: 293
video_id: "297805a4-e3d7-4e78-ac45-8a125f3a2250"
temas: []
---

# Ignore Changes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Gerenciamento do Ciclo de Vida do Terraform](dp12-m11-gerenciamento-do-ciclo-de-vida-do.md)

← [Prevent Destroy](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a03-prevent-destroy.md) · [Replace triggered by](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a05-replace-triggered-by.md) →

## Transcrição

**[00:00]** Agora, eu quero te mostrar um outro recurso que é o Ignore Change. Sempre que eu mexo aqui com o meu projeto Terraform, qualquer alteração que eu faço, ele vai levar em consideração. Eu sempre que altero aqui algum campo, como por exemplo, deixa eu vir aqui e colocar, por exemplo, uma tag. Quando eu coloco aqui uma tag e faço essas alterações no meu projeto ele vai se comportar analisando a diferença e fazendo ali com que eu aplique, faça atualização, com que eu recrie dependendo do que eu estou alterando, mas nem sempre é isso é bom porque vamos fazer aqui um exemplo eu vou criar aqui meu projeto terraforme apply certo principalmente tag a gente vai ver aqui eu vou criar aqui o meu elemento de infraestrutura e vamos fazer aqui uma alteração nele. Deixei terminar aqui.

**[01:05]** Está lá. Foi. Agora vamos dar uma olhada aqui na infraestrutura que eu criei. VMWeb. E vamos imaginar o seguinte. Aqui eu não tenho tag alterada no meu projeto. Não tem nada aqui de alteração. Não adicionei tag, nada disso. E eu quero adicionar uma tag aqui na minha máquina só que eu não vou fazer isso no meu projeto terraform, não vou fazer isso no código vou fazer aqui direto por algum motivo eu quero fazer isso, quero colocar aqui desenvolvimento certo, isso pode acontecer, certo, eu vou salvar aqui a tag vou adicionar aqui outra sei lá aula de terraform adicionei aqui duas tags salvei aqui as tags que que vai acontecer se eu executar aqui um terraform apply pare e pensa aí que que vai acontecer se eu executar aqui um terraform Apply. Pare e pense aí. O que vai acontecer se eu executar aqui um Terraform Apply?

**[02:07]** Quando eu estou trabalhando com Terraform, ele sempre verifica o estado atual do meu projeto, como é que está ali o estado do meu projeto, com o estado atual lá no Cloud Provider e verifica se vai ter que fazer alteração, se vai ter que recriar, o que ele vai ter que fazer. Baseado no que eu fiz aqui. Criei o meu elemento no Terraform, meu recurso. Alterei meu recurso lá fora do Terraform. Quando eu executar aqui o Apply, não vou nem executar aqui o Apply, vou executar aqui o Plan. O que vai acontecer? Vamos dar uma olhada. Olha que interessante. Ele diz, olha, O que vai acontecer? Vamos dar uma olhada. Olha que interessante. Ele diz, olha, tem uma alteração para ser feita. Eu tenho aqui duas tags que fazem parte do recurso, só que eles não estão no código Terraform.

**[02:59]** Só que eu quero isso. Eu quero realmente isso. Que o meu recurso. Ele tem essas tags. Mas ele não foi criado no projeto Terraform. Não quero fazer por algum motivo. Isso pode acontecer. Só que se eu vir aqui. Desavisado. Executar aqui um apply. Executo aqui um apply. E yes. Vamos lá. E alterou. Se eu vir aqui novamente, dá um refresh aqui, vamos ver o que vai acontecer, tá lá, acabaram as minhas tags. Então, isso para mim vai ser um problema. É aí que entra esse outro recurso que eu quero te mostrar mostrar que é o ignore change onde eu venho aqui no meu projeto terra form certo e adiciona aqui a life cycle já tá aqui embaixo vou só alterar aqui o prevent destroy e eu coloco aqui ó ignore change aí ele diferente dos outros ele recebe aqui uma lista, onde eu vou colocar aqui o que eu não quero que ele analise.

**[04:09]** Eu quero colocar aqui alguns campos, alguns atributos que ele não vai levar em consideração para fazer alteração no recurso no projeto Terraform. Então, dessa forma aqui aqui agora eu posso vir aqui botar o desenvolvimento posso botar aula de terra form posso botar aqui o tag botar aqui ambiente ou então funciona maravilhoso aqui ó save certo save, certo? Coloco aqui. Vou salvar aqui. Já está salvo. Dou um plan e vamos ver o que vai acontecer. Olha lá. No chance. Não tem nenhuma alteração para ser feita.

**[05:00]** Eu não preciso fazer nenhum processo aqui porque, beleza, o estado está como eu desejo. Mesmo que eu tenha adicionado tags fora do meu projeto Terraform. Então, se você tem alguma resource no teu recurso, que você vai mudar manualmente, seja por linha de comando, seja por interface web, seja, cara, qual for a forma que você vai fazer essa alteração, cara, é importante que você utilize esse recurso para que ele não seja rastreado no projeto Terraform e não faça nenhuma alteração que você não queira que ele faça.

---

← [Prevent Destroy](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a03-prevent-destroy.md) · [Replace triggered by](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a05-replace-triggered-by.md) →
