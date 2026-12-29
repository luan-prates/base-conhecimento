---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Ansible"
modulo: "Ansible Inventory"
aula: 2
titulo: "Criando o seu Inventário"
duracao: "13:40"
status: transcrita
conteudo_id: 315
video_id: "14fbabbb-9704-4834-85ab-d780b28e4b95"
temas: []
---

# Criando o seu Inventário

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Ansible](../dp13-ansible.md) › [Ansible Inventory](dp13-m04-ansible-inventory.md)

← [Introdução](../m04-ansible-inventory/dp13-m04-a01-introducao.md) · [Introdução](../m05-ansible-module/dp13-m05-a01-introducao.md) →

## Transcrição

**[00:00]** eu vou fazer o seguinte, primeiro eu vou aumentar esse número de máquinas aqui eu vou primeiro vir aqui em droplets e vou criar mais algumas máquinas, vou criar mais duas deixa eu pegar aqui minha máquina baratinha está aqui VM, vou botar aqui o 03, 04 e vou criar aqui os meus outros dois droplets, beleza, criei mais dois e agora a gente vai criar o arquivo utilizando o formato ini, eu vou vir aqui, code, vou criar o arquivo host, certo? E simples, paradinha simples, vou pegar aqui o meu ip e vou colocar linha a linha copio esse cara copio aqui o 3 copia aqui o 4 e por aí vai certo dessa forma aqui e agora a gente vai fazer o seguinte primeiro eu vou executar aqui o comando para listar os meus hosts eu vou utilizar o comando ansible all porque eu estou utilizando todas as máquinas do inventário e agora aqui no "-v", eu não vou passar mais a lista via string, eu vou passar passando aqui o nome do arquivo que é o arquivo host e agora eu vou fazer o seguinte eu vou colocar o list host Dessa forma, eu vejo quais hosts vão ser utilizados, que aí no caso são 4.

**[01:50]** E agora eu venho aqui, "-m", ping, e vamos ver a coisa acontecendo. Perfeito, ele executou aqui no primeiro, no segundo, no terceiro e no quarto. Mas agora eu vou fazer o seguinte, eu vou agrupar esse cara. Eu vou vir aqui e vou botar aqui o grupo ping. Essas duas máquinas aqui, elas não estão agrupadas. Essas duas aqui estão no grupo ping. Agora o que eu vou fazer? Eu vou executar o mesmo comandoando só que agora ao invés de passar all aqui todas as máquinas eu vou colocar as máquinas do grupo ping. Executo. Bom, olha lá, legal. Ele me mostrou agora duas máquinas apenas. Por quê? Porque eu executei o grupo ping. Agora, se eu vir aqui e botar all, ele vai me mostrar os quatro.

**[02:51]** Então, dependendo do grupo que eu coloco aqui, que eu defino aqui, ele vai lá e vai executar. Eu posso, inclusive, colocar localhost. Ele vai fazer a minha máquina local. Então, já viu que pode utilizar grupos definidos, all para todas as máquinas e o localhost, caso eu queira utilizar só na minha máquina local. E agora, a gente vai ver um outro recurso legal que a gente pode colocar nos inventários, que é justamente a configuração dos hosts, as configurações de acesso aos hosts. Vamos fazer o seguinte aqui, eu vou tirar aqui essas duas definições que eu fiz antes, onde eu defini o usuário que vai ser utilizado para acessar a máquina e a chave privada que vai ser utilizada, a chave ssh. Eu vou tirar daqui e vou replicar isso, na verdade, aqui no host.

**[03:49]** Aqui eu vou utilizar o ansible underscore ssh underscore private key underscore file. E aí eu vou definir aqui aonde vai estar a minha chave eu fiz aqui a beleza barra aula e aqui eu vou fazer a mesma coisa botar em todas aqui as máquinas é importante o seguinte você pode utilizar e o IP para definir aqui o seu rosto você pode colocar o nome do seu rosto pode colocar o domínio sem problema nenhum tá aqui no caso a gente vai trabalhar com o IP porque eu tô trabalhando com IP mesmo tá mas eu poderia por exemplo aqui, utilizar o .nip.io, que é o serviço para criação dinâmica de domínio utilizando aqui o IP, que vai funcionar da mesma forma, vai funcionar aqui tranquilamente. Deixa eu colocar aqui inclusive, vou deixar assim por enquanto, depois eu altero e eu posso colocar aqui também o AnsibleUser, que vai ser o meu usuário que estava definido lá no AnsibleConfig agora vai ficar definido aqui direto colocar assim, beleza, vol. Agora, executo esse cara.

