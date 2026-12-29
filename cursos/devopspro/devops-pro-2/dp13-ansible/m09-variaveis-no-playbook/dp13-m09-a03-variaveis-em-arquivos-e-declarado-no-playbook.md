---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Variáveis no Playbook"
aula: 3
titulo: "Variáveis em arquivos e declarado no Playbook"
duracao: "02:31"
status: transcrita
conteudo_id: 329
video_id: "45b6e940-f728-4e55-ad9c-209a071e7d9d"
temas: []
---

# Variáveis em arquivos e declarado no Playbook

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Variáveis no Playbook](dp13-m09-variaveis-no-playbook.md)

← [Variáveis no Playbook](../m09-variaveis-no-playbook/dp13-m09-a02-variaveis-no-playbook.md) · [Variáveis com linha de comando](../m09-variaveis-no-playbook/dp13-m09-a04-variaveis-com-linha-de-comando.md) →

## Transcrição

**[00:00]** Bom, então agora a gente vai trabalhar com uma outra forma de especificar as variáveis. Eu vou trabalhar com arquivos separados do playbook. Eu vou ter um arquivo, ou posso ter mais de um arquivo, onde eu vou colocar todas as variáveis que eu vou utilizar dentro do meu playbook. E no playbook eu vou apontar os arquivos que vão ser utilizados, e na hora de executar ele vai pegar as variáveis do arquivo e vai colocar no meu playbook então eu vou manter aqui esse tamanho esses vários registros e vou fazer o seguinte vou tirar esse cara daqui deixa eu recortar ele aqui e eu vou criar um arquivo vars.yaml você pode colocar qualquer nome nesse arquivo vars.yaml você pode colocar qualquer nome nesse arquivo e lembrando que eu estou utilizando estrutura yaml você pode utilizar aqui é lista dicionário tipos complexos sem problema nenhum e no caso aqui eu vou deixar dessa forma e eu vou colocar aqui ó vars, no caso, underscore files.

**[01:08]** E aí eu aponto para o arquivo que eu vou utilizar, no caso, vars.yaml. Pô, Fabrício, eu tenho vários arquivos com várias variáveis, não tem problema, você vai colocar aqui, arquivo.yaml e por aí vai colocar todos os seus arquivos assim certo bem simples bem fácil então agora eu vou voltar aqui para o meu terminal e eu vou executar de novo por Fabrício você não tem que especificar em lugar nenhum aqui da execução do playbook o arquivo não porque já tá tudo referenciado lá no meu playbook então aqui ó dessa forma fala aí Fabrício beleza se eu trocar lá para fulano mesma coisa ele vai executar aqui e vai trocar lá para o fulano replicando aqui em todos então essa forma aqui já é diferente. Você pode apontar para os arquivos no seu playbook, você não vai ter ali muita alteração, porque se você sempre utilizar os arquivos referenciados no playbook, você não vai ter que se preocupar ali em ficar mexendo no playbook, só nos arquivos realmente de variáveis. Então, dessa forma aqui, você já consegue ter um reaproveitamento maior e mexer menos no seu arquivo de playbook.

---

← [Variáveis no Playbook](../m09-variaveis-no-playbook/dp13-m09-a02-variaveis-no-playbook.md) · [Variáveis com linha de comando](../m09-variaveis-no-playbook/dp13-m09-a04-variaveis-com-linha-de-comando.md) →
