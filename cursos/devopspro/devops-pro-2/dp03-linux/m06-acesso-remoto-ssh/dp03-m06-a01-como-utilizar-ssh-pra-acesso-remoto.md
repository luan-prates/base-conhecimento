---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Linux"
modulo: "Acesso remoto SSH"
aula: 1
titulo: "Como utilizar SSH pra acesso remoto"
duracao: "03:12"
status: transcrita
conteudo_id: 18
video_id: "74d6fe29-275b-420b-a2b3-a8d3521dac19"
temas: []
---

# Como utilizar SSH pra acesso remoto

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Linux](../dp03-linux.md) › [Acesso remoto SSH](dp03-m06-acesso-remoto-ssh.md)

← [Gerenciamento de processos no Linux](../m05-gerenciamento-de-processos/dp03-m05-a01-gerenciamento-de-processos-no-linux.md) · [Pesquisa de Satisfação](../m07-pesquisa-de-satisfacao/dp03-m07-a01-pesquisa-de-satisfacao.md) →

## Transcrição

**[00:00]** Um recurso indispensável para você que quer trabalhar com DevOps, desenvolvedor, arquiteto, enfim, seja lá o que for, você vai utilizar bastante é o SSH ou Security Shell. O Security Shell ou SSH é uma forma segura de acessar máquinas e executar os comandos remotamente nessas máquinas o SSH um protocolo para troca segura de informação a execução dos comandos é feita de forma remota você consegue trabalhar com o SSH utilizando usuário e senha ou par de chaves ele é leve e muito fácil de usar e amplamente utilizado no mercado nós vamos utilizar aqui as duas formas de uso do SSH, com usuário e senha e também utilizando par de chaves. A primeira delas vai ser utilizando aqui usuário e senha. Então eu vou puxar aqui o meu perfil, o meu painel na DigitalOcean, você pode utilizar aí qualquer serviço de cloud ou até máquina remota no seu ambiente de data center aqui no caso vou criar um droplets certo vou criar aqui um ubuntu vou criar uma maquininha bem simples botar aqui nova york e aqui eu não vou utilizar chave nenhuma eu vou utilizar ó senha então aqui eu vou botar 1 2 3 4 5 e não dá aqui senha 1 2 3 4 5 6 123456

**[01:48]** ah não pode... deixa eu ver aqui 123456 senha, pronto beleza, criei aqui a senha vou criar aqui a minha máquina e pra acessar essa máquina,ei terminar aqui de criar aqui criando e para terminar aqui e usar a máquina vou pegar aqui o ip aqui ó cadê tá criando aqui ainda tá criando aqui ainda vamos lá deixa eu terminar aqui beleza, terminou deixa eu acessar aqui deixa eu dar um refresh aqui no caso tá utilizando aqui esse IP eu vou acessar aqui, utilizando aqui esse IP eu vou acessar aqui ó, utilizando SSH vou botar aqui o usuário, root o host, no caso vai ser o IP e vou executar aqui ele vai adicionar aqui como uma máquina segura vai pedir aqui a minha senha 123456 jogo da velha senha foi que eu defini e olha eu consigo acessar remotamente a minha máquina utilizando SSH utilizando o usuário e senha para sair exit e eu volto para minha máquina agora eu vou fazer o acesso remoto utilizando par de chaves.

**[03:28]** Mas como é que funciona isso? Para acessar remotamente utilizando par de chaves, eu tenho que criar uma chave pública e uma chave privada para acessar o meu servidor. A chave pública funciona como um cadeado e a chave privada funciona como uma chave basicamente eu vou criar esse par de chaves aqui na minha máquina e eu vou pegar a chave pública que no caso atua como um cadeado e colocar esse cara lá no meu servidor utilizando aqui a digital ocean no caso mas você pode utilizar qualquer outro serviço de nuvem e a chave privada vai ficar na minha máquina. E quando eu for acessar essa máquina remotamente, eu utilizo essa chave para poder acessar o meu servidor.

**[04:14]** Então vamos fazer isso agora. Para fazer esse processo aqui, eu tenho que utilizar o comando ssh-keygen, que vai gerar para mim uma chave eu tenho que passar o tipo de chave no caso aqui eu posso utilizar o rsa dsa tem uma porrada de opções aqui no caso eu vou utilizar o rsa e eu posso passar aqui também o tamanho dessa chave, que no caso aqui eu vou utilizar 2048 bits. Executo aqui e vai criar para mim o par de chaves. No caso eu já tenho, mas eu vou sobrescrever. Eu posso colocar uma senha, na verdade eu devo colocar uma senha nessa chave.

**[05:07]** Vou colocar aqui novamente. Beleza, gerei a chave. Se eu vir aqui agora, ls.ssh e listar, aqui ele tem o id rsa, que no caso é a minha chave privada, e o id rsa.pub, que é a minha chave pública, que vai ser aqui no caso o meu cadeado. Para utilizar a minha chave, eu vou vir aqui, opa, vou vir aqui, vou dar um catch, e no caso vou utilizar id.pub vou pegar aqui o conteúdo aqui do arquivo essa chave pública e vou adicionar aqui ó no caso da digitaloceanar aqui ó aula adiciono beleza e agora eu posso criar uma outra máquina e aqui um outro dopritz mesmo setup só que agora eu vou utilizar aqui a chave ssh certo defino aqui botar esse nome aqui e aqui o droplets ele vai criar beleza que eu criou aqui meu ip e agora eu posso acessar aqui utilizando ssh também ó

**[06:52]** ssh root colo aqui opa a máquina tava subindo ainda mesma coisa aqui ó para adicionar como máquina confiável de acesso funcionou porque porque ele não pediu senha não pediu nada porque ele utilizou a chave que eu acabei de criar se eu vir aqui agora exit e eu saio também e caso eu queira apontar para minha chave privada que não esteja no meu diretório padrão, porque aqui no caso o que aconteceu? ele utilizou a chave que estava no meu diretório padrão, vir aqui .ssh id, ele usou essa chave aqui, certo? Mas eu posso vir aqui e executar apontando outra chave, certo?

**[07:54]** No caso aqui, eu vou utilizar o .ssh id mesmo. Posso definir aqui uma outra chave que não seja essa padrão certo então para fazer acesso remoto a qualquer servidor utilizando SSH você tem essas duas formas com usuário e senha e com par de chaves o que eu recomendo par de chaves mas tem um detalhe esse arquivo aqui você tem que guardar com muito carinho porque se você perder essa chave aqui já era, você vai ter que criar outra parte de chave cada chave lá no seu servidor

---

← [Gerenciamento de processos no Linux](../m05-gerenciamento-de-processos/dp03-m05-a01-gerenciamento-de-processos-no-linux.md) · [Pesquisa de Satisfação](../m07-pesquisa-de-satisfacao/dp03-m07-a01-pesquisa-de-satisfacao.md) →
