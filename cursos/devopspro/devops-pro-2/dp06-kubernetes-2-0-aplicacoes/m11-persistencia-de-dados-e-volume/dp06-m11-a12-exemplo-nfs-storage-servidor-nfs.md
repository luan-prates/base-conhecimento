---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Persistência de Dados e Volume"
aula: 12
titulo: "Exemplo - NFS Storage - Servidor NFS"
duracao: "07:39"
status: transcrita
conteudo_id: 767
video_id: "e885d3ca-37f5-444e-8e30-a1082ad3cbd3"
temas: []
---

# Exemplo - NFS Storage - Servidor NFS

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Persistência de Dados e Volume](dp06-m11-persistencia-de-dados-e-volume.md)

← [Exemplo - NFS Storage - Introdução](../m11-persistencia-de-dados-e-volume/dp06-m11-a11-exemplo-nfs-storage-introducao.md) · [Exemplo - NFS Storage - Deploy com Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a13-exemplo-nfs-storage-deploy-com-volume.md) →

## Conteúdo

Primeiro eu devo instalar o NFS kernel server

```text
sudo apt update && \
sudo apt install nfs-kernel-server --yes
```

Crio o diretório que quero compartilhar

```text
sudo mkdir -p /mnt/nfs_shared
sudo chown -R nobody:nogroup /mnt/nfs_shared/
sudo chmod 777 /mnt/nfs_shared/
```

Compartilhamento do diretório

Agora eu mapeio os diretório que vou utilizar

```text
sudo vim /etc/exports
```

/mnt/nfs_shared *(rw,sync,no_subtree_check,no_root_squash,insecure)

- /mnt/nfs_shared: Caminho no servidor NFS que está sendo compartilhado. Representa a localização dos arquivos e diretórios disponíveis para os clientes NFS.
 - * : Indica que qualquer cliente pode montar este compartilhamento, representando todos os endereços IP. Para maior segurança, pode ser substituído por endereços IP específicos ou faixas de IP.
 - rw: Permissão de leitura e escrita para os clientes NFS, permitindo que modifiquem os arquivos no compartilhamento.
 - sync: As modificações nos arquivos são escritas no disco antes que as operações sejam consideradas concluídas, aumentando a integridade dos dados.
 - no_subtree_check: Desativa a verificação de sub-árvores para melhorar o desempenho do NFS, embora deva ser usada com cautela.
 - no_root_squash: Desativa a transformação de solicitações do usuário root em solicitações não privilegiadas, aumentando o risco de segurança mas permitindo que o root nos clientes NFS tenha os mesmos privilégios que o root no servidor.
 - insecure: Permite conexões de clientes NFS usando portas acima de 1024, necessário em alguns ambientes ou configurações de firewall.

Reinicio o serviço

```text
sudo exportfs -a
sudo systemctl restart nfs-kernel-server
```

## Transcrição

**[00:00]** Então vamos lá, vamos fazer aqui a criação do NFS Server. Aqui eu vou trabalhar com a Digital Ocean, porque eu preciso ter o Cluster Kubernetes, preciso ter o servidor NFS, eu vou criar tudo isso em um ambiente de cloud. Você pode rodar na sua infraestrutura local, você pode rodar com máquina virtual sem problema nenhum. Aqui no caso eu vou montar nesse ambiente de cloud recomendo que você faça também. Ah, pô Fabrício, eu quero fazer na AWS, no Azure, você pode fazer também, só vai mudar em relação ao tipo de serviço aqui que vai ser criado e como criar os servidores ou melhor, o servidor. É importante só que eles estejam na mesma rede, beleza? Então aqui eu já criei, tá tudo na mesma rede, tudo certo, e eu vou fazer aqui o acesso ao NFS para criar, ou melhor, ao servidor NFS que eu criei aqui, para poder habilitar o NFS Server, para poder compartilhar os arquivos.

**[01:07]** compartilhar os arquivos então agora acabei pulando aqui eu vou pegar o ip público desse cara e vou acessar aqui via ssh nessa máquina vou botar aqui o usuário root certo e vou fazer aqui o acesso certo beleza colocar aqui a minha senha e agora beleza acessei aqui é o meu o meu servidor é agora que eu vou fazer aqui eu vou executar os comandos pra instalar o nfs no kernel do linux certo? Não precisa se preocupar aqui com os comandos, tá? Que eu vou digitar aqui, porque eu vou colocar um guia passo a passo de como criar esse servidor NFS aí embaixo.

