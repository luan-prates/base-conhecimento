---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Laboratório HandsOn 01 - Terraform"
aula: 8
titulo: "Net acl web"
duracao: "11:32"
status: transcrita
conteudo_id: 415
video_id: "67b53300-e1d4-4912-9236-4dcbc906578f"
temas: []
---

# Net acl web

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Laboratório HandsOn 01 - Terraform](dp14-m08-laboratorio-handson-01-terraform.md)

← [SG web](../m08-laboratorio-handson-01-terraform/dp14-m08-a07-sg-web.md) · [SG db](../m08-laboratorio-handson-01-terraform/dp14-m08-a09-sg-db.md) →

## Transcrição

**[00:00]** Vamos lá, vamos dar documentação então agora do network ACL. Então eu vou colocar aqui network ACL, certo? E vou procurar aqui na parte de resource, deixa eu ver aqui, VPC, aqui ó, network ACL, tem network ACL, network ACL association. Network ACL, tem Network ACL, Network ACL Association. Eu tenho aqui o ACL Rule. Então, tem várias formas também de criar a nossa Network ACL. Aqui eu posso colocar a criação da Network. E aí depois eu vou ter que fazer a associação. A Network ACL ID junto com a subnet.

**[00:47]** E eu posso colocar as minhas regras novamente, ó, aqui no resource, colocar aqui junto no resource da série, ou criar regras aqui específicas, certo? onde eu crio aqui a network e a série e vinculo cada a série rule na minha a série na minha network a série eu vou utilizar aqui primeiro esse modelo aqui depois em outros em outros exemplos a gente faz com network a série rule certo então vamos lá vou pegar aqui o meu network acl meu bloco aqui de exemplo e vou colocar aqui pra gente começar a utilizar certo aqui primeira coisa eu vou colocar aqui como avg underscore n acl underscore web que vai ser a network da vai ser da network acl da minha subnet pública que vai ser aplicação web ou poderia colocar aqui pública também posso colocar aqui vou colocar aqui pública acho que faz mais sentido e aí eu vou colocar aqui também o name aqui o pública não vou errar dessa vez certo é aqui no caso vou botar a vpc a vez de a vpc.id certo e aqui eu vou colocar as regras de Egress e também de Ingress.

**[02:28]** Ou Ingress e Egress, a ordem não vai fazer diferença. É importante aqui você lembrar que a Network Série trabalha de forma stateless. Então eu preciso especificar tanto o que entra quanto o que sai. Ou melhor, sai o que entra. Enfim, você entendeu. Tem que botar as duas regras. Então, aqui as portas efêmeras, elas entram também. Eu preciso definir aqui. E também, vamos lembrar que a Network ACL, ela tem que ter regras de segurança mais abrangentes, porque eu vou definir ali o firewall para a minha rede inteira. Então, eu refino ali direto nas instâncias. Aqui, no caso, nas EC2. Então, eu vou fazer o seguinte. Eu vou colocar aqui o Egress depois, certo?

**[03:16]** E vou colocar aqui as minhas regras de Ingress primeiro. Primeira coisa que eu vou colocar, vou definir aqui, vou botar aqui um comentário, inclusive, ó, a minha regra de HTTP. E aí eu coloco aqui no 100, vou colocar aqui o rule number, né, o número da regra, lembrando do peso, né, quanto menor eu coloco aqui, mais ele vai estar ali no topo da lista, certo? eu coloco aqui, mas ele vai estar ali no topo da lista, certo? Então eu vou começar aqui com o 100 mesmo, e aí eu vou colocar aqui, a minha regra é 100, eu vou botar porta 80, dessa forma aqui mesmo, só que aqui eu vou botar o 0.0.0 barra 0, né? Porque eu vou liberar o acesso para todo mundo, beleza?

