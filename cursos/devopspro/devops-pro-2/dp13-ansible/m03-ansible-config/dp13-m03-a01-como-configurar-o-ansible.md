---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Ansible Config"
aula: 1
titulo: "Como configurar o Ansible"
duracao: "09:20"
status: transcrita
conteudo_id: 313
video_id: "a64a87d6-3538-47bf-b379-df1aa2edd4f2"
temas: []
---

# Como configurar o Ansible

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Ansible Config](dp13-m03-ansible-config.md)

← [Executando comandos](../m02-ansible-ad-hoc/dp13-m02-a02-executando-comandos.md) · [Introdução](../m04-ansible-inventory/dp13-m04-a01-introducao.md) →

## Transcrição

**[00:00]** O que é o Ansible Config? O Ansible Config é onde eu configuro um comportamento do Ansible. Você pode definir essas configurações em algumas formas diferentes. Você pode utilizar quatro formas diferentes. Você pode utilizar variáveis de ambiente, onde você vai definir aqui variáveis do tipo... Deixa eu botar aqui. Variáveis Ansible underscore config. Você pode utilizar variáveis no ambiente, a gente vai ver depois. Você pode utilizar o arquivo ansible.cfg no seu diretório local, no diretório que você está utilizando nesse momento. Por exemplo, aqui, eu poderia criar um arquivo opa poderia criar aqui um ansible.cfg fiz de novo apaguei e botei aqui cfg beleza poderia colocar a configuração aqui, ou poderia colocar no .anceble.cfg no meu diretório home, ou utilizar no //etc.anceble.anceble.cfg.

**[01:14]** É importante o seguinte, tá? O que ele achar primeiro, ele vai aplicar. Então, se você colocar aqui um .anceble.cfg,g como está aqui ele já vai aplicar diretamente as configurações ali tá se você tiver utilizando variável de ambiente também se você tiver utilizando o ansible no seu diretório home também vai funcionar da mesma forma só pra gente dar uma olhada vamos só entrar aqui ó em cat barra etc barra Ansible CFG. Aqui, no caso, não tem as configurações iniciais. Não tem configuração nenhuma. Eu poderia utilizar aqui o Ansible Config Init para mostrar as configurações possíveis. Deixa eu até mostrar aqui para você.

**[02:02]** Ansible Config Init. Ele vai mostrar aqui no terminal pra mim, ó, ele vai mostrar aqui as configurações, tem o default, tem aqui uma porrada, certo? Deixa eu fazer aqui melhor, botar aqui no config, no Ansible Config, tá? Que aí fica melhor pra gente ver ver um code aqui ah, beleza deixa eu voltar aqui aqui, ó Ansible CFG aqui são todas as configurações que eu posso fazer aqui no Ansible como você vê, deixa eu até dar um zoom aqui cara, é muita coisa é muita configuração certo? é muita coisa é muita configuração certo é muita coisa que eu posso configurar é eu não vou utilizar esse arquivo assim é cheio mas essa página aqui tem todas as configurações que eu posso utilizar que estão lá naquele arquivo então por exemplo eu vou mostrar pra você também uma configuração que é o Host Key Checking.

**[03:09]** Olha aqui. Esse cara é justamente para você ignorar a verificação do No Host. Eu vou utilizar esse carinha aqui. No meu arquivo, no Ansible CFG, eu defino ele assim, host key checking. Se eu quiser passar como variável de ambiente, eu coloco aqui, Ansible host key checking. Então, é bem legal você verificar aqui na documentação as variáveis que você pode definir de configuração do Ansible, porque você entende qual é o modo de você definir no arquivo de configuração e também nas variáveis de ambiente. Ele diz aqui também o tipo da configuração, o que você vai ter que definir ali como tipo, se é booleano, se é string, enfim, e também o default.