**[01:55]** Vai estar aí embaixo na plataforma uma página do Notion com todos esses comandos aqui de criação, tá? Então não precisa se preocupar aqui com que eu tô digitando copiar e colar nada disso é aqui basicamente eu tô executando um apt update depois eu tô instalando aqui um módulo do kernel para trabalhar com nfs serve executo ele vai fazer aqui a instalação para mim certo e aí beleza e, beleza, ele vai fazer aqui todo o passo a passo. Deixa eu ir terminar. Vamos lá. Deixa eu ir terminar aqui. Vai lá, meu filho. Está rapidinho. Ok. Foi.

**[02:41]** Agora, o que eu vou fazer? Eu vou criar um diretório pra eu poder compartilhar externamente então eu já vou ver aqui é no caso eu já estou como root então não precisa usar o sudo vou criar aqui um mkdir barra mnt barra nfs underscore shared certo? vou compartilhar aqui esse diretório e depois eu vou mudar o proprietário desse diretório vou deixar esse diretório como proprietário de ninguém ninguém é proprietário desse diretório então eu vou fazer aqui o comando chown para mudar o proprietário certo? do diretório vou botar ele aqui recursivo e eu vou usar aqui como nobody e também o no group ou seja nem esse diretório aqui não pertence a nenhum usuário e nenhum grupo na então beleza nobody no group e aí eu vou botar aqui o diretório mnt, nfs shared, executo ok, e eu vou botar aqui também, sem o sudo o ch mod certo, também aqui, recursivo opa vou botar aqui 777 menos r barra mnt e nfs shared certo é aqui no caso eu dei full access para qualquer pessoa que queira acessar esse diretório é claro no ambiente de produção você não vai fazer isso certo aqui a idéia é ser did, é mostrar para você como trabalhar com o

**[04:27]** NFS de uma forma didática. Produção, é lógico que você vai fazer restrições em relação ao usuário que vai poder acessar aqui, certo? Legal, então eu criei o diretório, instalei o NFS, agora eu preciso configurar esse cara. Para isso, eu vou abrir aqui o Vim, que é o editor de texto que eu tenho aqui no Linux, baseado em terminal, e eu vou editar o arquivo etc.export, ou melhor, vou criar esse arquivo. Certo? Ou melhor, vou editar aqui o arquivo, ele já está criado. No caso aqui, eu vou botar o insert certo e aqui eu vou colocar as definições de compartilhamento desse diretório que eu acabei de criar de novo vou pegar aqui a linha de código que eu tenho aqui e vou colocar aqui para já deixar definido o que que eu fiz aqui na esse primeiro cara aqui é o diretório que eu quero compartilhar no meu NFS server esse asterisco ele representa o IP que pode acessar esse meu diretório, no caso aqui eu coloquei que qualquer IP pode acessar esse diretório, de novo no ambiente de produção você provavelmente vai colocar o IP ou os hosts dos seus worker nodes.

**[05:47]** Ou então você vai fazer uma restrição ali em relação ao CIDER block, enfim. Você vai adicionar aqui alguns elementos de segurança. Aqui eu botei permissão de leitura escrita. Eu especifiquei que as alterações vão ser escritas aqui em disco. Isso é importante para eu manter a integridade dos dados, principalmente quando eu tenho várias instâncias acessando o mesmo diretório. Eu botei aqui que eu desativo a verificação da sub-árvore de diretórios para melhorar o desempenho. Eu desativei aqui a transformação do usuário root, a solicitação de uso do root, e eu botei aqui acesso inseguro.

**[06:32]** De novo, isso aqui é um ambiente didático, um ambiente de produção, você vai ter um reforço maior aqui em relação à segurança. Vou salvar aqui essa alteração vou dar um clear e agora eu vou reiniciar aqui o meu serviço do nfs então eu vou executar aqui o export fs-a e vou reiniciar aqui o serviço com o systemctl restart nfs-kernel-server. De novo, vai ter um material complementar aí.

**[07:20]** O link vai estar aí embaixo com esse passo a passo de configuração do NFS Server, certo? Bom, mas feito isso aqui, eu já posso trabalhar com o NFS Server acessando lá pelo Cluster Kubernetes.

---

← [Exemplo - NFS Storage - Introdução](../m11-persistencia-de-dados-e-volume/dp06-m11-a11-exemplo-nfs-storage-introducao.md) · [Exemplo - NFS Storage - Deploy com Volume](../m11-persistencia-de-dados-e-volume/dp06-m11-a13-exemplo-nfs-storage-deploy-com-volume.md) →
