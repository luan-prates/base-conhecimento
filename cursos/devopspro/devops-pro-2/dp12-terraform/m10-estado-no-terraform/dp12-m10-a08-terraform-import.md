---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Estado no Terraform"
aula: 8
titulo: "Terraform import"
duracao: "12:16"
status: transcrita
conteudo_id: 284
video_id: "0bf4dba3-f832-4f1e-9fd7-6fa907919141"
temas: []
---

# Terraform import

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Estado no Terraform](dp12-m10-estado-no-terraform.md)

← [Terraform state rm](../m10-estado-no-terraform/dp12-m10-a07-terraform-state-rm.md) · [Gerenciamento de estado remoto no Terraform](../m10-estado-no-terraform/dp12-m10-a09-gerenciamento-de-estado-remoto-no-terraform.md) →

## Transcrição

**[00:00]** Tem agora também um recurso que é o inverso do RN. Eu tenho um recurso que foi criado fora do meu projeto Terraform. Eu criei ele de forma manual, eu utilizei ele em um outro projeto, enfim, eu criei ele de outra forma. E eu quero trazer para o meu projeto Terraform. Eu quero que o Terraform comece a gerenciar esse recurso. Ele deixe de ser um recurso que eu utilizo como data source, que é quando eu utilizo um recurso que não é gerenciado pelo projeto Terraform e eu quero começar a utilizar como resource no meu projeto porque o Terraform vai gerenciar ele. É aí que entra o Terraform vai gerenciar ele. É aí que entra o Terraform Import.

**[00:47]** Vamos fazer esse cara aqui, mas agora é diferente. Eu vou pegar aqui e vou criar uma infraestrutura na DigitalOcean. Você vai ver aqui por quê. Deixa eu criar ele aqui. Pegar aqui a DigitalOcean. Vou pegar aqui e gerar um ID para mim, um token para mim. Vou regerar esse cara, vou colocar aqui como variável do meu token. como eu estou lidando com um dado sensível eu vou utilizar o export tf underscore opa var underscore token opa e vou colocar aqui executo, dou um CRE, beleza. Aqui, esse projeto vai estar também aí na plataforma.

**[01:51]** E aqui, no caso, eu estou criando aqui um droplet, certo? Aqui, o meu projeto. E agora, eu vou dar um init. Pegar aqui todos os plugins. vou executar aqui terraform apply e vai recriar aqui tudo para mim. Enquanto ele cria eu vou fazer o seguinte, eu vou vir aqui na DigitalOcean e vou criar uma VM, vou criar uma máquina virtual fora do meu projeto terraform vou criar um droplet deixa eu pegar aqui a versão vou colocar aqui uma maquininha regular vou colocar aqui chave ssh deixa eu dar uma olhada qual que eu estou utilizando aula terraform beleza, aqui e vou adicionar aqui com o nome de VM outside vou criar esse cara deixei criar aqui para mim também deixa eu pegar ele aqui deixa eu ver aqui como é que está o projeto está criado também Deixa eu ver aqui como é que está o projeto. Está criado também.

**[03:06]** Deixa eu ver aqui. VM outside. Deixa eu ver se ele terminou. Ah, beleza. Aqui, ó. As máquinas foram criadas. Tanto o que eu criei aqui com o projeto, né? Quanto o que eu criei aqui fora. E agora eu quero incorporar esse cara dentro do meu projeto e eu fiz besteira aqui deixa eu destruir porque eu coloquei a área dele a zona diferente deixa eu até dar uma olhada deixa eu dar um confere aqui. Deixa eu ver aqui. Olha, está como França. Deixa eu recriar ele aqui.

**[03:54]** Deixa eu deletar esse cara. Deixa eu destruir ele. Acontece. Quero botar na mesma área no caso deixa eu recriar ele estava aqui agora sim New York 1 botar aqui 6 aula terraform, ok, outside, create droplet. Beleza, ele vai começar a criar aqui, é rapidinho também. Deixa eu ver aqui como é que vai ficar. Tá, foi. Então, agora está aqui na mesma zona, na mesma região.

**[04:43]** E aqui, no caso, o projeto está certo. Aqui, tudo certo. Beleza. Agora, eu quero incorporar esse recurso que eu criei fora para dentro do meu projeto Terraform. A primeira coisa que eu vou fazer aqui é incluir ele como um data source no meu projeto. Para eu já conseguir pegar as informações desse recurso. Então eu vou adicionar ele aqui como um data source. Então data, vou utilizar digitalocean droplets. No caso vai ser vm underscore outside, certo? E eu vou especificar aqui como name vm-outside deixa até pegar aqui o nome correto né pra não é fazer aqui cagada colocar o nome certinho vou colocar aqui o name para selecionar esse recurso aqui para o meu projeto Terraform.

