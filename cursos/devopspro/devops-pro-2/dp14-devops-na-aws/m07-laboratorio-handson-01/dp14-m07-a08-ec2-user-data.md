---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Laboratório HandsOn 01"
aula: 8
titulo: "EC2 user data"
duracao: "06:24"
status: transcrita
conteudo_id: 394
video_id: "f8ea2548-1888-49a7-bedb-cfd0fcaef10b"
temas: []
---

# EC2 user data

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Laboratório HandsOn 01](dp14-m07-laboratorio-handson-01.md)

← [EC2](../m07-laboratorio-handson-01/dp14-m07-a07-ec2.md) · [Introdução](../m08-laboratorio-handson-01-terraform/dp14-m08-a01-introducao.md) →

## Conteúdo

Link para o shell script de instalação:

https://drive.google.com/drive/folders/1G_n_eLZvfaYO2nZ1fQSCGHOxyDeKlK-0?usp=drive_link

## Transcrição

**[00:00]** Legal, então aqui as nossas máquinas estão sendo eliminadas e eu quero mostrar aqui uma outra forma de configurar aqui essas máquinas. Vamos então ver aqui em Launch. Eu quero te mostrar um recurso chamado User Data. No User Data você consegue inserir comandos de instalação e inicialização da sua máquina virtual. Então você pode fazer o setup de algumas coisas inicialmente pode executar ali a criação dos contêineres como a gente fez aqui é importante seguinte user data ele é utilizado para configurações execução de scripts iniciais simples é óbvio que o ideal aqui para automatizar, para poder fazer o processo de configuração da maneira mais eficiente seria utilizando o Ansible.

**[00:50]** Mas o User Data quebra um galho aqui e ajuda bastante. Então vamos lá. Vamos fazer aqui novamente. Eu vou pegar aqui o nome. Vai ser AVG EC2DB. Mesmo processo. A gente vai fazer aqui todo o passo a passo. Mesma instalação. Vou utilizar aqui o mesmo que IP, vou fazer aqui a configuração de rede, no caso aqui, utilizando a VPC também, no caso aqui, o banco de dados não, vou colocar assinando o IP, vou colocar aqui, no caso, o privado, a gente vai selecionar aqui o Security Group, no caso do banco de dados, e aqui embaixo, ao invés de ir direto em Launch, eu vou pegar aqui, vou vir aqui embaixo, em Advanced, vou abrir aqui o Advanced, e aqui embaixo eu vou no User Data.

**[01:40]** Você pode subir o arquivo ou você pode colocar o arquivo aqui diretamente. Eu, no caso, já tenho aqui os scripts, a instalação do Docker. E aqui embaixo eu vou adicionar também, por que não, para criar o container. Então, vem aqui, coloco aqui o comando e ele vai fazer para mim. Aqui, no caso, eu poderia subir esse conteúdo já em base 64 encodado em base 64 como não tá é esse cara deixa desmarcado se tivesse em base 64 eu marcar esse cara beleza vamos executar aqui beleza e já criou e agora vou fazer a mesma coisa com a aplicação da com a minha máquina web no caso aqui tá impendinha lá e tá criando aqui no caso as máquinas já terminaram naquelas nossas máquinas anteriores mas eu já vou fazer o seguinte como eu já tenho aqui o IP da máquina privada eu vou até copiar ele aqui aí vou colocar no notepad que eu vou precisar desse IP eu vou já começar o processo de criação ou melhor vou esperar que ele terminar deixa ele terminar inicialização certo a gente continuar pronta aqui ó já foi aí terminou aqui de executar então nesse momento de inicialização ele não só iniciou ali o servidor mas ele também executou ali o script que

**[03:20]** tava no user data então agora vamos fazer a mesma coisa com a nossa aplicação web eu vou pegar aqui eu já tenho aqui tudo anotado tá então vamos já colocar aqui na mesma coisa que a gente fez antes botar aqui é mais um Ubuntu free tire colocar aqui ó web devops pro editar aqui as configurações de rede, colocar aqui, no caso não vai ser privado, vai ser público, botar aqui o IP e agoraicionar aqui também o comando de criação do container lembrando que aqui eu tenho que mudar o ip colocar o ip lá da minha máquina que é o mongodb criei aqui meu notepad coloquei aqui e agora vamos executar vamos só conferir ver se tá tudo ok VPC ok da um launch instance e agora tem que esperar o processo novamente de inicialização servidor e também de execução ali do script beleza, ele executou aqui, então agora, teoricamente se eu pegar aqui, esse IP aqui, e colocar aqui, ele já vai estar funcionando a aplicação, vamos dar uma olhada, opa opa, foi

**[05:01]** olha que delícia meu irmão olha que maneiro cá então é o uso do user data vai te ajudar nesse processo aqui onde você é consegue fazer aí uma configuração básica já tá tudo funcionando da mesma, da mesma forma que tava o outro. Pô, a felicidade, né, quando executa assim de primeiro e funciona, né, pô, é uma delícia. Vamos lá, ó, vamos enviar aqui. No caso, ele configurou. Vamos ver aqui, vamos lá. Tá com alguma lentidão aqui. Mas se ele carregou aqui tudo no banco de dados ele tá se comunicando vamos ver o impacto novamente aqui vou botar aqui agora na cadastrar teste vamos ver aqui salvar a salvou a não tinha que salvar também o outro beleza então beleza show de bola. Então, conseguimos aqui montar o laboratório do zero, passando por todo o processo, e você viu ainda como simplificar o setup utilizando o UserData.

**[06:13]** Lembrando, ele serve para configurações simples. Se você tem um gerenciamento complexo de configuração para as suas EC2, é importante que você utilize o Ansible.

---

← [EC2](../m07-laboratorio-handson-01/dp14-m07-a07-ec2.md) · [Introdução](../m08-laboratorio-handson-01-terraform/dp14-m08-a01-introducao.md) →