**[04:06]** O default é true, é verdadeiro, ou seja, ele por padrão vai verificar lá o no host. Se eu colocar como falso, aí ele já não vai verificar mais, que é justamente o que eu quero. Mas a gente não vai fazer isso agora não, porque eu quero mostrar aqui outros para você. Eu quero te mostrar o inventory. Deixa eu procurar pela variável de ambiente, que Eu quero mostrar aqui outros para você. Eu quero te mostrar o Inventory. Cadê? Deixa eu procurar pela variável de ambiente, que é melhor. Ah, esse aqui mesmo. Aqui, Default Host List. Esse cara aqui vai mostrar qual é o meu arquivo de inventário padrão. Eu não gosto muito de colocar nenhuma máquina, nenhum post no meu inventário padrão. Não gosto de fazer isso. Porque cada código é um projeto. Não gosto muito de trabalhar dessa forma.

**[04:52]** A gente vai ver daqui a pouquinho sobre inventário. Mas eu não recomendo muito você fazer isso aqui não. Deixa esse cara vazio e altera localmente. Melhor coisa que você faz. Um outro cara importante também, deixa eu pegar ele aqui, dar um Ctrl F para a gente ir direto nele, é o Private Key File. O Private Key File vai definir qual é a chave padrão que eu vou utilizar para acessar as máquinas de VSSH. Por padrão, eu não vou lá no id underscore rsa? Então, é a mesma coisa. Aqui, eu vou definir que eu não vou utilizar o id underscore rsa.

**[05:38]** Eu vou utilizar o aula, por exemplo, para definir no arquivo um private key file. Por exemplo, para definir no arquivo um private key file, para você definir na variável de ambiente, você vai botar o ans bondescore private key file. Certo? Dessa forma, você vai conseguir definir a chave privada padrão para acessar as máquinas do seu inventário. Ok? Bom, um outro que eu quero mostrar também, que a gente vai alterar aqui, é o remote user, que é o usuário que eu quero mostrar também, que a gente vai alterar aqui, é o Remote User, que é o usuário que eu vou utilizar para acesso remoto. Lembra que o padrão é o meu próprio usuário? Então, eu quero utilizar o root como padrão. Então, eu vou alterar esse cara aqui também. Então, agora, eu vou vir aqui e vou alterar esse Ensemble Config.

**[06:24]** Novamente, eu estou colocando aqui no diretório do meu projeto. Você pode colocar lá no seu diretório home, você pode criar lá no global, no etc.ansible.ansibleconfig. Você pode colocar em variável de ambiente, sem problema nenhum. Eu aqui vou colocar definido no projeto, mas aí vai do que você definir. No caso aqui, eu vou botar defaults, que são as configurações padrões. Então aqui eu vou botar como false. Vou botar aqui hostkeychecking, vou botar aqui private key file, que vai ser no caso o root.

**[07:30]** Salvo aqui o meu arquivo de configuração. E agora, deixa eu voltar lá para o meu terminal. Eu posso vir aqui e executar novamente aquele comando, o ping. Mas vamos agora tirar o usuário root que eu já defini, vou tirar aqui o private key e eu vou executar e ver o que vai acontecer. Olha lá, olha lá, foi, aqui listou novamente, mas eu não precisei definir no comando nem o private key e nem o usuário. Por quê? Porque ele pegou aqui do meu arquivo de configuração e agora vamos ver o seguinte a última configuração que eu fiz eu vou tirar aqui o no-host executo, dou um ls na minha pasta SSH, aqui ó, aula, aula-plub, show de bola.

**[08:33]** Consegui aqui executar a remoção, vamos agora fazer o seguinte, executar de novo e ver o que vai acontecer. Olha lá. Beleza. Foi aqui. Terminou aqui o comando. Aqui, ele executou e não pediu ali o Kino Host. Então, agora, a gente já conseguiu ali fazer a configuração do Ansible para ele não fazer ali a verificação do Kino Host, colocar a chave privada padrão que eu vou utilizar e também o usuário e tudo isso utilizando o Ansible config. Agora a gente vai dar mais um passo aqui no uso do Ansible utilizando o Ansible inventory, que é o inventário do Ansible.

---

← [Executando comandos](../m02-ansible-ad-hoc/dp13-m02-a02-executando-comandos.md) · [Introdução](../m04-ansible-inventory/dp13-m04-a01-introducao.md) →
