---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Estado no Terraform"
aula: 5
titulo: "Terraform taint e Untaint"
duracao: "07:53"
status: transcrita
conteudo_id: 281
video_id: "8d6c84b0-3fbe-4ba9-8068-c8dff5a6d955"
temas: []
---

# Terraform taint e Untaint

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Estado no Terraform](dp12-m10-estado-no-terraform.md)

← [Terraform graph](../m10-estado-no-terraform/dp12-m10-a04-terraform-graph.md) · [Terraform move](../m10-estado-no-terraform/dp12-m10-a06-terraform-move.md) →

## Transcrição

**[00:00]** Existem casos em que, cara, eu criei ali um recurso, mas por algum motivo eu quero recriar. Não foi criado da maneira correta, talvez você configurou ali de uma maneira que você não curtiu, executou ali um playbook e a configuração não foi feita corretamente e você precisa recriar algum elemento da sua infraestrutura. E é aí que entra o recurso chamado Tent e o Untent. Como é que funciona esse cara? Eu vou fazer o seguinte, para você dar uma olhada aqui, para você conseguir ver como é que esse cara vai funcionar. Eu vou dar um clear aqui e eu vou executar o terraform state list.

**[00:50]** Eu vou listar aqui novamente os meus recursos. E eu vou fazer o seguinte. Eu vou utilizar o Tent para marcar ele como um elemento que precisa ser recriado. Eu vou pegar, por exemplo, o meu recurso Random Patches, eu vou pegar aqui o 0. Então, vamos lá. Terraform State List, para listar esses caras. E eu vou executar aqui o terraforme pente passando aqui no caso pet um esse carinha aqui vou executar a lá ó ele está marcado como tem que eu marquei ele para ser recriado né E aí, o que eu vou fazer? Quando eu executar o Terraform Apply agora, o que vai acontecer?

**[01:48]** Olha que interessante. Eu marquei que o RandomPets 1 precisa ser recriado. Eu marquei ele lá com um Paint. Então, ele foi marcado como um recurso que precisa ser recriado. Quando eu dou Apply, ele já me mostra aqui que vai rolar um replace então aqui randompets1 ele tá aqui olha que interessante stented ele está marcado então ele precisa ser recriado como o meu arquivo 1 ele depende do pets Como o meu arquivo 1 depende do Pets, ele vai ser recriado também. Então, esse cara é um recurso bem legal. Se eu executo aqui, ele vai destruir o Pets e vai criar aqui o arquivo para mim.

**[02:40]** Simples assim. Pô, Fabrício, maneiro esse recurso. Bem legal. Mas e se eu mudar de ideia? se eu, putz, cara não quero mais recriar esse cara eu consegui ali resolver de outra forma não preciso mais utilizar ali o Tent pra marcar ele como é que eu faço? Você pode executar o Untent, que vai desmarcar esse cara e você vai conseguir ali ignorar o fato que você tinha, que vai desmarcar esse cara e você vai conseguir ignorar o fato que você tinha solicitado de recriar. Quer ver? Eu vou executar aqui novamente. Deixa eu até abrir aqui. Ele criou novamente, tudo certo. Se eu executar agora terraform apply, não tem nada. A infraestrutura está batendo, não tem nenhuma alteração para ser feita só que agora eu vou fazer aqui o tente novamente vou botar aqui o terraform state list para listar e eu vou fazer o seguinte agora eu vou mudar uma porrada eu vou vir aqui terraform tente e vou marcar aqui deixa eu botar aqui primeiro state list beleza que random pack eu vou pegar aqui o 1 e o 2 então vamos lá terraform tente e eu vou marcar aqui o 2 tá botar aqui o 2 e vou botar aqui o 1 certo eu botei aqui o 1 beleza ó ele marcou também vou dar um click se eu executar agora terraform apply olha só que interessante ele vai me mostrar quatro para serem destruídos eu tenho quatro recursos porque eu marquei como utente o randompets1 e o 2

**[04:26]** como eles influenciam também o local file arquivo vai ser recriado também mas putz cara eu eu eu 1 aqui eleform untax e eu passo aqui random patch.patch coloco aqui o 1 e olha lá ele foi aqui é desmar. E se eu executar agora o Apply. Está lá. Ele fez o Replace. Só vai forçar aqui 2. Porque o Batch 2 ainda estava como Tent.

**[05:17]** Ok? Então, tem um ponto muito importante. Esse recurso é bem legal. Só que a partir do Terraform 015.2 ele é um recurso considerado como descontinuado né e é recomendado que você utilize o terraform apply replace então vou te mostrar esse cara agora ele é bem simples é bem parecido ali com o t, só que você vai executar o replace de uma vez direto no apply. Quer ver? Você executa dessa forma. Terraform, apply, mesma coisa que a gente fez antes, só que agora você vai passar aqui o replace. Ao invés de você se preocupar em marcar ali um recurso para executar o apply, você já faz isso direto no apply.

**[06:04]** Então, você coloca aqui replace random patch ponto patch aqui 1. Dessa forma aqui. Executa, ele já vai no replace direto. Então, você não precisa executar o paint para poder depois executar o apply e por aí vai, você não precisa, beleza? Ele vai lá e faz direto. Mas putz, Fabrício, eu quero marcar vários recursos, eu quero fazer Repracing em vários recursos. No Tent eu podia marcar uma porrada e depois fazer o Apply. Não tem problema, você aqui vai fazer o seguinte, vai executar terraform apply replace, vou botar aqui o igual e aí a mesma coisa random patch.patchs, aí aqui eu vou botar o 2 e aqui eu vou copiar aqui para ficar mais fácil para eu não errar e vai colocar aqui mais um, o 3 então você pode colocar quantos replaces você precisar assim na minha opinião esse cara até ajuda mais na hora de fazer esse replace eu quebro algumas etapas não preciso marcar todos para depois executar o apply.

**[07:26]** Eu já faço aqui direto. É claro que, assim, você não pode depois voltar atrás, né? Faço o tent, depois faço o untent, não rola fazer isso aqui. Mas ele é bem mais rápido, né? Você executa ali um comando só e já faz tudo de uma vez. Então, dá preferência aqui em utilizar o terraform apply replace certo aí você aqui já vai recriar beleza

---

← [Terraform graph](../m10-estado-no-terraform/dp12-m10-a04-terraform-graph.md) · [Terraform move](../m10-estado-no-terraform/dp12-m10-a06-terraform-move.md) →
