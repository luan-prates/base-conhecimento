---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Laboratório HandsOn 01 - Terraform"
aula: 12
titulo: "EC2 setup"
duracao: "11:14"
status: transcrita
conteudo_id: 419
video_id: "35a9b67e-a924-4065-a9ab-01bfa930f096"
temas: []
---

# EC2 setup

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Laboratório HandsOn 01 - Terraform](dp14-m08-laboratorio-handson-01-terraform.md)

← [EC2 criação](../m08-laboratorio-handson-01-terraform/dp14-m08-a11-ec2-criacao.md) · [Refatorando o Projeto](../m08-laboratorio-handson-01-terraform/dp14-m08-a13-refatorando-o-projeto.md) →

## Conteúdo

Link para o shell script de instalação:

https://drive.google.com/drive/folders/1G_n_eLZvfaYO2nZ1fQSCGHOxyDeKlK-0?usp=drive_link

Comandos para criar os containers:

```text
sudo docker container run -p 80:5000 -e MONGODB_HOST=[IP_HOST_MONGODB] -e MONGODB_USERNAME=mongouser -e MONGODB_PASSWORD=mongopwd -d fabricioveronez/rotten-potatoes:v1

sudo docker container run -d -p 27017:27017 -e MONGO_INITDB_ROOT_USERNAME=mongouser -e MONGO_INITDB_ROOT_PASSWORD=mongopwd mongo
```

## Transcrição

**[00:00]** Primeira coisa, então, eu abri aqui mais um terminal e eu vou fazer aqui o comando SSH, passando aqui a chave, que no caso eu poderia já colocar, não precisava colocar, né, porque eu vou utilizar a padrão, mas eu vou colocar aqui a IP público da máquina e vou executar aqui a lá ele já acessou beleza conseguiu a eu tenho que colocar aqui a minha senha a a a senha errada faz certo que dá certo né beleza e agora se eu vir aqui botar docker a lá ele tem que estar com docker instalado e ele está com docker tem que estar com docker instalado e ele está com docker instalado então comando aqui de instalação funcionou então antes de começar a rodar aqui a aplicação mesmo a minha aplicação de a minha aplicação web eu vou fazer o seguinte eu vou limpar aqui ou melhor eu vou sair aqui e eu vou subir a chave idrsa lá para máquina para poder fazer o acesso também no banco de dados eu vou primeiro instalar lá no banco de dados e verificar se eu consigo acessar se tá tudo certinho então vou fazer aqui um security copy vou passar aqui a chave que eu vou utilizar que é no caso aqui ssh idrsa vou passar essa a chave que eu vou utilizar, que é no caso aqui a SSH-IDRSA.

**[01:26]** Vou passar essa mesma chave, inclusive eu vou fazer o seguinte, eu vou copiar aqui, né? Que é a mesma chave aqui pra copiar lá pra minha máquina. E eu vou passar aqui o usuário Ubuntu, novamente. Pegar aqui o IP da minha máquina, certo máquina certo colocar aqui e subir esse carinha a não botar aqui o diretório também né no caso barra home barra Ubuntu barra. SSH barra id underscore rsa executo ele vai aqui ó entrar com a senha e aí beleza lá subiu o arquivo tudo certo vou vir aqui vou fazer agora o acesso ssh novamente certo aqui beleza ok e agora eu dou um cria aqui no caso vamos ver se a chave tá aqui certo tá lá ó a chave aqui então vou fazer o acesso via SSH SSH deixa eu passar aqui não vou botar aqui a chave né porque eu não precisa ela tá no diretório padrão é o caminho padrão vou colocar aqui e vamos ver se vai rolar vamos ver ssh ubuntu aqui 10.0.1.98 não está acessando não está acessando aqui a minha máquina porque porque você não está sendo

**[03:09]** acessado vamos verificar aqui o problema vamos verificar aqui deixa eu ver você não está acessando vamos dar uma olhada deixa eu verificar aqui o que aconteceu vamos fazer um teste pra gente verificar aqui ó não está acessando né vamos lá momento troubleshoot vamos entender aqui o que pode estar acontecendo o que pode estar bloqueando aqui é o network acl ou o security group pode estar faltando alguma coisa lá alguma coisa que eu coloquei aqui que não está fazendo ele funcionar deixa como eu estou utilizando aqui o ssh eu vou fazer o seguinte aqui eu vou mudar aqui de repente esse cider block aqui não está funcionando eu vou colocar aqui todos os IPs vou liberar aqui o acesso deixar aqui mais aberto e aí eu vou aplicar aqui ó deixa eu verificar aqui terraform apply clicar aqui mudar a regra do network acl como ele vai fazer só o update ele não vai aqui no caso ele vai recriar só o meu security group na então aqui deixa eu sair aqui qualquer forma a gente tentar depois acabou que eu fechei mas vamos dar aqui um yes certo e vamos ver aqui se vai rolar deixa eu ver aqui que eu mudei foi network

