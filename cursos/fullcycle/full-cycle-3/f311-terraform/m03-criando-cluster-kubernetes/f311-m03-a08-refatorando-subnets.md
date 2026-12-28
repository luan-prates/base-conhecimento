---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Criando cluster Kubernetes"
aula: 8
titulo: "Refatorando subnets"
duracao: "07:42"
status: transcrita
conteudo_id: 7307
video_id: "69d7257f-40a1-497a-a5df-56c4a6e71ee0"
temas: []
---

# Refatorando subnets

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Criando cluster Kubernetes](f311-m03-criando-cluster-kubernetes.md)

← [Criando subnets](../m03-criando-cluster-kubernetes/f311-m03-a07-criando-subnets.md) · [Internet Gateway e Route Table](../m03-criando-cluster-kubernetes/f311-m03-a09-internet-gateway-e-route-table.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente criou o que? A gente criou duas subnets, a gente conseguiu listar as nossas zonas de disponibilidade da Amazon e tudo mais. Agora eu quero dar uma refatorada e deixar o nosso código um pouco mais flexível. Vamos fazer isso junto comigo? Então, bora lá! Seguinte meu povo, o que eu quero fazer é deixar tudo isso um pouco mais flexível. Esse full cycle aqui em todo local não está legal se eu quisesse mudar para outro valor ou qualquer coisa desse tipo. Então é por conta disso que eu vou fazer o seguinte, eu vou criar um arquivo aqui chamado de variables.tf, que é onde eu vou definir algumas variáveis para eu conseguir trabalhar.

**[00:45]** Então, qual é a primeira variável que eu vou colocar? Eu vou criar uma variável chamada de prefix. Essa variável de prefix vai ser o prefixo, basicamente, do que a gente vai utilizar. E nessa variável prefix eu já vou até criar o nome dela aqui. Então eu vou criar aquele arquivo terraform.tfvars. E aqui eu vou colocar prefix, eu vou chamar de full cycle. Agora fica melhor. Concorda comigo? Porque pelo menos eu tenho agora essa alteração. E agora aqui no meu VPC, o que eu vou fazer no final das contas? Eu vou fazer uma interpolação. Olha que nome bonito! Vamos interpolar, você deve, você já sabe essa parada. Vamos lá, eu vou colocar o seguinte, olha só, eu vou fazer o seguinte, var.prefix. E agora ele já sabe que ele vai substituir o que está aqui no meu prefix, full cycle, por esse cara aqui. Agora a coisa começa a ficar melhor, concorda comigo? E agora, aqui, eu também posso fazer a mesma coisa. E aqui eu posso fazer a mesma coisa. Por outro lado, galera, o que acontece?

**[02:01]** Tem uma coisa aqui que não está muito legal. Esses códigos repetidos aqui, dá pra funcionar? Funciona bem dessa forma? Funciona, mas tem um truque, tem algumas coisas que tem um truque que pode nos ajudar nesse trabalho. Olha só que eu vou chamar, eu vou chamar esse cara aqui, tá, de subnets apenas. Por que subnets? Olha só que maneira que eu vou fazer, eu vou fazer o seguinte, eu vou falar que eu quero criar duas subnets, ele até, meu autopilot, até funcionando bem. Olha só, eu vou falar que eu quero count to, agora aqui, ou seja, eu quero que ele faça isso duas vezes, legal? Qual que é a minha zona de disponibilidade que eu vou querer colocar esse cara aqui? Para não colocar forçado na minha subnet, eu vou pegar da minha, da minha variável daqui, ó, dessa minha listagem, que a gente pegou lá da Amazon. Então vou colocar o seguinte, ó, data.availabilityzone.available.names, olha, até completou aqui pra mim, count index, então o que ele vai fazer? Ele vai pegar o count to, ele vai fazer aqui, ó, aqui é zero, depois no próximo loop aqui é um, e daí ele vai pegar a zona de disponibilidade zero e um, né, que vai estar naquela lista daquele nosso array, então ele vai pegar basicamente a zona de disponibilidade A e B daquela nossa lista, legal? Então isso aqui, galera, já faz a gente facilitar demais a nossa vida, tá? Porque facilita mesmo, porque agora para cada interação

**[03:43]** que ele dá, né, na primeira vez ele vai pegar aqui zero, que vai pegar a zona de disponibilidade A, da segunda vez, né, a contagem é um, ele vai pegar a zona de disponibilidade B, aqui pra gente. VPCID, a gente vai manter exatamente o mesmo, tá? Outra coisa que a gente vai pegar é o CiderBlock, o CiderBlock a gente vai ter que mudar, não vai ter jeito, porque ele vai ter que gerar isso dinamicamente, mas também não vai ser difícil, a gente sabe que é nesse item que ele vai mudar o nosso CiderBlock, né, aqui é zero, um, dois, três, então o que a gente vai fazer, eu vou fazer o seguinte, olha só, count.index, também, então ele vai mudar, deixar zero, um, dois, três, quatro, de acordo com o número que a gente tá aqui, e o tags, aqui, eu vou colocar o prefixo, subnet, e aqui eu vou colocar o countindex aqui pra gente, no lugar de um, eu vou mudar o countindex, a única coisa que ele vai ficar subnet zero, subnet um, mas não tem problema, tá? E uma outra coisa que eu vou colocar aqui, que eu tinha esquecido, é que toda máquina que entrar nessa subnet, já que essa subnet nossa vai ser pública, eu quero que ele já gere um IP público pra essa subnet, então eu vou colocar aqui, é map underline public IP on launch, eu vou colocar esse cara igual a 4, tá? Então isso significa, todo recurso que a gente colocar dentro da subnet, ele já vai gerar um IP público aqui pra gente, legal? Então com isso aqui, galera, ele vai gerar as nossas duas subnets, num único recurso, e vai ficar muito bom, se eu mudar

**[05:27]** isso aqui pra 4, ele vai gerar 4 subnets, e assim vai, né? Então isso aqui facilita muito a nossa vida, tá? Eu vou deixar isso aqui comentado somente por referência aqui pra você, legal? Então tá aqui, galerinha do mal, vamos rodar aqui, ver o que que acontece, vou dar um menos menos auto-aprove, e ele deu conflito, por que que ele deu conflito? Ele deu conflito com aquela subnet antiga, né? Que ele ia criar, então deixa eu ver o seguinte aqui, é, porque ele já tinha aquela subnet, eu coloquei aquele recurso novo, né? Então o que que eu vou fazer é o seguinte, galera, só vou fazer uma paradinha aqui, eu vou rodar sem isso pra ele destruir aquela subnet antiga, só pra não dar ruim, tá?

**[06:24]** Vamos ver se ele destruiu aquela nossa subnet antiga, destruiu, vamos botar esse cara aqui, vamos ver se não vai dar ruim agora, tem que funcionar, tem que funcionar. Subnet 0, subnet 1, vamos lá, vamos, aí criou as nossas duas subnets, e agora nós temos que aparecer aqui, show? Subnet 0, zona de disponibilidade A, subnet 1, a zona de disponibilidade tem que ser a B, show de bola, né? E toda vez que a gente trabalhar com esse cara, ele vai ter que gerar um IP aqui pra gente, a gente tem essa quantidade de IP disponível, então eu tô feliz, tô muito contente aqui com as minhas duas subnets que a gente acabou criando, legal? Nosso próximo vídeo a gente vai continuar, mas eu só queria dar essa refatoradinha pra ajudar a gente durante todo o processo. Maravilha? Um grande abraço e até o nosso próximo vídeo!

---

← [Criando subnets](../m03-criando-cluster-kubernetes/f311-m03-a07-criando-subnets.md) · [Internet Gateway e Route Table](../m03-criando-cluster-kubernetes/f311-m03-a09-internet-gateway-e-route-table.md) →
