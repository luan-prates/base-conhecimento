---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Ansible Playbook"
aula: 1
titulo: "Introdução"
duracao: "04:07"
status: transcrita
conteudo_id: 323
video_id: "4dfd4850-3d64-405b-ae34-1dc5c72da602"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Ansible Playbook](dp13-m08-ansible-playbook.md)

← [Implementando o Ansible Ad Hoc](../m07-exemplo-pratico/dp13-m07-a01-implementando-o-ansible-ad-hoc.md) · [Playbook na Prática](../m08-ansible-playbook/dp13-m08-a02-playbook-na-pratica.md) →

## Transcrição

**[00:00]** O que é o Ansible Playbook? O Ansible Playbook é uma forma reutilizável de você utilizar o Ansible e executar as rotinas de configuração do seu ambiente. O Ansible Playbook nada mais é do que um conjunto de plays, de execuções que você vai fazer utilizando arquivos emul. Então sempre que você vai trabalhar com o Ansible, você vai trabalhar com arquivo emul declarado com todos os planes que você vai executar. Lembrando que cada plane vai ter um conjunto de tarefas que vão ser executadas e essas tarefas vão ter ou comandos ou módulos de execução. Como a gente fez com o Ansible AdHop, só que dessa vez, ao invés de executar cada comando do Ansible AdHop, eu vou pegar esse comando, vou transformar em uma tarefa no meu Play e vou colocar isso dentro de um Playbook.

**[00:59]** E eu posso ter muito mais Plays dentro de um Playbook, posso ter vários ali. A gente vai ver isso na prática como fazer. E onde é que você vai utilizar o playbook? O playbook você vai utilizar sempre que você quiser fazer ali configurações complexas nas suas máquinas, nos seus elementos de infraestrutura. nos seus elementos de infraestrutura. Então, o Asimile Edge Rock você vai utilizar para algo pontual. Quer botar uma máquina, instalar um pacote pontual, desligar algumas máquinas ali num processo de feriado, alguma coisa assim. Mas o Playbook você vai utilizar no seu dia a dia, porque sempre que você quer utilizar a infraestrutura como um código, sempre que você quer aplicar configurações na sua infraestrutura, você quer algo reutilizável, replicável, distribuível e também gerenciável, porque quando você está trabalhando ali com o playbook, com o arquivo em erro, você pode pegar esse seu playbook, colocar em repositório Git e gerenciar a evolução desse arquivo, a evolução dessa configuração e também trabalhar coletivamente, porque você consegue centralizar todo o repositório e as pessoas da sua equipe conseguem trabalhar nesse projeto de configuração também, certo? Então, se você vai trabalhar com o gerenciamento de configuração da sua infraestrutura, opte sempre pelo playbook e não pelo Ansible AdHop, pelo comando único, certo?

**[02:35]** Então, vamos entender agora o seguinte, qual é a estrutura de um playbook? Eu já adiantei aqui um pouquinho sobre os elementos do playbook e para você construir você vai utilizar arquivos YAML como eu disse antes. O arquivo YAML ele é a base para você trabalhar com o Ansible. Sempre que você for trabalhar com o Ansible você vai utilizar arquivo YAML. Isso te dá facilidade porque eu não tenho que trabalhar com nenhuma outra linguagem e a estrutura de um playbook é a seguinte você começa lógico declarando ali um Play certo você vai criar ali no um Play que vai ser um conjunto de tarefas nesse Play você vai inserir os roxos que são as máquinas que vão ser aplicadas aquela configuração como a gente fez no Ansible RedRock eu tenho que especificar a máquina ou as máquinas que vão ser aplicadas aquela configuração você vai determinar o remote user que é o usuário que você vai utilizar para autenticar lembra que eu coloquei lá o "-u", no Ansible RedRock então aqui eu vou utilizar o RemoteUser declarado. E além disso eu vou ter o conjunto de tarefas que vão ser feitas naquele Play.

**[03:51]** E é claro, como eu disse antes, o Playbook vai ter um conjunto de Plays. E para executar um Playbook você vai utilizar o comando AnsiblePlaybook. Mas vamos ver isso na prática, gente. Vamos ver como é que funciona na prática a criação de um Play.

---

← [Implementando o Ansible Ad Hoc](../m07-exemplo-pratico/dp13-m07-a01-implementando-o-ansible-ad-hoc.md) · [Playbook na Prática](../m08-ansible-playbook/dp13-m08-a02-playbook-na-pratica.md) →