**[04:55]** a série ah não foi no security group tá certo e tá aceitando ingress deixa eu ver se eu coloquei aqui no network acl também o egress deixa eu ver aqui o subnet tá beleza aqui deixa eu ver se eu botei no egress o SSH tá aqui a olha aqui ó aqui o erro tá aqui ó eu botei UDP no caso aqui eu vou fazer com TCP olha lá já até cheia aqui o erro vou colocar aqui vou dar um deixa eu dar primeiro aqui um rollback aqui deixa eu botar aqui tcp vamos ver se o problema é esse aqui ah isso aqui não faz muito sentido quem tá com o mesmo ip eu só coloquei aqui para abranger mais né mas aqui no caso provavelmente é isso eu coloquei protocolo errado aí deixa eu dar um apply aqui para mudar ele vai alterar aqui vamos ver se ele vai recriar as minhas máquinas virtuais não olha lá beleza vou mudar aqui só o security group e também a network acl então aqui eu venho, yes. Vamos verificar.

**[06:26]** Beleza. Agora vamos tentar aqui de novo. Vou criar aqui um outro terminal. Eu não vou cortar isso aqui da aula, porque é importante você ver isso. Certo? Quero que você veja, errar. Eu também erro aqui. errar, eu também erro aqui bastante, né? Bastante, em alguns casos. em alguns casos é importante você ver aqui isso que eu estou fazendo para poder corrigir o problema SSH, parará, é isso aqui executo ok vou colocar aqui a minha senha beleza agora eu vou acessar novamente a minha máquina e vamos ver funcionou então era isso mesmo eu tinha colocado ali o dp quando na verdade era tcp faz certo que dá certo né então vamos ver aqui docker tá aqui o comando docker funcionou e agora eu já tenho aqui os comandos de criação dos containers eu vou colocar junto aí com shell script com arquivos shell script para fazer a instalação o comando para a gente poder agilizar aí esse momento até porque você já sabe como fazer isso você já fez aí antes então eu vou criar aqui, vou executar. Vou tirar só esse sudo.

**[07:46]** Não preciso do sudo aqui. Certo? Beleza. Vou executar aqui a criação. Ele está dando como permissão negada. Tá, então eu vou botar aqui o sudo. Provavelmente não tem lá no script. Eu não coloquei lá no script o a mudança do usuário, o pernicionamento, mas aí no script no caso vai ter, vou colocar aqui o sudo, beleza? Funcionar, ah beleza, então aqui ó, executou, deixa eu botar aqui sudo docker contém RS, tá aqui ó aqui ó beleza tá rodando aqui o mongodb agora que que eu vou fazer aqui eu vou pegar o comando de criação aqui da aplicação web e vou rodar lá na minha máquina sc2 com a aplicação que vai ser a aplicação web certo certo? No caso aqui, eu vou botar um aqui, vai colar aqui a colinha que eu tenho, por quê?

**[08:48]** Porque eu tenho que mudar aqui o MongoDB host, eu tenho que colocar o IP privado da máquina que vai tá rodando o Mongo, no caso vai ser dez ponto zero ponto um ponto noventa e oito. Então, vem aqui, coloca esse cara, cara beleza cola aqui e vou executar e aí na minha aplicação vai ter que funcionar vou ter que ter acesso ali a minha solução deixei rodar beleza deixei fazer a criação demora um pouquinho ok rodou agora vamos ver aqui um clear não funcionou docker vou botar aqui sudo docker container ls tá lá rodando vamos agora pegar o ip público e agora a minha aplicação tem que tá funcionando deixa eu abrir mais uma aba colo aqui vamos lá aplicação tem que tá rodando não agora foi demora um tempinho mas beleza lá conseguimos rodar a nossa aplicação aqui né o hot O Hotend Potatoes rodando no ambiente com a WS, agora provisionado com o Terraform, beleza? Então, tenta aí no seu ambiente pra fazer funcionar aqui da mesma forma. Agora, eu vou executar aqui, ó, Terraform Destroy e com isso eu vou destruir toda a infraestrutura e não vou ter que me preocupar se faltou alguma coisa, porque o terraform

**[10:30]** cuida de tudo, certo? tem um detalhe muito importante, deixa eu só colocar aqui, destruir beleza, tem um detalhe muito importante, aqui eu coloquei tudo muito hardcode, né, eu não parametrizei tá tudo, o nome dos meus elementos, são tudo muito hard code, não parametrizei, está tudo o nome dos meus elementos, são tudo muito hard code. Vou fazer o seguinte, agora as próximas aulas vão ser para a gente dar uma refatorada nesse projeto, já tem uma organização aqui bacana, mas eu quero inserir algumas variáveis, colocar aqui umas melhores práticas, melhorar um pouquinho aqui a parametrização desse projeto para a gente reaproveitar melhor. Então, na próxima aula, vamos refatorar aqui, colocar variables e mudar um pouquinho essa estrutura.

---

← [EC2 criação](../m08-laboratorio-handson-01-terraform/dp14-m08-a11-ec2-criacao.md) · [Refatorando o Projeto](../m08-laboratorio-handson-01-terraform/dp14-m08-a13-refatorando-o-projeto.md) →
