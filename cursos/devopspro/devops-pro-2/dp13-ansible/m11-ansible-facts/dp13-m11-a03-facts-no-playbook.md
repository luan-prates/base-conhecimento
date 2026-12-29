---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Ansible Facts"
aula: 3
titulo: "Facts no Playbook"
duracao: "09:03"
status: transcrita
conteudo_id: 339
video_id: "3fe3ccc6-13a6-4bc3-94d5-9d4a6facc90a"
temas: []
---

# Facts no Playbook

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Ansible Facts](dp13-m11-ansible-facts.md)

← [Consultando facts com Ansible ad hoc](../m11-ansible-facts/dp13-m11-a02-consultando-facts-com-ansible-ad-hoc.md) · [Introdução](../m12-ansible-templates/dp13-m12-a01-introducao.md) →

## Transcrição

**[00:00]** Para usar esse cara num playbook, eu vou fazer o seguinte. Eu vou abrir o meu VS Code. Eu tenho um playbook aqui vazio. Então, eu vou criar aqui um playbook para trabalhar com as informações dos facts. Eu vou fazer aqui a estrutura, né? Name, ver os dados de fact, certo? Vou colocar aqui os hosts. Vou utilizar todos, vou botar aqui o meu remote user como root mesmo, e aqui eu vou utilizar as minhas tasks, né? Eu vou criar as minhas tasks. Vou botar aqui o name utilizando o setup, deixa eu ver o que eu vou visualizar aqui é ver a rede tá vou botar aqui esse nome mesmo e agora que que eu vou fazer vou utilizar o ansible.builtin.debug porque eu quero ver ali só a informação do meu fact. Então, eu vou utilizar aqui o message para visualizar.

**[01:07]** E para pegar um fact e visualizar o dado, ou trabalhar com esse dado, eu tenho que ter o nome do meu fact. Eu já sei que existe lá o Ansible ETH0, que é o adaptador de rede que tem todas as informações de rede de cada máquina. Então, aqui eu vou utilizar a mesma anotação de template que a gente utilizou com variáveis e também com o register, só que agora trabalhando com o fact. Então, eu coloco aqui, ó, Ansible underscore é TH0, né? Ele vai estar aqui para mim todas as informações do meu adaptador de rede é th0 então eu venho aqui agora vou executar com ansible playbook certo menos e holes e vou utilizar aqui o meu playbook.yml executa esse cara vamos ver ver o que vai acontecer aqui, o que vai dar de resultado show de bola, aqui em cima, você vê que ele fez aquela etapa o getInfacts, onde ele pega essas informações para poder utilizar depois, já que eu vou utilizar, e aqui ele bota, ver a rede, aí ele me mostra, ok, a máquina que eu estou utilizando nesse momento.

**[02:26]** A mensagem pega todas as informações do dispositivo aqui de rede. Ó, pv4, address, aqui a mesma coisa e por aí vai. Mas, pô, Fabrício, você pegou aqui um objeto complexo, né, para trabalhar. Eu só quero um dado. Por exemplo, eu quero o endereço IP. Eu quero o endereço IP das máquinas para poder inicializar um cluster Kubernetes com um kubeadminit ou um kubeadn join para poder conectar a máquina, botar ali, saber o IP para fazer um join. Enfim, eu quero só o endereço IP da máquina. Não tem problema. saber o ip para fazer um join enfim eu quero só o endereço ip da máquina não tem problema que eu vou fazer eu volto aqui vou botar o eth0 vou utilizar o campo ipv4 que é o campo onde eu tenho os dados referentes aqui ó a ipv4 da máquina poderia pegar o IPv6 também, e aqui eu vou pegar o address.

**[03:29]** Então, se você utilizar o setup para pegar os campos certinho, a hierarquia de campos que você quer utilizar, você, putz, vai se dar muito bem, mesmo que você não saiba ali qual que você quer usar exatamente. Você pode utilizar o setup, pegar as informações e ir fazendo o seu playbook de forma correta. Olha lá, ele executou e ele mostra para mim aqui o IP público de cada uma das máquinas. Se eu vir aqui, deixa eu pegar aqui o meu painel da Digital Ocean, eu tenho de todas as minhas máquinas, certinho. Então, se você quiser trabalhar com as informações das máquinas que você está gerenciando nesse momento, cara, você vai utilizar o Gathering Facts, você vai pegar o campo que você realmente quer e vai trabalhar baseado nesses valores.

