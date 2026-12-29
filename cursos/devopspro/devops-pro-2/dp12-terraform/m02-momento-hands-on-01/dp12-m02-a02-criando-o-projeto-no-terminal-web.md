---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Momento Hands On 01"
aula: 2
titulo: "Criando o Projeto no Terminal Web"
duracao: "10:29"
status: transcrita
conteudo_id: 241
video_id: "e7d736fd-9a18-469a-bd49-ec18a82b4a83"
temas: []
---

# Criando o Projeto no Terminal Web

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Momento Hands On 01](dp12-m02-momento-hands-on-01.md)

← [Introdução ao Projeto](../m02-momento-hands-on-01/dp12-m02-a01-introducao-ao-projeto.md) · [Iniciando o Projeto com Terrafom](../m02-momento-hands-on-01/dp12-m02-a03-iniciando-o-projeto-com-terrafom.md) →

## Transcrição

**[00:00]** Depois que você fizer o seu cadastro na Digital Ocean, colocar seu cartão de crédito, você vai dar de cara com um board como esse aqui. Aqui você vai criar todos os seus recursos na Digital Ocean. Suas máquinas virtuais, cluster Kubernetes, volume, database. O que você quiser criar, você vai utilizar aqui esse painel. É o painel de interação com o com os serviços da digital o o que eu vou fazer aqui primeiro é criar uma chave SSH eu preciso ter ali o par de chaves para poder acessar depois a minha máquina virtual. Então, eu vou vir aqui, vou abrir aqui o terminal, já estou aqui na pasta ssh.

**[00:46]** No caso, eu vou dar um ls aqui, eu tenho essa chave aqui, o id rsa e o id rsa.pub. Eu não vou utilizar esse, eu vou utilizar um que eu vou criar agora. Então, para isso, eu vou vir aqui ssh keygen menos trsa se você tem dúvida aqui sobre criar esse par de chaves, o que é o ssh lá no modo de Linux eu explico isso, então volta lá, assiste, depois volta aqui certo? então eu vou executar aqui o ssh keygen menos trsa menos b 2048 vou criar aqui uma chave nova executar aqui o SSH QGEN-TRSA-B2048. Vou criar aqui uma chave nova. Ele vai perguntar aqui aonde que eu quero salvar, qual vai ser a chave.

**[01:34]** Eu vou pegar aqui o mesmo caminho e eu vou adicionar aqui o nome, que vai ser aula terra form, certo? Executo aqui. Ele vai pedir senha. Eu posso colocar aqui uma senha vou colocar aqui de 16 só para poder ter aqui a minha senha beleza dom cria agora de um ls tá aqui ó a minha chave é privada e a minha chave pública lembrando que na minha máquina virtual lá tem que ter a chave pública né que é o meu cadeado então eu vou pegar aqui o conteúdo dessa chave aula terraforme ponto pub vou copiar esse conteúdo e vou voltar lá no meu terminal web e fazer aqui a inclusão dessa chave. Eu vou vir aqui em settings, deixa eu dar um zoom aqui para ficar melhor.

**[02:28]** Eu vou vir aqui em settings e aqui em security eu tenho as chaves SSH. Eu vou ad colar aqui e vou colocar aqui. Aula Terraform. Vou adicionar. Beleza. Criei aqui a minha chave. Já adicionei aqui na DigitalOcean. E agora, o Zoom acabou que saiu aqui nas opções, mas é só vir aqui em Manager. Aí aqui, eu vou fazer o seguinte agora, eu vou criar a minha máquina virtual. Vou criar aqui, no caso, o meu Droplet. Depois eu vou criar aqui também o Firewall, mas vou vir aqui primeiro em Droplets.

**[03:17]** No caso, eu posso vir aqui em Create Droplets, ou aqui em cima, em Create, ele vai botar aqui todas as opções. Eu vou vir aqui em Droplets, quase que eu criei um cluster kubernetes mas não tem problema eu vou vir aqui vou escolher a região escolher aqui Nova York qual o data Center tem aqui um dois e três vou escolher aqui o um beleza vou baixar aqui um pouquinho mais eu posso escolher aqui as imagens da minha máquina Se eu vou ser com Fedora, Debian, CentOS, Alma Linux, Rock Linux ou Ubuntu Vou escolher aqui o Ubuntu 20.04 Poderia botar aqui o 2210, 22.4 Vou botar aqui o 22.04, melhor E aqui eu vou escolher o setup de máquina tem esse charles cpu tem cpu dedicada que os valores é lembrando que esse valor aqui é mensal e esse aqui é por hora então faz a conta aí se você subir e derrubar o seu ambiente dá pra você fazer bastante coisa com 100 dólares. Com 200, então, putz, dá pra montar uma startup. Então, aqui, ó, eu vou escolher a minha...

