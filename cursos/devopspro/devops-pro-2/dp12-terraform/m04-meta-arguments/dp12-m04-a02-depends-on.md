---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Meta Arguments"
aula: 2
titulo: "Depends_on"
duracao: "04:36"
status: transcrita
conteudo_id: 256
video_id: "05169cb2-5406-4470-9aa3-9823cab7e253"
temas: []
---

# Depends_on

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Meta Arguments](dp12-m04-meta-arguments.md)

← [Introdução](../m04-meta-arguments/dp12-m04-a01-introducao.md) · [Count](../m04-meta-arguments/dp12-m04-a03-count.md) →

## Transcrição

**[00:00]** O primeiro que eu quero te mostrar é o DependZone. O DependZone faz com que você especifique no projeto Terraform que um recurso depende do outro. Quando a gente trabalha com Terraform, já fica meio ali implícito que existem algumas dependências, mesmo que você não faça isso diretamente. Por exemplo, quando você cria um elemento de rede e cria uma máquina virtual para poder criar máquina virtual preciso da rede eu vou vincular ela então o terraforma e já vai criar na a rede primeiro para depois criar a máquina virtual mas pode acontecer dessa dependência não tá referenciado assim diretamente então você vai utilizar o dependes on vamos fazer o seguinte eu vou criar aqui uma um exemplo utilizando local file depois a gente vai ver isso é com exemplo prático com infraestrutura mas vamos colocar aqui novamente no local file eu vou criar aqui um outro local file vou utilizar aqui a mesma estrutura e eu vou colocar aqui o full e eu vou utilizar aqui no caso arquivo e eu vou botar outro arquivo, aqui no caso e agora eu vou criar aqui arquivo 1 e aqui no caso arquivo 2, beleza?

**[01:24]** e eu vou mudar aqui, eu botar sei lá esse é o conteúdo do arquivo um certo botar aqui esse é o conteúdo do arquivo um aí eu vou botar aqui também esse é o conteúdo do arquivo opa vou botar aqui esse é o conteúdo do arquivo 2 opa 2 e agora eu vou fazer o seguinte eu vou aplicar esse cara é a forma a pai bom e essa ele vai criar aqui para mim só que olha aqui que interessante ele destruiu aqui o funa que a gente utilizou lá nos exemplos de criação a das variáveis e criou aqui o outro arquivo e depois ele criou o arquivo da fazer o seguinte é como ele fez aqui um me destruiu e tal vamos fazer o seguinte vou botar aqui um terraforme destrói terraform destroy, fazer aqui do zero. Dá um yes. Beleza.

**[02:25]** E eu vou dar uma apply aqui novamente. Dá um yes. Aí o que ele fez? Ele criou o arquivo e depois ele criou o outro arquivo. Certo? Só que o que acontece? Aqui eu não tenho uma dependência entre eles dois direto. Não estou linkando aqui um arquivo com o outro, nada disso. Só que vamos supor que aqui no caso eu botei aqui o primeiro arquivo e depois o outro arquivo vamos imaginar o seguinte eu quero primeiro criar o outro arquivo porque o outro arquivo tem que ser criado primeiro porque o arquivo depende dele né que o esse carinha que na verdade depende do outro arquivo. E aí, o que eu faço? Eu coloco justamente o DependsOn. E aí, ele já até mostrou aqui no autocomplete, eu falo, olha, esse arquivo aqui, esse bloco, ele é uma dependência do outro arquivo.

**[03:19]** Então, agora, o que vai acontecer? Eu vou destruir novamente. Só que, agora, a ordem de criação vai mudar. Olha lá. Ele vai criar para mim o arquivo. Ah, está certo. Ele criou o arquivo. Deixa eu ver aqui. Ah, putz, viajei. Pô, tem que mudar aqui. Na verdade, eu quero criar primeiro O outro arquivo Olha aqui o vacilo Mas aqui eu vou mudar então Vou botar o dependzone Ele tem que ser criado aqui Ele tem que ser referenciado aqui No outro arquivo Certo? Aqui eu vou botar Direto nesse carinha E agora eu vou destruir Certo? E vou aqui ó aplicar vamos ver o que vai acontecer ele cria o outro arquivo primeiro porque porque o arquivo ele depende do outro arquivo então ele precisa aqui criar primeiro antes eu não ia mudar a ordem do exemplo.

**[04:34]** Então dessa forma eu consigo especificar diretamente que um recurso depende do outro, utilizando o DependZone.

---

← [Introdução](../m04-meta-arguments/dp12-m04-a01-introducao.md) · [Count](../m04-meta-arguments/dp12-m04-a03-count.md) →
