---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Ansible"
modulo: "Trabalhando com Playbooks"
aula: 7
titulo: "Inicializando docker swarm"
duracao: "12:15"
status: transcrita
conteudo_id: 7382
video_id: "e44dc648-445e-4af3-8229-5210c9389430"
temas: []
---

# Inicializando docker swarm

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Ansible](../f312-ansible.md) › [Trabalhando com Playbooks](f312-m03-trabalhando-com-playbooks.md)

← [Instalando docker compose](../m03-trabalhando-com-playbooks/f312-m03-a06-instalando-docker-compose.md) · [Realizando join no manager](../m03-trabalhando-com-playbooks/f312-m03-a08-realizando-join-no-manager.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora que a gente tem o Docker instalado, a gente vai fazer algo um pouco diferente, tá? Nós vamos configurar um cluster de Swarm. O que é isso? O Docker possui uma forma de escalar, ou seja, já pensou se eu quiser fazer com que as minhas máquinas elas consigam rodar os mesmos containers e a gente pode botar um balanceador de carga em cima e o Docker gerenciar tudo pra mim? Eu escolho quantas máquinas eu vou querer rodar e tudo mais, né? Quantos containers eu vou querer rodar nessas máquinas, né? Então, isso aí é muito bacana e o Docker possui esse recurso do Swarm, né?

**[00:48]** Obviamente que você não pode comparar um Swarm a um Kubernetes da vida. O Kubernetes é muito mais completo, mas o Docker Swarm permite você conseguir subir o seu container em mais máquinas ao mesmo tempo, onde essas máquinas fazem parte de um cluster, legal? Então, hoje é o momento de você aprender um pouco mais sobre o Docker Swarm, mas ao mesmo tempo você conseguir aprender a fazer a configuração de um cluster Swarm utilizando o Ansible, legal? Então, vamos nessa, vamos botar a mão aqui na massa pra gente trabalhar. Bom, seguinte galera, a primeira coisa que a gente tem que pensar é que a gente vai precisar adicionar mais role aqui pra trabalhar com o nosso Swarm, legal?

**[01:36]** Uma outra coisa que você também vai perceber é o seguinte, quando eu tô trabalhando com Swarm eu tenho duas categorias de máquinas. Tem máquinas que são os meus managers e tem máquinas que são os meus workers, tá? O manager é o cara que gerencia, vamos dizer, o cluster. E eu posso ter mais managers dentro de um cluster também, tá? Inclusive é super recomendado. Então, o que você vai fazer aqui nesse caso? A gente tem que conseguir separar aqui os nossos hosts, que tá tudo dentro de all, qual dessas máquinas aqui vão ser os nossos managers e quais dessas máquinas aqui vão ser os nossos workers. Nesse nosso caso, eu vou colocar o seguinte, ó, manager e worker, tá?

**[02:25]** Então, a gente vai ter um manager no nosso cluster e dois workers rodando. Então, essas três máquinas vão fazer parte do nosso cluster Swarm. E agora que eu tenho uma categorização aqui por grupos, o que vai acontecer? Eu vou ser obrigado também a duplicar esse cara aqui pra gente trabalhar. Então, o que eu vou fazer aqui agora? Eu vou querer executar um comando apenas no meu manager. Então, aqui eu vou colocar manager. E toda vez que eu rodar isso aqui, essas rows, essas rows vão ser executadas apenas nessas máquinas aqui. Nesse caso, uma máquina apenas, tá? Por enquanto, aqui eu vou deixar inteiro comentado, legal? E agora aqui eu vou criar uma nova row aqui pra gente.

**[03:11]** Qual vai ser a nossa row? Ansible, Galaxy, Init. Eu vou colocar assim, ó, Docker Swarm Manager, legal? E agora ele vai criar uma row aqui pra mim, do meu Swarm Manager. Show? Maravilha? Tá feliz, tá contente? Show de bola, maravilha. Agora, o que que acontece? Agora que a gente tem essa nossa row criada, obviamente a gente vai pegar essa nossa row aqui. Opa, o que que eu tô moving to trash? Quero copiar esse nome aqui só pra não dar ruim, tá? Então, eu vou colar aqui. E eu sei que todas as vezes que eu rodar, esse cara vai rodar apenas nessa máquina, essa row aqui.

**[03:58]** E agora, nessa row, eu vou chegar aqui na minha task, tá? E aqui nessa minha task, eu vou iniciar o meu Docker Swarm, legal? Como que eu inicio o Docker em Swarm Mode? Eu vou colocar um name, vamos chamar aqui Init Docker Swarm. E aqui eu vou colocar o seguinte, ó, Docker Swarm. E eu vou colocar aqui, ó, pra mim, State Present, legal? Aqui pra mim. Agora que eu tô fazendo isso aqui, eu acho que as coisas vão ficar um pouquinho mais simples. Olha só que interessante. Eu vou chegar agora aqui e vou rodar o meu Ansible Playbook, né? Playbook. Vou dar um Enter.

**[04:45]** Ele vai rodar, perceba, apenas no Manager, apenas nesse IP e ele deu um Docker Swarm aqui pra mim, tá? Então, ele iniciou o meu Swarm, tá? Basicamente é um comando, Docker Swarm init. Somente pra garantir que isso aqui tá funcionando, o que que eu vou fazer? Eu vou entrar nessa máquina aqui, eu vou até criar uma nova aba pra ficar um pouco mais fácil. SH-I, essa máquina mesmo? É. Vou entrar nessa máquina. Aí, show de bola. Sul do Sul. Se eu chegar agora aqui, dá um Docker Swarm, você vai ver que eu tenho diversos comandos que eu posso rodar.

**[05:34]** Um comando que eu posso rodar, inclusive, aqui pra mim, é verificar se eu tenho Nodes no meu Cluster. Então, eu posso rodar, por exemplo, Docker Node LS. E se você verificar agora aqui, eu tenho um Node rodando aqui pra mim. E ele tá falando, inclusive, que esse meu Node é o líder, tá? O que que isso significa? Que esse nosso Manager, ele é um Manager e esse Manager aqui, ele tá do tipo líder. Ou seja, é o cara que tá liderando o meu Cluster nesse momento agora aqui. Legal? Então, isso aqui é um ponto importante. Agora, um outro ponto importante é o seguinte. Como que eu faço para que outras máquinas possam acessar esse meu...

**[06:23]** Não acessar, Join o Cluster. Ou seja, fazer com que essas máquinas entrem e façam parte do meu Cluster. E é nesse momento aqui que a gente precisa, no final das contas, ter um Token, uma URL, pra dizer que a gente vai fazer o Join naquele Cluster. Então, olha só que interessante. Se eu der um docker swarm join token e eu falar aqui, ele vai me fazer uma pergunta. Você quer rodar, você quer o Token de Worker ou o Token de Manager? Qual que é a diferença? Se eu gerar um Token de Manager e eu passar esse link pra outra máquina, quando essa máquina entrar no meu Cluster, essa máquina vai ser um Manager.

**[07:09]** Se eu der um Token de Worker, quando a máquina entrar no meu Cluster, ela vai ser um Worker. Então, nesse meu caso, eu quero pegar o meu Token de Worker. E olha só, isso significa que qualquer máquina que entrar aqui, vai fazer parte do meu Cluster. Desde que ela esteja dentro dessa mesma rede, inclusive. Apesar que eu poderia pegar o IP externo e qualquer máquina poderia entrar aqui pra mim. Mas de uma forma geral, olha só, é essa URL que eu preciso que as outras duas máquinas que eu tenha, execute, rode esse comando pra ela fazer o Join no meu Token. O grande ponto é que a gente tem um probleminha aqui.

**[07:58]** Qual que é o nosso problema? É que quando eu dei um init, eu não sei qual que é o meu Token agora aqui, nesse momento. Então, como que eu poderia, por exemplo, rodar um comando aqui, onde eu conseguisse pegar esse Token que foi gerado e eu guardar esse Token comigo? Porque se eu guardar esse Token comigo, eu posso fazer com que eu reutilize esse Token em outros Playbooks. Então, essa que é a minha ideia aqui. Então, como que eu faço aqui no final das contas isso? Eu vou fazer o seguinte, eu vou colocar aqui, eu vou chamar isso aqui de Join Token. O que que eu vou fazer agora aqui? Nesse meu Join Token, eu vou fazer o seguinte, eu preciso pegar o conteúdo desse meu Join Token.

**[08:48]** Eu preciso pegar o conteúdo do meu Join Token. Então, isso aí é um ponto importante aqui pra mim. Então, o grande ponto aqui é o seguinte, como que eu consigo pegar? Eu posso chamar uma parada aqui no Ansible, chamado de Set Fact. E o que que o Set Fact faz? Ele vai pegar uma informação e guardar essa informação com ele. Então, nesse caso, qual que vai ser a informação? Eu não vou chamar, eu vou usar um outro padrão aqui. Vou chamar de Join Token Worker aqui pra mim. E eu quero pegar a informação do meu token e guardar nessa espécie de variável aqui pra mim. Mas como que eu consigo pegar o Join Token do meu init aqui?

**[09:36]** Porque esse cara aqui, no final das contas, inicializou o cluster pra mim. E eu quero pegar o Join Token desse cara aqui, que é o resultado final quando ele inicializa aqui no meu cluster. Então, o que que eu vou fazer? Eu vou registrar essa minha tarefa aqui com um nome específico, como se fosse um ID dessa minha tarefa. E o ID da tarefa que eu vou registrar vai ser o seguinte, olha só. Eu vou dar aqui um register, dois pontos, e eu vou chamar ele de init swarm. Então, toda vez que eu utilizar o init swarm aqui pra mim, no final das contas, o que eu tô fazendo? Eu tô pegando os dados dessa tarefa e eu consigo acessar os outputs dessa tarefa. Então, agora aqui, olha só o que eu vou fazer.

**[10:22]** Eu vou fazer o seguinte, eu vou colocar init swarm, ou seja, já acessei esse cara. E agora, no init swarm, eu quero pegar aqui o meu swarmfacts.jointokens.worker. Basicamente, isso me permite pegar aquela URL que foi gerada aqui pra mim. Então, o que que acontece? Quando eu acesso esse cara, ele vai me gerar uma espécie de objeto. Como que eu sei esse objeto? Olha a documentação do docker swarm. Ele mostra essa série de objetos, como é que eu pego aqui.

**[11:07]** Então, com isso agora aqui, eu tô guardando essa espécie de variável aqui pra mim, pra eu poder reutilizá-la em algum momento. Vamos ver apenas se eu não quebrei nada, se eu não fiz nada errado aqui. Então, eu vou voltar aqui nesse camarada. Vamos ver se tá tudo certo. Vou rodar. Ele vai dar um init no swarm, já deu um init e ele vai pegar essa informação. Conseguiu pegar aqui o meu join. Então, tá tudo certo. Consegui pegar a informação. Não deu ruim aqui, aparentemente, pra mim. Legal? Agora, o que que eu vou fazer?

**[11:52]** Eu vou criar uma outra row aqui pra mim. E qual que vai ser essa minha row que eu vou criar? Ela vai ser uma row específica para fazer com que aquelas minhas duas outras máquinas possam dar um join no meu cluster. Isso a gente vai ver no nosso próximo vídeo.

---

← [Instalando docker compose](../m03-trabalhando-com-playbooks/f312-m03-a06-instalando-docker-compose.md) · [Realizando join no manager](../m03-trabalhando-com-playbooks/f312-m03-a08-realizando-join-no-manager.md) →
