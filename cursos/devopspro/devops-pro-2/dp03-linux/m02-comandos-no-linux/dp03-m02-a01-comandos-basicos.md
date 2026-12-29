---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Linux"
modulo: "Comandos no Linux"
aula: 1
titulo: "Comandos Básicos"
duracao: "07:10"
status: transcrita
conteudo_id: 13
video_id: "afd3a968-93b5-4fbb-9ab6-b66433a1f1af"
temas: []
---

# Comandos Básicos

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Linux](../dp03-linux.md) › [Comandos no Linux](dp03-m02-comandos-no-linux.md)

← [Como é o sistema de arquivos no Linux](../m01-introducao/dp03-m01-a03-como-e-o-sistema-de-arquivos-no-linux.md) · [Comandos pra Arquivos e Diretórios](../m02-comandos-no-linux/dp03-m02-a02-comandos-pra-arquivos-e-diretorios.md) →

## Transcrição

**[00:00]** A melhor forma de interagir com o Linux para o profissional que vai atuar com DevOps, desenvolvimento, arquitetura, com certeza é utilizando linha de comando no terminal. Existem uma porrada de comandos para você interagir com o Linux, criar usuário, listar diretório, tem uma porrada de comandos. Mas eu vou mostrar aqui os principais e depois categorizados por diretórios arquivos processo a gente vai ver cada categoria ali e os principais comandos certo primeira coisa que você vai ter que fazer é abrir o seu terminal deixa eu puxar aqui o meu terminal deixa eu dar um zoom aqui também. E o primeiro comando que eu quero te mostrar é o UNAME.

**[00:48]** O UNAME retorna o nome e a versão do kernel do Linux. Então aqui, eu digitei aqui UNAME e ele vai me mostrar. É o Linux. Mas eu posso passar aqui alguns parâmetros também juntos, algumas flags, onde ele vai me dar mais detalhes. Como, por exemplo, UNAME-S, que ele vai me dar mais detalhes, como por exemplo, o name menos s, que ele vai printar aqui o nome do kernel, que no caso é o Linux mesmo. Eu posso botar o name menos n, onde ele vai botar aqui o meu nome de usuário da minha máquina, o nome da minha máquina na rede, aqui, popos, popos. máquina na rede, aqui ó, PopOS, PopOS, posso digitar também o name menos k, ou melhor, menos r, onde ele vai me dar aqui o release do kernel, certo? O name menos v, opa, faz certo que dá certo, o name menos v, aqui aqui, ele vai me dar também a versão do kernel, aqui é a release e aqui é a versão do kernel, certo?

**[01:53]** Agora, também posso botar o name-m, que vai me dar o nome do hardware, certo? No caso aqui x86, o name menos p que vai me dar aqui o tipo de processador que eu estou utilizando o name menos i, que é a plataforma do hardware, também é x86, todas elas aqui vão ser x86 posso botar também o name menos o para conseguir aqui o sistema operacional Que no caso é o GNU Linux E eu também tenho o name Menos a Que me dá todos esses detalhes Em um comando só Me dá aqui a versão do kernel O nome do kernel O nome da máquina no host A release do kernel A versão do kernel tudo isso em um único comando então se eu quiser saber alguma algum detalhes sobre a versão do kernel os detalhes do kernel que eu tô utilizando no linux eu vou utilizar o o name um outro comando que eu também vou o outro comando que você também vai utilizar bastante é o clear já acabei de executar ele inclusive o clear vai limpar o seu console então deixa eu digitar aqui novamente o name-a eu tenho aqui o meu console cheio de informação, posso botar várias vezes e se eu vir aqui em clear ele vai lá e limpa o terminal pra mim. Outro comando que você também vai utilizar bastante é o sudo. Lembra que eu falei que eu tenho no linux o usuário root

**[03:36]** e que ele é o administrador do sistema e tem o poder de fazer qualquer coisa no sistema operacional? Então, com o su, você vai executar um comando utilizando esse super usuário. Então, se eu executar aqui sudo, o name, no caso aqui eu não precisaria executar como sudo, como root, mas aqui no caso eu vou executar. Eu executo, ele vai pedir minha senha, b aqui minha senha a executa o comando então qualquer comando que precise de permissões de administrador para ser executado você vai colocar o sudo na frente se você vir aqui também ó sudo su você entra como root no terminal, você loga como root, tanto que mudou aqui, ó, aqui era Fabrício Veronese, aqui PopOS, agora, ó, usuário, root e aqui PopOS, tanto que aqui mudou também, ó, na frente aqui, ó, quando tem esse jogo da velha, quer dizer, essa hashtag aqui, quer dizer que eu estou como super usuário aqui ó não tô como super usuário seu agora é um exite eu volto ao meu usuário Fabrício Veronesi então sempre que você precisar executar um comando como root você utiliza o sudo e um outro comando bem legal aqui é o com ele você vai saber qual o usuário que tá logado no sistema operacional então executa aqui ó eu sei que quem tá logado aqui ó Fabrício Veronesi tá logado nessa máquina outro comando interessante também é o free com esse cara você vê quanto tem de consumo e uso de memória.

**[05:28]** Aqui ele mostra quantas memórias eu estou utilizando, quanto que eu tenho, quanto está sendo utilizado, quanto livre, e também o uso de memória swap. Eu também tenho aqui o comando shutdown. Opa! Ih, rapaz! Shutdown. Aqui no caso, eu não vou... O digita certo também shutdown onde eu executo para desligar a minha máquina se eu colocar aqui shutdown-r ele vai fazer o reboot da minha máquina e eu boto aqui no caso o now ele vai rebootar minha máquina se eu executar aqui com enter não vou fazer isso que vai detonar aqui a gravação mas você executar e dar um enter ele vai reiniciar a sua máquina o último aqui comando básico é o man ele abre o manual do comando do recurso que você quer utilizar aqui no caso não botei nada né faz certo que dá certo eu viro aqui ó man sudo ele me mostra os detalhes do comando sudo aqui no caso eu posso botar a seta para baixo ele vai percorrer aqui para mim descendo com os mais detalhes eu vou ver aqui ó que ele sai posso dar um clear man clear aqui ó vai me mostrar também os detalhes desse comando posso passar aqui outros parâmetros mas basicamente sempre que você tiver dúvida em algum comando você pode botar aqui man o nome do comando que você vai saber mais detalhes sobre o comando ou recurso que você está querendo utilizar.

---

← [Como é o sistema de arquivos no Linux](../m01-introducao/dp03-m01-a03-como-e-o-sistema-de-arquivos-no-linux.md) · [Comandos pra Arquivos e Diretórios](../m02-comandos-no-linux/dp03-m02-a02-comandos-pra-arquivos-e-diretorios.md) →
