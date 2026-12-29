---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Variáveis no Playbook"
aula: 5
titulo: "Linha de comando referenciando arquivos"
duracao: "01:25"
status: transcrita
conteudo_id: 331
video_id: "120f9e24-1c30-44b3-9ab9-3d8b14ca93ef"
temas: []
---

# Linha de comando referenciando arquivos

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Variáveis no Playbook](dp13-m09-variaveis-no-playbook.md)

← [Variáveis com linha de comando](../m09-variaveis-no-playbook/dp13-m09-a04-variaveis-com-linha-de-comando.md) · [Variáveis no inventário](../m09-variaveis-no-playbook/dp13-m09-a06-variaveis-no-inventario.md) →

## Transcrição

**[00:00]** E eu posso também fazer a mesma coisa com linha de comando, só que passando ali o arquivo de variável. Para isso, eu vou limpar aqui. E eu já tenho o arquivo aqui, no caso, o vars.yaml. E eu vou fazer aqui o comando da mesma forma. Ansible playbook. Passando aqui o meu playbook. Botando o extra vars, certo? Só que agora eu vou colocar aqui o vars.yaml, porque é o arquivo, só que tem um detalhe muito importante quando você vai especificar o arquivo. Você tem que colocar aqui no início o arroba, porque dessa forma ele identifica que você tá apontando para um arquivo seu executar ele vai pegar aqui ó e vai executar com fulano né que é o mesmo valor que tá aqui se eu colocar Fabrício ele vai executar agora pegando o parâmetro Fabrício certo então cara se você quiser trabalhar passando com linha de comando, você pode especificar o valor da variável direto utilizando o extravas, colocando o nome do parâmetro igual e o valor, e você pode também utilizar o extravas, só que apontando para o arquivo, utilizando o arroba na frente.

**[01:21]** Dessas duas formas, você consegue trabalhar via linha de comando.

---

← [Variáveis com linha de comando](../m09-variaveis-no-playbook/dp13-m09-a04-variaveis-com-linha-de-comando.md) · [Variáveis no inventário](../m09-variaveis-no-playbook/dp13-m09-a06-variaveis-no-inventario.md) →
