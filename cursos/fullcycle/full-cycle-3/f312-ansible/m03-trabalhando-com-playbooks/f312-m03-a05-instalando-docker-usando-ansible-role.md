---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Ansible"
modulo: "Trabalhando com Playbooks"
aula: 5
titulo: "Instalando docker usando ansible role"
duracao: "14:08"
status: transcrita
conteudo_id: 7380
video_id: "5a66ce82-5154-442f-aa00-b7d94408466c"
temas: []
---

# Instalando docker usando ansible role

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Ansible](../f312-ansible.md) › [Trabalhando com Playbooks](f312-m03-trabalhando-com-playbooks.md)

← [Trabalhando com ansible galaxy](../m03-trabalhando-com-playbooks/f312-m03-a04-trabalhando-com-ansible-galaxy.md) · [Instalando docker compose](../m03-trabalhando-com-playbooks/f312-m03-a06-instalando-docker-compose.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No nosso vídeo anterior a gente conseguiu rodar o nosso playbook baseado numa row que a gente criou. Porém, essas nossas tasks que a gente rodou não foi algo muito substancial, a gente rodou duas tasks bem simplórias ali. Agora eu quero fazer algo um pouquinho mais substancial para a gente avançar, a gente vai criar uma outra row somente para facilitar a nossa vida e a gente vai fazer o seguinte, a gente vai instalar o docker trabalhando aí com Ansible. E para isso a gente vai seguir meio que por padrão esse manual do docker, onde a gente tem que instalar, rodar apt-get update, apt-get install, add docker, aqui o dpd, para que ele funcione. Então a gente tem bastante coisa aqui para fazer o nosso docker rodar, legal?

**[00:56]** Então o que eu vou fazer agora aqui para a gente iniciar essa nossa jornada? Eu vou dar um ansible-galaxy-init-install-docker aqui pra mim. Ele já vai criar mais uma row aqui pra mim, e nessa row agora aqui eu tenho tasks. Normalmente, até que é uma boa prática, quando você tem uma row muito grande, você abre esse arquivo yaml e ao invés de você utilizá-lo, você dá basicamente como se fosse um include, e nessa include você chama outros arquivos. É bem comum isso, mas eu não vou fazer isso. O nosso arquivo aqui para instalar o docker nem é tão grande, mas já dá para a gente conseguir trabalhar um pouquinho com esse camarada.

**[01:48]** Primeira coisa aqui para a gente rodar a nossa task para instalar o docker. Ele está dando para dar um remove, antes eu nem vou dar, mas eu sei que o meu servidor está vazio, então não estou muito preocupado. Então a primeira coisa que ele faz é para a gente dar um apt-get update, apt-get install, esses caras aqui. Mas aqui nesse nosso caso, o que a gente pode fazer? Nós podemos colocar aqui, name install libs, e aqui eu vou colocar assim, apt, e aqui quais são as minhas libs que eu quero instalar aqui no final das contas. A primeira lib que ele fala é o apt-transport-https, essa aqui. A outra que ele traz aqui para mim é o ca-certificate-curl, aqui ele tentou ajudar, dinupg aqui, a curl ele pede-pede, aí ele tem essa aqui e o lsb-release, aquele comando. Maravilha, e aqui o state eu vou colocar aqui para mim latest, pode ser ele pega a última versão, mas eu vou deixar sempre aqui como present, aqui para mim, e aqui eu vou dar um update-cache="yes", porque eu estou fazendo isso? Para que ele dê esse apt-get update antes aqui para mim. Legal?

**[03:23]** Então, vamos configurar esse camarada agora aqui, eu vou no meu main e eu vou colocar outra rule aqui, que é install docker, legal? E agora ele vai rodar tanto o install-nginx, quanto o install-docker aqui para mim, tá? Então olha só, vamos lá rodar, nsbl-playbook-i, vamos botar ele aqui para rodar. Primeiro ele vai rodar do nginx novamente, legal? E depois disso ele vai começar a rodar o install-docker, tá vendo? Task-install-docker e a tarefa que ele vai rodar, legal? Então, ele conseguiu instalar esses pacotes que eu estava querendo aqui. Agora que eu tenho, deixa eu fechar o meu nginx, esse meu playbook, esse meu host, ficar apenas com esses mains. E agora, o que eu vou fazer? Eu vou para o meu próximo passo, meu próximo passo aqui, é que ele está falando para eu instalar a deep-dic, essa deep-dic, o que ela vai permitir? Que eu consiga adicionar um outro repositório externo, no meu source.list do docker, para que eu consiga fazer a instalação do docker, tá? Então, ele tem esse caminho desse cara aqui, que é download-linux, esse cara aqui. Mas o mais bacana é que o apt-get, ele, o comando aqui, apt, ele já tem algo que nos ajuda nesse caso aqui, tá? Então, a primeira coisa que eu vou colocar, eu vou colocar name install-apt-key-docker-dpd-key

**[05:11]** E aqui eu vou colocar o seguinte, apt-key, e agora, aqui no apt-key, o que que eu vou colocar? Eu vou colocar a url, que eu quero que ele faça a instalação, meu copilot já até me ajudou, e aqui eu vou colocar o state, como present, aqui para mim, legal? Outra coisa que provavelmente eu estou fazendo errado, é que está faltando o meu tracinho aqui do name, né? Show de bola! Uma outra coisa que eu vou fazer agora aqui, é, eu vou comentar essa linha do indirex, tá? Eu não quero que ele fique rodando o indirex o tempo inteiro aqui para mim. Outra coisa que ele vai pedir para mim, é para eu adicionar o meu source.list do docker no ubuntu aqui para mim, tá?

**[06:09]** E ele faz isso baseado na minha, no meu lsb-release, ele usa esse comando para saber qual que é a versão do linux que eu estou usando, etc, etc. Eu sei que eu estou rodando aqui na versão desse camarada, então, ao invés de rodar tudo isso, eu vou fazer o seguinte, eu vou, basicamente, dar um name add docker repository, e aqui eu vou colocar apt repository, e olha só o que ele já faz aqui para mim, bota exatamente aquele comando que eu estava querendo, tá? Uma coisa que é interessante, é que tudo que eu estou colocando aqui pra gente, tá? É baseado nessa chamada aqui que ele acaba fazendo. O grande ponto é que esse apt repository me ajuda pra caramba.

**[07:04]** Vamos ver se o copilot me ajuda também, porque ele que autocompletou aqui pra mim, vamos ver o que vai rodar. Então, eu vou rodar o meu main aqui, agora ele não vai rodar o install-indirex, porque eu comentei, ele vai dar aqui o install-libs, install-dpdkey, install-repository, vamos ver se vai funcionar. Momento de tensão, deixa eu tomar um chá. Vamos lá, amigão. Se não rodar, eu boto a versão do Ubuntu direto aqui pra mim, que acaba ficando até um pouquinho mais fácil aqui.

**[07:50]** Já era pra ter funcionado, vamos ver o que ele vai reclamar aqui pra mim. Ele deu um fail aqui pra mim, deu um fail aqui, não rolou a sugestão do meu copilot, então eu vou fazer o seguinte, eu vou colocar apple, eu vou colocar direto, na realidade, eu vou colocar direto, deixa eu ver se assim vai funcionar, eu acho que era o amd o tipo de máquina, só ver uma coisa, vamos ver se o meu lsb-release vai rolar. Vamos ver se vai funcionar com o meu repository.

**[08:40]** Como que ele tá dando? Ele tá dando um lsb-release-cs, deixa eu só confirmar aqui como é que tá. lsb-release-cs, ele tá pegando a versão stable. Em tese era pra rolar mesmo. Uma vez que a gente já instalou a dpdkey, vamos ver o que tá rolando aqui. O que eu não gosto é dessa demora, essa demora aqui me mata, já mostra que tá dando ruim em algum momento esse cara aqui pra mim. E deixa eu só ver inclusive se ele tá pegando certo a url que era pra funcionar também aqui.

**[09:30]** Vamos lá. Aqui pra mim. Na realidade, sabe o que eu tô achando? Eu acho que não é isso. Vamos no seguinte, eu vou colocar aqui diretamente a versão bionic stable, aqui eu vou tirar essas chaves e vamos ver se ele vai rolar agora aqui pra mim. Install libs, ele vai dar direto bonitinho aqui pra mim. Foi! Agora foi, agora funcionou aqui pra gente.

**[10:26]** Então rolou aqui o meu pacote. O lsb-release não estava rodando por algum motivo. Maravilha! Agora que a gente tem esse camarada, ele pede pra gente instalar o docker-ci, o docker-ci-cli e o container-dio-io. O container-dio, o container-runtime que o docker usa e o docker-community-edition que a gente está trabalhando aqui. Então o que nós vamos fazer nesse momento? Trabalhar novamente com o apt-install. Então vamos lá, eu vou colocar aqui, name, dois pontos, install docker. E agora aqui ficou fácil, o docker-ci que ele pede aqui pra gente e eu vou até colocar o outro também, qual que ele pediu aqui pra mim?

**[11:16]** O docker-ci, ci-cli e o container-dio-io. Na realidade, só de eu instalar o community-edition, ele já vai trazer esses caras como dependência. Mas vamos colocar aqui, eu vou colocar apt-name e nos names eu vou colocar esse cara aqui embaixo. Eu vou colocar o docker-ci, docker-cli e o container-dio-io que ele pediu aqui pra mim. Show de bola? E aqui eu vou dar um... Pronto pra cá, present. Vamos botar agora aqui pra ele instalar o docker aqui pra gente. Galera, da forma como você está vendo, é assim, passo a passo mesmo.

**[12:04]** E lembrando, tudo isso que ele está fazendo, ele está fazendo naquelas três máquinas. Depois a gente vai entrar nessas máquinas e tentar trabalhar ali com o docker pra ver se a parada funciona mesmo. Então isso aí é um ponto importante pra gente conseguir trabalhar. Então vamos aguardar que ele fazer a nossa instalação do nosso querido docker e garantir que está tudo funcionando aqui pra gente. Agora, lembrando pessoal, quando você faz a instalação, eu não sei se você já fez a instalação do docker na mão. Quando a gente instala o docker na mão, ele não instala pra gente o que? O docker compose, somente pra lembrar. Bom, funcionou aqui pra gente. Então em tese a gente está com o docker instalado.

**[12:53]** Eu vou pegar esse IP aqui, eu vou dar um sh-i, vou pegar aqui o nosso certificado, ubuntu, arroba essa máquina aqui. Eu vou entrar nessa máquina agora e eu vou digitar docker aqui, menos menos version. E aqui está o nosso docker instalado. Então a gente está com o docker instalado nas máquinas, nas nossas três máquinas. Se eu der um top aqui, eu também quero ver o nginx rodando. Em algum momento, se eu olhar aqui, eu vou ter que ter o meu processo do nginx. Na realidade, basta eu dar um ps-x grep nginx e está aqui o meu nginx rodando aqui pra mim também, porque a gente fez aquela instalação.

**[13:56]** Maravilha? Pessoal, passamos pela primeira etapa de instalar o docker. Segunda etapa agora, instalar o docker compose. Até o nosso próximo vídeo.

---

← [Trabalhando com ansible galaxy](../m03-trabalhando-com-playbooks/f312-m03-a04-trabalhando-com-ansible-galaxy.md) · [Instalando docker compose](../m03-trabalhando-com-playbooks/f312-m03-a06-instalando-docker-compose.md) →