**[05:26]** Olha lá, ó. Funcionou. Olha lá. Foi de boa. Certo? Vou até tirar esse carinha. Vou agrupar esse cara aqui todo no ping. Aqui tudo também no ping. ele vai funcionar também. Eu posso também fazer uma outra coisa que é bem legal, eu posso criar subgrupos, ou o que a gente chama de children groups. Vamos lá, posso colocar assim, ping pong. E aí, eu posso colocar aqui um outro grupo, ping pong, que vai ser aqui o pai desses outros dois.

**[06:24]** Aí eu boto ping.children. O que vai acontecer? Eu vou criar o grupo ping, o grupo pong, e aqui o ping pong, que é pai, na verdade, que tem ali, possui esses outros dois grupos. Certo? E aí, eu venho aqui. Se eu executar o ping, vamos ver o que vai acontecer, olha lá, foram os dois que estão aqui no ping, certo, está aqui o ping, vamos só verificar o ip, 6.188, 1.16, aqui ó, 188, 16 Se eu botar aqui o Pong Ele vai mudar também Olha lá Agora, 9952 2, 182 9952 2, 182 E agora, eu posso vir aqui Ao invés de botar lá o All eu posso botar ping, pong, executo, e me mostra os quatro e beleza coloquei aqui deixa eu tirar esse cara não vai utilizar mais vamos utilizar o pong também só que ficou o seguinte essa forma aqui de configuração ficou esquisita.

**[07:46]** Você tem que pegar todas as configurações e replicar um a um, mas esse cara aqui são iguais. Não faz muito sentido. Eu posso também criar um grupo de configuração. Posso botar aqui ping vars e definir esses caras aqui nesse grupo o usuário também deleto aqui executo novamente ping pong não vai funcionar, ele não acha, eu posso botar aqui, ping, ele vai mostrar aqui para mim, certo? Funcionou de boa, beleza? Mas, ok, eu utilizei aqui a configuração utilizando o ini, funcionou de boa, mas agora eu vou fazer o seguinte.

**[08:48]** Eu vou criar essa mesma configuração utilizando o padrão yaml. Eu vou criar aqui um arquivo hosts.yaml. E agora eu vou pegar aqui a configuração e replicar agora como em emul, pegar aqui o host pegar aqui as minhas duas IPs ali, vou botar aqui meu outro ip, certo? vou botar aqui vars, definir aqui as minhas variáveis, copiar aqui para não fazer caquinha também o vars e agora eu executo ao invés do host no host.yml

**[10:31]** vsh com o node resolve qual que ele? Não consigo pegar aqui. O 2.182. Cadê o 2.182? Ué, o que houve aqui com o 2.182? O que aconteceu? Isso é um erro só nesse carinha. O que aconteceu aqui? Aqui ele está tentando acessar com Fabrício Verones. Ué, ah rapaz. faz certo que dá certo, né? Puts, faz certo que dá certo, né? O Pia e Cola, né? Dá nisso.

**[11:22]** Vamos lá. o que aconteceu? padrão em YAML, né Fabrício? esse padrão aqui, YAML, ele não é muito comum de usar, tá? então, por isso que tambémaba que eu às vezes esqueço De colocar por conta disso também Ele realmente não é muito utilizado Aqui, foi Executou Beleza, faz certo, dá certo Então preste atenção Se você estiver principalmente copiando Tem que colocar dois pontos Dois pontos aqui na variável E aqui No ping Posso colocar o all também e vai funcionar aqui de boa certo? beleza? todos eles show de bola. Um outro ponto também que é bem interessante que eu posso fazer é o seguinte eu vou fazer o seguinte eu vou deixar aqui só esses dois primeiros e aqui cadê deixar aqui 188 aqui eu vou tirar 188 aqui eu vou tirar 188 beleza e aí eu posso fazer o seguinte eu posso criar um diretório arquivos colocar aqui o host o host yaml beleza e fazer isso aqui ó, faz certo dá certo, em vez de passar um nome de um arquivo

**[13:14]** posso passar um diretório, aí ele vai dentro desse diretório procurar todos os arquivos que estão ali dentro e vai utilizar como host. Então você pode ter mais de um arquivo definindo todos os seus hosts. Olha lá, foi. Posso colocar aqui, ping, ele vai lá e aplica numa boa. Olha lá, separou aqui os dois.

---

← [Introdução](../m04-ansible-inventory/dp13-m04-a01-introducao.md) · [Introdução](../m05-ansible-module/dp13-m05-a01-introducao.md) →
