---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Variáveis no Playbook"
aula: 2
titulo: "Variáveis no Playbook"
duracao: "06:02"
status: transcrita
conteudo_id: 328
video_id: "6aade798-341e-4416-939b-6e527da42548"
temas: []
---

# Variáveis no Playbook

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Variáveis no Playbook](dp13-m09-variaveis-no-playbook.md)

← [Introdução](../m09-variaveis-no-playbook/dp13-m09-a01-introducao.md) · [Variáveis em arquivos e declarado no Playbook](../m09-variaveis-no-playbook/dp13-m09-a03-variaveis-em-arquivos-e-declarado-no-playbook.md) →

## Transcrição

**[00:00]** Bom, então agora vamos começar aqui pela primeira forma, que é utilizando variáveis, declarando elas direto no playbook, no arquivo YAML do playbook. Como eu disse, ela é a forma mais simples de você centralizar uma variável que vai ser utilizada ali em vários lugares diferentes do seu playbook. Eu tenho aqui o meu terminal já aberto e eu vou abrir o VS Code. Onde eu tenho aqui já o meu código inicial, que eu vou colocar aí embaixo na plataforma, para você não ter que digitar nada. Mas é um código aqui bem simples. Deixa eu colocar aqui o arquivo, o playbook. Se eu estou criando um play, que vai ser exibindo o exemplo, eu só quero exibir o valor da variável, uma mensagem, eu vou executar aqui localhost.

**[00:51]** Não faz sentido eu criar aqui uma máquina virtual para poder executar esse playbook, porque a ideia aqui é realmente te mostrar a variável. A gente vai ver mais para frente como utilizar variáveis no ambiente real utilizando máquinas virtuais mas aqui eu quero que você pegue a ideia do uso de variáveis e eu só tenho aqui uma teste onde eu utilizo o módulo de debug onde eu simplesmente vou mostrar aqui essa mensagem fala aí fulano beleza tão simples quanto isso simples assim eu vou voltar aqui para o meu terminal e vou executar esse cara botar aqui ó comando em esse bol Play Book não vou passar aqui nenhum arquivo host né nenhum arquivo de inventário porque eu vou executar localhost então passa aqui o Play Book e executo. Tão simples quanto isso.

**[01:46]** Ele vai dizer aqui que eu não passei nenhum arquivo de host, meus hosts estão vazios. E só localhost está disponível, eu vou utilizar mesmo o localhost, está tudo certo. E aqui embaixo tem a execução dele aqui, onde eu tenho justamente aqui ele exibibindo a mensagem fala aí fulano beleza certo essa forma como eu disse é uma forma em que está tudo estático na vou colocar aqui por exemplo eu quero mudar o fulano e botar a fabrício não tem que vir aqui e botar Fabrício, salvar o arquivo e vir aqui e executar. Novamente aí vai lá, pô beleza, fala aí Fabrício, beleza. Então eu quero mudar isso aqui, eu quero utilizar variáveis e para declarar a variável no meu arquivo playbook, direto no meu play, eu vou vir na estrutura aqui do meu play e vou adicionar aqui o vars.

**[02:52]** Eu vou declarar, olha, eu vou utilizar variáveis. E aqui eu coloco, ó, nome Fabrício. Como eu trabalho com uma estrutura em emul no Ansible, eu posso criar aqui a estrutura que eu quiser. Eu posso criar uma lista, eu posso criar dicionário, eu posso criar objetos complexos. Qualquer tipo de variável eu posso utilizar com o Ansible. A gente vai ver mais aqui, criando vários tipos diferentes nos nossos exemplos práticos, mas vamos focar aqui nessa estrutura simples, onde eu utilizo só aqui o nome. E para mudar aqui a exibição, utilizando variáveis, eu vou trabalhar com um template igual o Jinia dois do pai tom como eu disse antes não o em sebole é baseado no pai tu então para exibir os dados para trabalhar com variáveis não é isso bom você vai utilizar o template de índia dois inclusive a gente vai ver como trabalhar com template nas próximas aulas mas você vai utilizar a mesma sintaxe do dia dia2 do Python. Então aqui eu vou colocar assim, nome, certo? Aqui igual o nome da variável e ele vai exibir aqui para mim o valor que vai ser, no caso aqui, o Fabrício. Eu executo esse cara de novo e olha lá, fala aí Fabrício beleza você deve estar pensando assim por Fabrício essa essa estrutura não ficou muito melhor nada do que tava sendo feito antes lá que eu tava com fulano e

**[04:35]** tinha que trocar aqui o nome né porque eu tenho que mudar aqui de qualquer forma se eu quiser executar de novo mas pensa nesse cenário aqui. Aqui, no caso, só tem um módulo sendo executado, uma tarefa. Mas pensa nesse cenário aqui, onde eu quero exibir a variável em diversas tasks, em diversos lugares diferentes no meu play. Eu teria que mudar em cada um desses caras o valor ali o parâmetro o nome teria que pegar o fulano copiar e colar e o Fabrício sai colando ali fazendo replay em diversos lugares dessa forma não simplesmente muda aqui eu posso colocar aqui ó o fulano de novo executar e ela vai aparecer uma porrada de fulano, fala ai fulano beleza e por aí vai aqui ó uma porrada eu posso vir aqui também mudar de novo Fabrício vir aqui ó e executar esse cara ele vai aparecer agora Fabrício então essa forma aqui ela acaba que você tem que alterar o arquivo do playbook caso você vá mudar a variável mas se você tiver utilizando em diversos lugares faz muito sentido você declarar dessa forma porque você queria um ponto único ali de alteração

---

← [Introdução](../m09-variaveis-no-playbook/dp13-m09-a01-introducao.md) · [Variáveis em arquivos e declarado no Playbook](../m09-variaveis-no-playbook/dp13-m09-a03-variaveis-em-arquivos-e-declarado-no-playbook.md) →
