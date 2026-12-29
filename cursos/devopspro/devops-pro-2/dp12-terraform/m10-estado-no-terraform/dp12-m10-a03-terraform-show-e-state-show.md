---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Estado no Terraform"
aula: 3
titulo: "Terraform show e state show"
duracao: "04:02"
status: transcrita
conteudo_id: 279
video_id: "a02f4419-479c-4256-86e2-af64f1e455df"
temas: []
---

# Terraform show e state show

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Estado no Terraform](dp12-m10-estado-no-terraform.md)

← [Terraform state list](../m10-estado-no-terraform/dp12-m10-a02-terraform-state-list.md) · [Terraform graph](../m10-estado-no-terraform/dp12-m10-a04-terraform-graph.md) →

## Transcrição

**[00:00]** Mas eu tenho também um outro comando, que é o terraform show e o terraform state show. O terraform show vai listar para mim todos os valores de todos os recursos. Então, se eu executar aqui terraform show, ele vai me mostrar todos os recursos que foram criados no meu projeto terraform e vai me mostrar os valores. Então, aqui, o local file arquivo 1, que é o item 2 da lista, ele tem aqui magical, gold e filename 1 arquivo txt. Se eu olhar aqui, arquivo 1 txt, está lá o nome exatamente igual. Então, com o Terraform Show, eu vou saber ali todos os recursos e todos os valores de cada recurso.

**[00:50]** Ele vai listar tudo. Fazendo uma comparação aqui com um banco de dados, é como se eu estivesse fazendo ali um select asterisco from em alguma tabela. Ele vai listar todos os registros e todos os valores aqui para mim. Beleza? Bom, e eu também consigo utilizar o Terraform Show. Deixa eu voltar aqui no terminal. Eu consigo utilizar ele assim, Terraform Show, passando aqui JSON. E aí o que ele vai fazer para mim? Ele vai exibir para mim todos os dados no formato json eu posso inclusive fazer isso aqui ó mudar aqui o meu output deixa eu botar aqui terraform show passar aqui como json e eu crio um arquivo state.json executa esse cara se eu abrir aqui o meu vs code olha lá eu tenho todo o estado do meu projeto só que agora aqui em formato json posso vir aqui paleta de comandos e botar aqui formatar documento olha lá ele vai mostrar aqui para mim todo o meu estado só aqui com JSON.

**[02:07]** Esse cara é o Terraform Show. Terraform Show. Ele vai listar tudo e mostrar todos os valores. Mas eu tenho também o Terraform State Show. Esse cara vai me mostrar o valor do elemento, do recurso que eu quero ver nesse momento só que ele vai me instar só um então por exemplo eu posso pegar aqui terraform state list né aqui ó state list vou pegar um desses carinha aqui pegar aqui random pet zero e aí sim vou executar terraform state show passar esse cara e olha lá ele vai me dar o estado desse recurso aqui especificamente posso mudar aqui também posso pegar aqui por exemplo o estado do 2 aí vai me mostrar aqui também posso pegar deixa eu listar novamente, posso pegar aqui de um arquivo, local file arquivo.

**[03:09]** Então, deixa eu colocar aqui, state show, passando aqui o recurso, e aí vai me mostrar aqui o valor exato. Aí vai me mostrar aqui, dois arquivos, mesma coisa. Então, com o Terraform Show, você vai ver todos os valores de todos os recursos e o Terraform State Show você vai ver de um especificamente. Provavelmente, o ideal é que você utilize o State Show, porque você pode confundir muito quando você tem um projeto muito grande utilizar o terra form show vai acabar te atrapalhando mais do que ajudando então é importante você saber primeiro recurso está vendo é utilizar o terraforme state lixe para instalar os recursos e aí você vai no valor é diretamente entendeu

---

← [Terraform state list](../m10-estado-no-terraform/dp12-m10-a02-terraform-state-list.md) · [Terraform graph](../m10-estado-no-terraform/dp12-m10-a04-terraform-graph.md) →