**[05:47]** Como é que eu sei isso? Lá na documentação do Terraform Registry, onde eu tenho a DigitalOcean revisando aqui o conteúdo, eu tenho os resources e os data sources, e se eu vir aqui em droplets, os resources e os data sources e se eu vir aqui em droplets para pegar um droplet específico, eu tenho que criar aqui e passar o nome para ele saber qual é o recurso e trazer para o meu projeto para eu conseguir referenciar. Nesse momento aqui, o meu recurso ainda não faz parte do projeto. Ele foi criado fora e eu estou utilizando ele no projeto para utilizar como referência em algum outro recurso, para vincular algo.

**[06:33]** Não estou manipulando ele diretamente no projeto Terraform. Vem aqui, Terraform, Apply, Executo. E aqui, está lá, adicionou para mim e eu aqui ó o outside beleza se eu olhar aqui o meu estado do projeto ele tem aqui ó agora as informações do vm outside tá como data source mas ele já tem aqui as informações tem aqui a minha chave tem aqui o meu outro droplet criado. Inclusive, ele mostra aqui, mode, manager. Você bota aqui, mode, data. Não é gerenciado. Então, o que eu vou fazer agora? Eu vou executar primeiro o comando terraform state list para listar aqui os meus recursos.

**[07:27]** Beleza? Está aqui. Show de bola. E eu vou usar agora o terraform state show passando aqui data vista ocean droplets outside. Ok? data vista ocean droplet outside ok ele me mostra todos os valores do meu droplet que é ainda como data source e agora que eu vou fazer eu vou adicionar esse cara no projeto mas como é que eu vou fazer isso eu vou ver aqui tá e vou adicionar aqui um resource que vai ser justamente esse meu projeto então vou copiar aqui tá mesma coisa esse carinha vai embora deixa eu pegar deletar esse cara, certo?

**[08:26]** E agora eu vou fazer o seguinte, eu vou vir aqui e vou pegar os parâmetros que são utilizados no projeto. No caso aqui, vou pegar a imagem, o nome, o nome já está, no caso a região, o size, o o ssh 15 tudo isso eu vou colocar aqui então vamos lá o ssh 15 no caso nem vou colocar porque já está vinculado eu vou pegar aqui image aí eu posso pegar aqui do output, ó, image pego aqui a imagem vou pegar os valores tá, o image qual o outro, região cadê região a região posso pegar aqui do, de cima botar aqui também tá porque eles estão na mesma região se fosse lá o outro caso, eu teria que pegar a região exata.

**[09:26]** E o size, que eu também não tenho aqui, cadê o size? Está aqui, beleza, aqui, show de bola, ok. Dão um cria, dão um terraform fmt para formatar aqui, main.tf beleza e agora eu vou fazer o import executo terraform import para importar e aí eu vou colocar aqui o hum eu fiz besteira deixa eu botar aqui o show state novamente fiz besteira não devia ter apagado aqui vou mostrar porque porque eu preciso desse id aqui deixa eu pegar ele aqui e colocar no notepad aqui, esse id eu preciso, porque como agora eu vou fazer um import vou utilizar o terraform import eu preciso falar pra ele o digitalocean droplets pegar aqui o resource botar aqui o digitalocean droplets ponto vm outside e passar aqui o id do meu recurso.

**[10:46]** Esse carinha aqui. Poderia também pegar no meu arquivo de estado. Poderia pegar aqui no state. Eu tenho ele aqui também. Mas o ideal é que você utilize o state show para isso. Para você não mexer no arquivo diretamente. E agora eu executo. Executo aqui. Ele vai fazer o import. Importou aqui numa boa. Se eu executar agora terraform plan, não tem nada na minha infraestrutura para ser alterado. Mas se eu mudar aqui, por exemplo, agora o nome para outside test, agora eu vou mudar aqui o nome, yes.

**[11:48]** Ele vai modificar. Se eu olhar aqui agora, aqui, cadê, cadê, cadê, projeto. Aqui, ele já mudou o nome para mim. Então, eu criei um recurso fora do Terraform e agora vinculei ele para o meu projeto. Ele deixou de ser um Data Source e passou a ser um Resource.

---

← [Terraform state rm](../m10-estado-no-terraform/dp12-m10-a07-terraform-state-rm.md) · [Gerenciamento de estado remoto no Terraform](../m10-estado-no-terraform/dp12-m10-a09-gerenciamento-de-estado-remoto-no-terraform.md) →