**[04:26]** Então, a forma de pegar os valores é exatamente essa. Você pode também fazer o seguinte. Você pode registrar esse valor com alguma alteração. A gente vai ver como trabalhar com isso mais para frente. E você pode, inclusive, saber qual é a distribuição que você está utilizando. Porque tem um campo aqui que é o Ansible underscore distribution. Que é justamente a distribuição Linux da máquina. Então, se eu executar aqui novamente, ele vai pegar aqui. Executar, vai pegar aqui os facts. Olha lá, eu vou ver qual é a distribuição Ubuntu então você pode baseado na distribuição que você tá utilizando naquele momento para cada máquina fazer ali uma uma execução diferente você pode por exemplo aqui ó eu tô trabalhando com Ubuntu, mas digamos que em um conjunto de máquinas no seu inventário você tem máquinas Ubuntu, Red Hat, você tem distribuições diferentes.

**[05:33]** Você pode criar condicionais baseadas na distribuição para você fazer o setup correto. Não utilizar o apt quando estiver utilizando uma distribuição Red Hat, por exemplo. A gente vai ver como fazer isso nos próximos passos. Mas olha a quantidade de possibilidades que você tem sabendo utilizar o fact corretamente. Mas para você pegar o valor do fact, é justamente utilizando aqui o template, sabendo o campo correto. Ok? E, putz, nesse caso aqui, a gente está pegando uma informação aqui do fact. Mas a gente já fez algumas execuções de playbook que eu não pego nada. E esse período aqui do getInFacts ele toma um tempo.

**[06:22]** Ele demora ali para executar, coletar essas informações. E quando eu estou trabalhando com infraestrutura como código, quando eu estou trabalhando com gerenciamento de configuração, otimização de tempo é importante. Então, putz, e se eu, quando não estiver utilizando o GetInfects, eu, putz, desabilitar esse cara não quero nunca esse cara aqui porque eu não vou trabalhar com nenhuma informação eu posso fazer isso claro que eu posso eu posso ver aqui né tirar que vou botar uma mensagem é o horário não botar uma mensagem qualquer aqui oi fabrício certo e vamos ver o resultado vou comentar esse carinho aqui na e pra tirar desabilitar esse cara eu posso colocar aqui no meu playbook no meu play na verdade o getter facts como falso eu não quero pegar as informações dos facts. Eu não quero pegar as variáveis e os valores das minhas máquinas gerenciadas pelo Ansible.

**[07:28]** E dessa forma, eu ganho velocidade. Então, executo aqui. Vamos lá. Olha a velocidade. Olha o tempo que ele levou agora. Rapidinho. Porque aí não precisa coletar as informações. Certo? Então, fica muito mais rápido, fica muito mais otimizado quando você desabilita o GetEffects, quando você não vai utilizar. Mas, tem um problema, você tem que tomar cuidado, porque se você utilizar como nós estamos fazendo aqui, esse cara vai dar erro. Olha lá, ele dá erro, porque ele não pegou as informações. Então, se você está utilizando as informações do GetEffect, deixa esse cara habilitado.

**[08:15]** Se não, você pode... Opa, fiz besteira. Você pode desabilitar para você otimizar tempo. Olha o tempo que ele leva para pegar todas as informações ali das máquinas e aí sim executar. Então, cara, o Getter Factory te ajuda a otimizar a execução dos seus playbooks, mas se você não estiver utilizando, não precisa deles, desabilita, está tudo certo. Aqui embaixo na plataforma, eu vou colocar um link com todos os principais campos da documentação do Ansible, então dá uma conferida, vale a pena você dar uma olhada, mas caso você tenha alguma dúvida, não sabe exatamente qual você vai utilizar, executa o Ansible Adhoc e você vai ver qual é o parâmetro e qual é o valor, beleza?

---

← [Consultando facts com Ansible ad hoc](../m11-ansible-facts/dp13-m11-a02-consultando-facts-com-ansible-ad-hoc.md) · [Introdução](../m12-ansible-templates/dp13-m12-a01-introducao.md) →
