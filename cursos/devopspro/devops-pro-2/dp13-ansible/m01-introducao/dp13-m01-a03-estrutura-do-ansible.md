---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Introdução"
aula: 3
titulo: "Estrutura do Ansible"
duracao: "05:54"
status: transcrita
conteudo_id: 310
video_id: "cd19851d-2a7e-4d53-89d4-b510f5672843"
temas: []
---

# Estrutura do Ansible

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Introdução](dp13-m01-introducao.md)

← [Ansible e seus concorrentes](../m01-introducao/dp13-m01-a02-ansible-e-seus-concorrentes.md) · [Introdução](../m02-ansible-ad-hoc/dp13-m02-a01-introducao.md) →

## Transcrição

**[00:00]** Então vamos lá. Agora eu quero falar com você sobre esses elementos que formam o Ansible e o papel de cada um deles. O primeiro, deixa eu até voltar aqui no dashboard, é o Control Node. Deixa eu voltar aqui para aquele desenho. O primeiro deles é o Control Node. O Control Node é a nossa máquina controladora. É a máquina que você vai estar utilizando, ou você vai estar utilizando um agente de build, você vai estar utilizando alguma instância que vai aplicar, que vai ser a origem da configuração das outras máquinas, que vai gerenciar as configurações da outra máquina. É nessa máquina aqui, é no Control node, que você vai ter que ter o Ansible instalado. Então para você trabalhar com Ansible, você só vai precisar ter o Ansible instalado no control node. Um ponto muito importante é o seguinte, o Windows não pode ser um control node. Você não vai instalar o Ansible em uma máquina Windows para ser um control node. Ela pode até ter as configurações aplicadas pelo Ansible.

**[01:09]** Você consegue configurar a sua máquina Windows utilizando o Ansible. Mas a máquina que vai fazer a origem da configuração, que vai pegar o código, executar o Ansible para aplicar isso acessando via SSH, não pode ser uma máquina Windows. Hoje, quando a gente fala em ambientes Windows, isso não é um problema, porque nós temos aí o WSL, que é a tecnologia onde você consegue rodar uma distribuição Linux dentro do Windows, utilizando esse recurso WSL, ou caso você não tenha o WSL por algum motivo, você pode rodar também com o container Docker sem problema nenhum. Mas, quando a gente vai rodar Docker dentro do Windows, você tem que ter o Docker Desktop, ou tem que ter uma distribuição Linux rodando na sua máquina, então você inevitavelmente vai ter que ter o WSL.

**[02:01]** Então, você já pode instalar diretamente, ou pode utilizar o container Docker sem problema nenhum. Ok? Mas o Windows, puro PowerShell, você não vai conseguir aplicar o Ansible como control node. E aí, nós temos também aqui, nós temos o Managed Node. O que é o Managed Node? É o nó gerenciado. São as máquinas que vão sofrer aqui as alterações que o Ansible vai aplicar. São os nós, são as máquinas, são as instâncias que você vai gerenciar, que você vai aplicar a configuração. Então, o Control Node, poderia ter botado aqui uma outra cor, o Control Node é o que vai aplicar a configuração utilizando o Ansible e os managed nodes são os que vão receber as configurações.

**[02:56]** Então, normalmente você tem um control node, que vai ser a máquina que vai aplicar a configuração e você tem vários managed nodes. Um outro elemento também muito importante no Ansible é o inventário. Vai ser a máquina que vai aplicar a configuração e você tem vários Managed Nodes. Um outro elemento também muito importante no Ansible é o inventário. O inventário é um arquivo onde você vai definir a lista de máquinas, a lista de instâncias, a lista de Managed Nodes que você vai utilizar para aplicar aquela configuração. E o legal é que no inventário você consegue também não só definir quais são as máquinas que você vai utilizar, os hosts que você vai utilizar, mas você consegue também agrupar, você consegue criar ali grupos para aplicar configurações diferentes. A gente vai ver isso mais na frente bastante, eu acho, mas o inventário serve para isso, para você definir quais máquinas vão ser utilizadas ali, quais são as configurações, o agrupamento, tudo isso vai estar ali no arquivo de inventário.

**[03:54]** Nós temos também o módulo. O módulo é um bloco de código, mas calma que você não vai ter que programar nada, esses módulos já são criados. Você pode criar módulos também, mas aqui a gente vai só utilizar realmente módulos já existentes. E esse módulo é um bloco de código que executa alguma ação, que executa alguma instrução ou um comando. Você pode executar um comando no seu terminal, seu terminal, você pode utilizar um módulo de instalação de algum pacote no seu ambiente, você pode utilizar um módulo que vai fazer o reboot da máquina. Tem uma porrada de módulos diferentes, a gente vai ver isso mais na frente. Nós temos também o conceito de task, que nada mais é do que a definição de um módulo para executar uma ação. Então, eu posso fazer uma task que vai instalar o Nginx no nosso ambiente. Eu posso ter ali uma task que vai criar ali um usuário na minha máquina.

**[05:00]** Eu posso ter ali tasks diferentes para fazer várias ações diferentes. Eu tenho o Play, que vai ser o conjunto de várias tasks para executar um objetivo. Por exemplo, instalar o Nginx e subir uma página web. Isso pode ser um Play. Vai ter um conjunto de tasks ali, onde eu vou ter o resultado final, que é o Nginx instalado e a página ali no ar. Então, o Play vai ter esse conjunto de instruções, numa ordem bem definida, com usuário definido, com todo o setup para executar as instruções. E eu tenho também o Playbook, que é um conjunto de um ou mais plays. Então, eu vou ter um arquivo Playbook, um conjunto de um ou mais plays. Então eu vou ter um arquivo playbook que pode ter um ou mais plays.

**[05:49]** Todos eles utilizando o padrão YAML de definição, certo?

---

← [Ansible e seus concorrentes](../m01-introducao/dp13-m01-a02-ansible-e-seus-concorrentes.md) · [Introdução](../m02-ansible-ad-hoc/dp13-m02-a01-introducao.md) →