**[04:03]** E aqui eu vou começar a copiar lembrando se eu quiser ver mais detalhes aqui em relação à network acl posso vincular aqui também as subnet diretamente sem utilizar association certo tudo isso eu posso fazer aqui inclusive eu vou fazer o seguinte eu vou dessa vez eu vou trabalhar na forma mais simples eu vou colocar o seguinte eu vou, dessa vez, eu vou trabalhar da forma mais simples, eu vou colocar a subnet id aqui direto e a association e a rule eu vou colocar em outros exemplos, então eu vou colocar aqui o subnet id também, vou colocar as regras de ingress e de egress e eu posso colocar aqui, para ingress e egress eu posso colocar esses campos aqui todos esses campos, então vou botar o from port to port row number e por aí vai certo beleza então aqui eu vou botar aqui no caso 110 colocando aqui 443 443 a mesma forma a gente vai fazer aqui a mesma coisa que eu fiz antes com o terminal web direto lá na interface né só que agora especificando aqui, utilizando infraestrutura como código, de uma forma que eu vou ter muito mais reaproveitamento.

**[05:30]** Reproduzir isso aqui depois fica muito mais fácil, eu preciso só executar esse código, diferente de ter que ir lá no terminal, fazer tudo de novo, documentar e por aí vai aqui https ssh botando aqui é sempre para qualquer ip agora eu vou definir as portas efêmeras colocar aqui também as portas as portas efêmeras porque que eu vou botar as portas efêmeras aqui porque eu vou precisar também para entrada toda vez que eu fizer uma requisição de saída é para verificar e atualização de um pacote acessar algo eu preciso ter as portas efêmeras também na entrada então preciso cadastrar aqui elas também então aqui eu vou botar tcp aqui no caso o frontport eu vou botar o 1024 e vou botar TCP aqui no caso o frontport vou botar o 1024 e vou botar aqui o two port 65535 dessa forma aqui então especifico também as portas efêmeras coloca aqui também as A porta de DNS, que no caso vai ser a 53.

**[06:46]** Deixa eu botar aqui 140. Vou botar aqui a 53. Aqui a 53 também. Permitindo tanto a TCP quanto também a UDP. Vou colocar aqui os dois. TCP e UDP. Faz certo que dá certo dessa forma aqui ok bom então especifiquei aqui as entradas né os inglês agora vou botar os egress vou colocar aqui o meu TCP, certo? Vou colocar aqui o TCP. E agora eu vou colocar a porta 80.

**[07:34]** Novamente, aqui vai ser a chamada HTTP. Ou vou fazer o seguinte, vou começar com as portas efêmeras aqui. 0.0.0 barra 0. E aqui eu vou mudar um pouquinho, vou botar direto as portas efêmeras aqui. 65, 535, certo? Vou colocando aqui. E agora eu vou colocar aqui o HTTP. Vamos lá. eu vou colocar aqui o http, vamos lá, deixa eu botar aqui portas efêmeras, aqui eu vou botar, aqui 110 no caso e vou colocar aqui a 443 443 vou colocar aqui o meu dns meu dns aqui vai ser 130 aí eu posso colocar aqui tcp d não tem problema. Vou botar aqui primeiro a 53.

**[09:08]** 53. Aí beleza. Vou colocar aqui também 140. Vou botar aqui o DP. Certo? E aqui eu vou colocar por último SSH. SSH. certo e aqui eu vou colocar por último ssh ssh 150 colocar aqui 22 e aqui 22 certo dessa forma aqui definir aqui o meu network a série da minha rede pública a ponto muito importante vou colocar aqui meu subnet aí diz eu vou especificar a aws.aws subnet aqui no caso vai ser a pública.id eu vou especificar aqui o id que eu vou vincular a subnet, agora se eu vir aqui no terminal, vou executar, terraform, apply, certo, vamos ver, ele vai mostrar ali para mim as alterações, certo, dou um yes iess deveria ter formatado aqui antes né feito ali a formatação mas não tem problema deixei ele terminar deixa eu ver aqui já tem aqui o 140 deixa eu ver lá o 140 a putz faz certo dá certo né bota aqui né já tem 140 deixa eu ver aqui o dp tcp ok

**[10:48]** dom apply aí vai criar aqui pra mim beleza agora sim dom yes ele vai criar aqui os elementos beleza agora se eu vir aqui a CR tá lá ó a CR pública criada vinculada aqui a minha subnet pública ok então criada aqui a minha network al agora eu vou criar tanto o security group quanto a network acl da minha rede privada e também ali da minha instância que vai rodar o banco de dados

---

← [SG web](../m08-laboratorio-handson-01-terraform/dp14-m08-a07-sg-web.md) · [SG db](../m08-laboratorio-handson-01-terraform/dp14-m08-a09-sg-db.md) →