**[04:32]** Aqui vou botar a Shared mesmo. É uma máquina de exemplo. Posso botar aqui a parte de disco, né? Se vai ser um SSD, se vai ser um NVMe, enfim, se vai ser AMD, se vai ser um NVM NVM é enfim é só esse aí me deu só esse Intel no caso vou botar aqui regular mesmo tá SSD não vou exigir muito dessa máquina vou botar aqui ó 2 GB 50 de 50 GB de disco uma CPU só aqui dois telas de transferência, pra mim tá ótimo é exatamente isso que eu quero tá muito bom, e aí eu venho aqui ó, tem aqui a parte de conexão e autenticação, aí eu vou botar, ó, no caso vou utilizar SSH, né, SSH aqui, poderia utilizar password mas eu não vou fazer isso, vou utilizar chave SSH, e aí ele pede pra eu escolher aqui qual chave SSH que eu quero incluir.

**[05:25]** No caso, está aqui a Terraform, que foi a chave que eu criei. Poderia adicionar outra, se tivesse outras chaves poderia incluir também. Ele me mostra aqui o valor, 12 por mês ou 0.018 centes por hora. Aqui tem a parte de métrica, se eu quero, se eu quero habilitar backup, se eu quero botar aqui também um database, eu não quero. Aqui, no caso, vão ser as quantidades, aí ele bota aqui, ó, pra eu botar os nomes, no caso eu quero um só, e aí eu vou botar aqui VM aula terraform. Certo? Botei aqui o nome. Poderia colocar tag se eu quisesse.

**[06:10]** Qual o projeto? Fabrício Veronese. É esse mesmo. E aí eu posso criar aqui o droplet. E aí vai fazer todo o processo de criação da minha máquina. Deixa eu fazer aqui. Beleza. Criou o droplet para mim. Deixa eu fazer aqui. Beleza, criou o Droplet para mim, minha máquina virtual. Aqui no caso é o meu IP externo para poder acessar. Se eu clicar aqui, ele já me mostra alguns dados aqui da minha máquina virtual. Beleza, máquina virtual criada. Posso pegar aqui, copiar na ip e fazer aqui o acesso vir aqui ó ssh opa ssh root colocar aqui o meu ip especificar aqui a minha chave privada que tá aqui em terraforme opa ah vou botar aqui correto né faz certo que dá certo certo terraform executo aqui ah que que houve aqui beleza no yes permission denied ah é aula terraform né tá beleza putz faz certo dá certo por isso que eu não tava aqui também, inclusive, autocompletando.

**[07:27]** Ah lá, agora sim, boto aqui minha senha, agora sim, né, abafo o caso um pouquinho, deixa eu aumentar aqui mais um pouco, beleza, consegui acessar aqui a minha máquina, beleza, criado aqui a infraestrutura manualmente mas agora eu também quero criar o firewall né que vai criar e a barreira de proteção para minha máquina vamos ver aqui volto agora vou ver aqui em networking e aqui eu tenho é firewalls e aqui em firewalls e aqui em firewalls eu vou criar o meu firewall, vou botar aqui firewall-aula e aqui eu posso botar as minhas regras de inbound, os tráfegos de entrada e o outbound de saída e aqui eu vou colocar, eu posso escolher o tipo de acesso vai ser SSH, posso? E aqui eu vou colocar, ó, eu posso escolher, ó, o tipo de acesso, vai ser SSH, posso botar aqui também HTTP, HTTPS, né, e aqui no caso todos os IPs, né, IPv4 e IPv6, e aqui a mesma coisa.

**[08:38]** Eu vou fazer dessa forma, tá? Eu vou deixar exatamente assim, HTTP, HTTPS, ó, aí me mostra já porta padrão 2280 e a 443 certo vou deixar dessa forma e aqui embaixo eu coloco qual droplet na qual máquina virtual vai ter essas regras de firewall eu clico aqui vou colocar aqui a minha VM, aula Terraform, tá aqui. Clico aqui, já vinculei a minha máquina e aí eu crio aqui o meu firewall, certo? Então, aqui no caso, como é que eu sei que ele funciona? Se eu vir aqui, ele vai acessar, certo? De boa.

**[09:22]** ele vai acessar certo? de boa tá lá vamos fazer um teste aqui só pra ver se realmente estou com o firewall vinculado eu vou voltar aqui vou, cadê? entrar aqui em firewall aula e vou editar, vou fazer o seguinte eu vou remover esse carinha, eu vou remover essa regra aqui do 22 o que vai acontecer? Eu não vou conseguir mais acessar via SSH essa máquina. Por quê? Porque a porta está bloqueada. Eu não coloquei ali a regra de inbound e outbound. Olha lá. Não estou conseguindo acessar. Por quê? Porque essa porta está fechada então aqui eu consegui criar minha máquina virtual utilizando o click ops, clicando ali nos terminais e fazendo toda a parte de criação da infraestrutura agora eu vou utilizar o terraform para fazer a mesma coisa criar esse projeto aqui criar essa infraestrutura só que utilizando infraestrutura como código

---

← [Introdução ao Projeto](../m02-momento-hands-on-01/dp12-m02-a01-introducao-ao-projeto.md) · [Iniciando o Projeto com Terrafom](../m02-momento-hands-on-01/dp12-m02-a03-iniciando-o-projeto-com-terrafom.md) →
