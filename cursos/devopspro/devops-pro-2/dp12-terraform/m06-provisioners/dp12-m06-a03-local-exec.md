---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Provisioners"
aula: 3
titulo: "Local-Exec"
duracao: "05:22"
status: transcrita
conteudo_id: 263
video_id: "cf5aaf72-dbac-468a-b83d-ecbcd09c1142"
temas: []
---

# Local-Exec

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Provisioners](dp12-m06-provisioners.md)

← [Ponto importante antes de usar provisioner](../m06-provisioners/dp12-m06-a02-ponto-importante-antes-de-usar-provisioner.md) · [Remote-Exec](../m06-provisioners/dp12-m06-a04-remote-exec.md) →

## Conteúdo

ARQUIVOS DA AULA

[https://drive.google.com/drive/folders/1MqFlYkRgiUZr-e-5iZSOijztinScVTr2?usp=drive_link](https://drive.google.com/drive/folders/1MqFlYkRgiUZr-e-5iZSOijztinScVTr2?usp=drive_link)

## Transcrição

**[00:00]** O primeiro que eu quero te mostrar é o Local Exec. O Local Exec é executado logo depois que o recurso é criado na sua máquina local ou na máquina que está criando ali o projeto Terraform. E para te mostrar esse cara aqui rodando, eu tenho um projeto aqui no Terraform. Eu vou colocar o código aí junto com o vídeo para você poder reproduzir. junto com o vídeo para você poder reproduzir. E esse projeto aqui é um projeto simples. Estou criando uma máquina virtual lá na DigitalOcean. O token aqui, no caso, está aqui o TF, a forma TF, você pode passar da forma que você achar melhor, porque você agora já sabe como passar os parâmetros de diversas formas diferentes, ou melhor, as variáveis de diversas formas diferentes, ou melhor, as variáveis de diversas formas diferentes.

**[00:47]** E aqui, eu vou primeiro executar esse cara, ó, utilizando terraform init. Primeiro para baixar aqui o plugin, beleza? E agora, terraform apply. Beleza, ó. terraform apply. Beleza, ele vai criar aqui a máquina virtual para mim normalmente como já fizemos em outros vídeos, mas agora eu vou adicionar também o provisioner. Enquanto ele está terminando aqui, deixei terminar. Beleza, aqui terminou e o output que ele gera, nada diferente do que a gente já não viu. Ele mostra que criou ali a máquina virtual. Só que agora eu vou fazer uma alteração lá no meu projeto.

**[01:33]** Eu vou adicionar aqui no droplet o meu provisioner, certo? Que no caso vai ser o local exec. Opa, a voz até falhou. Local exec. E aqui eu tenho que definir qual vai ser o comando que vai ser executado quando eu terminar de criar esse recurso. No caso, eu vou definir aqui o comando e passo aqui qual vai ser o comando executado. No caso vou botar aqui um echo para ele imprimir e aí eu vou especificar aqui máquina com IP e aí eu passo aqui o meu IP, o IP do meu recurso. Aí, no caso, eu tenho que pegar aqui o campo, o atributo IPv4 desse carinho.

**[02:30]** Então, por isso que eu boto aqui o self, porque eu estou referenciando ele mesmo. Eu boto IPv4 underscore address. Igualzinho que a gente fez antes para pegar o IP da máquina lá na DistOcean. E aí eu boto, criada. Máquina com IP XPTO aqui, criada. Então, ele vai agora executar esse comando assim que ele estiver criando ali o meu recurso. Se eu voltar aqui no terminal, dar um CRI. Vou executar aqui um APPLY. Aqui, no caso, ele nem executa nada. Por quê? Porque, cara, eu já tenho ali o recurso criado. E o PROVISION é executado só depois da criação.

**[03:18]** Nesse caso aqui, ele não vai mostrar. Diferente do OUTPUT, que ele me mostraria aqui, caso tivesse algum output definido. Então aqui, na verdade, eu tenho que executar o terraform destroy email para poder destruir essa infraestrutura que eu já tinha criado. Executei aqui o destroy. Vamos esperar ele terminar de destruir. Ah, terminou de destruir a minha máquina. E aí eu agora vou aplicar o projeto beleza lá o dom yes ele vai criar para mim lá a VM o droplet né enfim deixa ele terminar aqui agora o output foi diferente ele me mostrou aqui ó a criação depois ele fala, foi executado aqui o local exec, ele me mostra inclusive aqui o comando e aqui o output, máquina com IP que foi criado ali, beleza, foi criado, ok, aplicou aqui. Beleza. Caso eu tivesse ali outros recursos, quisesse colocar também outras máquinas, funcionaria também.

**[04:29]** Posso até fazer isso agora. Vou vir aqui. Vou colocar aqui aula 2, aula 1. Aqui no caso, aula 1, aula 2. Certo? E vou botar aqui o Terraform Destroy novamente. E aí vai fazer para cada um deles. Don't Yes. Ok, ó. Aqui, Don't Clear. E agora eu vou fazer o Apply novamente. Só que agora ele vai executar duas vezes o comando provision, porque eu tenho duas máquinas que eu defini o provision. Aqui ele me executou uma vez, aqui aula 1 e aqui aula 2. São dois recursos onde eu defini o provision. Então essa é a forma de executar o comando localmente.

---

← [Ponto importante antes de usar provisioner](../m06-provisioners/dp12-m06-a02-ponto-importante-antes-de-usar-provisioner.md) · [Remote-Exec](../m06-provisioners/dp12-m06-a04-remote-exec.md) →
