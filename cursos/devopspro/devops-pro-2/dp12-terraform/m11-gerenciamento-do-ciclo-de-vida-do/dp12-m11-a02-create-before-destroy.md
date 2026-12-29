---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Gerenciamento do Ciclo de Vida do Terraform"
aula: 2
titulo: "Create before destroy"
duracao: "09:26"
status: transcrita
conteudo_id: 291
video_id: "ecd0112b-982c-4ae7-8db8-2c5941808832"
temas: []
---

# Create before destroy

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Gerenciamento do Ciclo de Vida do Terraform](dp12-m11-gerenciamento-do-ciclo-de-vida-do.md)

← [Introdução](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a01-introducao.md) · [Prevent Destroy](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a03-prevent-destroy.md) →

## Conteúdo

ARQUIVOS DA AULA
[https://drive.google.com/drive/folders/1CgwZkTOmZhN4n3XD22wNMPNjs8ykvAPo?usp=drive_link](https://drive.google.com/drive/folders/1CgwZkTOmZhN4n3XD22wNMPNjs8ykvAPo?usp=drive_link)

## Transcrição

**[00:00]** E o primeiro deles é justamente o Create Before Destroy. Porque o que acontece? O Create Before Destroy faz o seguinte. Ele, antes de destruir qualquer elemento no meu projeto Terraform, qualquer recurso, ele vai criar um novo. Então, caso você queira garantir que você vai ter um recurso criado antes de destruir qualquer um para garantir o menor downtime para ter disponibilidade do teu recurso você vai utilizar esse cara show de bola então vamos fazer aqui é a criação primeiro da infraestrutura eu aqui no caso não vou utilizar o local file vou utilizar a digitalocean porque eu quero mexer com elementos realmente de nuvem então para isso eu tenho aqui o meu diretório eu vou criar aqui o meu arquivo main.tf certo vou abrir aqui a digitalocean vou criar uma chave de API nova ok vou regenerar aqui para mim essa chave, certo?

**[01:06]** Regerar aqui esse token, deu algo errado, eu vou criar um token aqui, certo? Aula novo token, vou criar aqui, depois vai ser eliminado, aqui já tá com token, eu vou pegar aqui o código também, deixa eu primeiro pegar aqui o token, deixa eu pegar aqui o código o código no caso vai estar aí na plataforma para você acompanhar eu aqui não estou me preocupando com segurança, poderia colocar aqui com variável de ambiente, aqui no caso vou colocar hardcode mesmo só vou subir sem esse código na plataforma não tem problema nenhum beleza então tá aqui eu vou agora executar aqui um terraform init ele vai carregar aqui os plugins certo e eu vou executar aqui terraform apply para subir essa infraestrutura beleza yes eu deixei ele criar tá criando aqui bom beleza terminou aqui de criar para mim a infraestrutura agora que que eu vou fazer eu vou ver aqui e vou mudar aqui algo em relação a minha infraestrutura deixa eu colocar aqui lado a lado deixa eu ver como é que eu consigo arrumar aqui melhor a gente vai precisar ver aqui primeiro eu

**[02:48]** vou vir aqui em droplets aqui no caso eu tenho vm web que é o meu projeto deixa eu recolher esse carinha cadê tá aqui ó vm web e eu vou fazer o seguinte eu vou executar aqui direto no vscode vou executar aqui direto no VETCODE, direto no terminal, mas antes eu vou alterar aqui algo que faça com que eu tenha que destruir a infraestrutura, que eu tenha que recriar essa infraestrutura. Eu vou mudar aqui para a região Nova York 3, porque isso vai forçar com que eu tenha que recriar a infraestrutura terraform plan, ele vai forçar um replace aqui da minha infraestrutura e aí eu vou fazer o seguinte eu vou ver aqui, dar um cria e vou executar o terraform apply Executo Aqui ele vai falar que vai forçar a troca Dou um yes E assim, repara aqui na minha tela da digital ocean Vamos lá Yes, ele vai começar aqui a destruir Vamos ver o que vai acontecer Vamos ver aqui Deixa eu dar um refresh Para a gente conseguir enxergar.

**[04:06]** Olha lá. Ele destruiu a minha infraestrutura. Está aqui. Ele está destruindo a minha infraestrutura. Então, nesse momento, eu não tenho nenhuma infraestrutura aqui vinculada a esse droplet no meu projeto Terraform. É um período ali que eu tenho um downtime, eu tenho ali uma janela onde eu não tenho recurso criado. Aí agora ele está criando o VM web para mim. Então, dessa forma, o ciclo de vida do meu recurso no Terraform, ele tem ali a eliminação desse recurso, o recurso é eliminado e depois ele é criado. Então, a gente tem essa janela onde eu não tenho nenhum recurso.

**[04:56]** Eu agora, eu quero garantir que isso não aconteça. Eu quero ter certeza de que sempre que eu recriar esse recurso, ele vai ter ali primeiro a criação do recurso e depois vai eliminar. Para eu não ter essa janela onde eu não tenho um recurso ali vinculado a esse resource do Terraform. a esse resource do terraform. Então, para isso, eu tenho que mudar o life cycle do meu elemento no terraform, do meu recurso no terraform. E para isso, eu vou adicionar aqui, justamente, o life cycle, que é onde eu defino o ciclo de vida desse recurso.

**[05:41]** E aí, eu vou utilizar o create before destroy que é justamente o cara que vai garantir que o recurso seja criado antes de ser destruído bota aqui true o default dele é falso eu agora vou botar aqui como true e vou fazer o seguinte eu vou pra gente ver do zero eu vou dar um terraform destrói eu quero eliminar esse cara do zero vou eliminar aqui a infraestrutura do zero ele vai é eliminar aqui o elemento aqui vamos ver eliminou aqui não tenho nada já eliminou aqui e agora eu vou fazer o seguinte eu vou executar o terraform apply eu vou aplicar o projeto de novo pra que? pra criar o meu projeto aí beleza ele vai criar, deixei terminar aqui bom, show de bola.

**[06:46]** Terminou aqui a criação. Já está ali a infraestrutura criada. Deixa eu voltar aqui. Dar um refresh. Está aqui. VM Web. Só que agora eu vou fazer o seguinte. Eu vou vir aqui no projeto. E eu vou novamente mudar para New York 1 ok e vou aplicar de novo é se fosse da maneira que ele se comportou antes ele iria destruir o recurso e criar outro no lugar vamos ver o que ele vai fazer agora deixa eu botar aqui de novo lado a lado beleza tá aqui e eu vou aplicar esse cara ele tá aqui avisando que vai ser destruído e tal ok vai recriar do um yes e vamos ver o que que vai acontecer deixa eu atualizar olha aqui ó aqui ele já mostra ele tá criando novoso. Eu tenho os dois recursos aqui rodando em paralelo. Os dois ali, eles existem em paralelo. Ele está começando aqui a criar o elemento, o recurso tá lá tá criando criou e acabou de criar vamos ver aqui o que que vai acontecer tá destruindo agora tá destruindo tá lá ó beleza criou aqui e ele foi lá e destruiu, olha lá, então ele agora fez a troca, né, ele fez a recriação só que

**[08:33]** ele criou antes então agora eu não tenho mais aquela janela deixa eu até fazer de novo aqui E o que acontece? Eu vou dar um Apply, ele vai recriar aqui novamente e depois é que ele vai destruir. Certo? Cara, esse recurso aqui, ele vai fazer com que você tenha ali um downtime, eu não vou dizer zero da sua infraestrutura mas você vai ter um downtime muito menor porque digamos que você tenha que executar ainda um Ansible para gerenciar a configuração e tal você consegue fazer isso é com muito mais velocidade certo então isso aqui vai te ajudar bastante no teu processo ele cria depois ele destrói

---

← [Introdução](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a01-introducao.md) · [Prevent Destroy](../m11-gerenciamento-do-ciclo-de-vida-do/dp12-m11-a03-prevent-destroy.md) →
