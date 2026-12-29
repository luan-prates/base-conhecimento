---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Gerenciamento do Ciclo de Vida do Terraform"
aula: 5
titulo: "Replace triggered by"
duracao: "08:00"
status: transcrita
conteudo_id: 294
video_id: "6919fd5f-bd29-4b2d-b05e-740a6a948b05"
temas: []
---

# Replace triggered by

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Gerenciamento do Ciclo de Vida do Terraform](dp12-m11-gerenciamento-do-ciclo-de-vida-do.md)

← [Ignore Changes](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a04-ignore-changes.md) · [Custom Condition Checks](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a06-custom-condition-checks.md) →

## Transcrição

**[00:00]** Agora, eu quero falar com você sobre um outro recurso que eu tenho no gerenciamento do ciclo de vida dos meus recursos no Terraform, que é o Replace Triggered By. Puts, meio esquisito esse recurso, mas para que ele serve? Lá atrás, eu falei com você sobre dependências indiretas no Terraform. sobre dependências indiretas no Terraform. Utilizei até o exemplo da máquina virtual e de um banco de dados, onde eu tenho ali um droplet, aqui no caso na DigitalOcean, e o banco de dados, e eles não estão vinculados diretamente no projeto Terraform. Eu não tenho uma referência direta entre eles. E aí eu utilizo o DependZone para criar esse vínculo entre eles. E aí eu utilizo o dependzone para criar esse vínculo entre eles dois. Então, o replaceTriggeredBy, ele ajuda a criar essa dependência também, mas no caso de recriar elementos de infraestrutura. Por quê?

**[00:58]** Porque eu vou criar ali uma trigger, onde caso tenha alguma alteração em um atributo que faz parte de um outro recurso, esse recurso onde eu defini esse Lifecycle Replace Triggered By, ele vai ser recriado também. Então, quando você tem dependências indiretas, esse cara entra aí para ajudar bastante para tratar desse ciclo de vida. Vamos dar uma olhada novamente na prática, ver como funciona para ficar muito mais claro. Eu vou fazer o seguinte, eu tenho aqui esse meu projeto Terraform, eu vou tirar esse carinha por enquanto, eu vou tirar esse carinha, e eu vou adicionar aqui mais um resource eu vou adicionar aqui é o Jenkins tá vamos supor que eu tenho aqui uma máquina que vai ser a minha aplicação web e eu tenho aqui uma que vai ser o Jenkins certo o Jenkins ele no caso vai ser ali o principal responsável por manipular a máquina né a minha máquina virtual então eu tenho um vínculo né meio que indireto da minha máquina virtual aqui com o Jenkins vamos supor que isso seja realmente verdade né eu tenho aqui um vínculo direto poderia colocar inclusive que a minha máquina que depende botar um dependzone do Jenkins eu não vou colocar mas eu poderia também tá é mas vamos lá eu vou aplicar esse cara pra gente colocar eles

**[02:39]** aqui pra rodar vou executar aqui a criação beleza então aqui ó criou os meus dois recursos vou limpar aqui deixa eu vir aqui na digital ocean e dá uma olhada aqui ó as minhas duas máquinas criadas e eu vou fazer o seguinte eu vou alterar aqui ó no New York 3 no meu Jenkins certo vou alterar aqui a região do New York City 1 para o New York City 3 aqui e no caso novamente a minha máquina virtual web ela depende do Jenkins mas o único que vai ser recriado vai ser aqui o meu Jenkins vamos validar isso vamos validar essa ideia terraform apply aqui ó ele só vai recriar o Jenkins um para destroy e para adicionar aqui ó não tem mais ninguém se eu aplicar esse cara deixa eu dar um yes ele vai recriar aqui o meu elemento de infraestrutura aqui já tá destruindo né e aqui ele vai começar a criar o Jenkins para mim, já começou a criar. Agora eu vou fazer o seguinte, eu vou colocar aqui no web o lifecycle e eu vou botar justamente o replace triggered by. Aqui novamente ele recebe uma lista onde eu coloco aqui os elementos e aí eu posso colocar aqui

**[04:28]** digitalocean droplet.jenkins name eu posso botar aqui o name do meu jenkins ou posso colocar aqui o na inter não sei vai aceitar que de boa a aceitou eu pegar que salvou a terra forma terra forma a pai beleza e agora vamos fazer o seguinte. Eu vou agora alterar aqui a região de novo. 1. E agora dou uma apply. Olha aqui que interessante.

**[05:17]** Aqui, o Jenkins vai ser recriado por quê? Porque eu mudei a região. Beleza. E aqui ele vai ser recriado por conta do replace triggered by. Eu criei esse vínculo, essa dependência aqui que sempre que o Jenkins for criado ele vai recriar também o meu droplet web. Então se eu der um yes aqui agora, ele vai recriar também o meu droplet web. Então, se eu der um yes aqui agora, ele vai destruir os dois. Eu posso vir aqui, dar um refresh, ele já destruiu o web. Vamos dar uma olhada aqui, está destruindo aqui o web. Está destruindo agora o Jenkins.

**[06:03]** Já deletou os dois e vai começar a criar aqui os dois está criando a lá criando web aqui no caso eu coloquei é para ele disparar caso jenkins seja alterado mas eu posso colocar aqui um atributo específico posso colocar aqui por exemplo o name se eu alterar o nome da máquina ele vai recriar o web sei lá qualquer motivo que eu queira especificar isso né aqui ele não vai fazer nada mas aqui ó se eu botar aqui 01 aí eu mudei né botei o atributo name coloco aqui ó apply e olha que interessante ele vai alterar um vai ser o Jenkins ele vai alterar aqui o nome para 01 só que aqui ele dispara um replace porque eu fiz alteração aqui no nome certo se eu botar aqui yes ele vai fazer aqui o destroy para mim mas aí vai fazer só do web se eu colocar aqui ó droplet jenkins ele vai só trocar aqui para mim cadê trocar aqui para mim, cadê? dou um refresh aqui, tá lá o web me matou, tá lá criando

---

← [Ignore Changes](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a04-ignore-changes.md) · [Custom Condition Checks](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a06-custom-condition-checks.md) →
