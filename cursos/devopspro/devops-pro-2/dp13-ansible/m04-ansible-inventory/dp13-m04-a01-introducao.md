---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Ansible Inventory"
aula: 1
titulo: "Introdução"
duracao: "01:45"
status: transcrita
conteudo_id: 314
video_id: "075c43e8-6ff3-4629-932c-c1a5eed20c8e"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Ansible Inventory](dp13-m04-ansible-inventory.md)

← [Como configurar o Ansible](../m03-ansible-config/dp13-m03-a01-como-configurar-o-ansible.md) · [Criando o seu Inventário](../m04-ansible-inventory/dp13-m04-a02-criando-o-seu-inventario.md) →

## Transcrição

**[00:00]** Como eu disse antes, o inventário do Ansible, ele nada mais é do que uma lista das máquinas que você vai utilizar ali no seu projeto de configuração e vai interagir com isso, com o seu Ansible. Mas além disso, você consegue agrupar os seus hosts, você consegue definir ali as suas máquinas que vão ser utilizadas para acessar, você consegue criar grupos de máquinas e você consegue também definir configurações para esses grupos de máquinas. Tudo isso utilizando o arquivo. O arquivo, isso que é importante também você ter em mente, é o seguinte, você pode definir hosts de servidor, você pode definir hosts do seu banco de dados e como é que você vai utilizar o formato de definição de um inventário? O inventário pode seguir o padrão INI ou o padrão YAML. O mais utilizado é o INI, mas o Ansible também funciona. Você pode também criar inventários dinâmicos mas calma que esse cara a gente vai ver mais na frente a gente não vai ver isso agora o diretório padrão onde eu tenho ali os meus inventários é o barra etc barra ansible barra host como a gente viu lá na definição do ansible config você pode alterar isso também mas eu não recomendo que você utilize inventários de forma padrão.

**[01:27]** Normalmente eu coloco por projeto que funciona melhor. Além disso, no comando você pode executar o "-i", para passar o inventário dinamicamente. Então vamos fazer isso agora. Vamos criar agora um arquivo de inventário utilizando as máquinas que a gente tem.

---

← [Como configurar o Ansible](../m03-ansible-config/dp13-m03-a01-como-configurar-o-ansible.md) · [Criando o seu Inventário](../m04-ansible-inventory/dp13-m04-a02-criando-o-seu-inventario.md) →
