---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Momento Hands On 03"
aula: 1
titulo: "Projeto utilizando funções"
duracao: "13:53"
status: transcrita
conteudo_id: 269
video_id: "dfe5b685-4042-49e1-9939-78c0df02cfa7"
temas: []
---

# Projeto utilizando funções

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Momento Hands On 03](dp12-m08-momento-hands-on-03.md)

← [Terraform console](../m07-funcoes-e-expressoes/dp12-m07-a03-terraform-console.md) · [Introdução](../m09-terraform-modules/dp12-m09-a01-introducao.md) →

## Transcrição

**[00:00]** Bom, então agora que a gente evoluiu mais no Terraform, vamos fazer um outro projeto prático aqui, outro hands-on. Mas agora vai ser um projeto muito mais simples. Eu vou simplesmente criar aqui uma máquina virtual. Só que diferente das outras máquinas que eu criei antes, eu vou criar também a chave SSH lá na DigitalOcean em tempo de projeto. O projeto Terraform vai gerenciar essa chave. Antes, como é que estava fazendo? Utilizando como DataSource, criando anteriormente lá na DigitalOcean e utilizando ele como DataSource. Agora não. A chave SSH vai ser um Resource também no projeto. A primeira coisa que eu vou fazer aqui, tem um diretório vazio, vou abrir aqui o meu VS Code para iniciar o projeto.

**[00:46]** Ele abriu aqui na outra janela. Eu vou puxar. Beleza. E agora eu vou criar o meu projeto main.tf. Certo? Vou pegar aqui e vou iniciar o projeto. Novamente, vou lá na documentação do Terraform. Deixa eu abrir aqui um browser. Vou vir aqui em registry.terraform e vou procurar o projeto da DigitalOcean. Vamos lá, deixa eu abrir aqui, beleza, documentação, aquele bloco inicial que a gente já conhece, onde eu vou pegar aqui o Terratings, vou passar aqui no documento, no arquivo do projeto, ok? Aqui, a variable do-token, que vai ser a chave que eu vou utilizar, aqui, deixa eu pegar aqui, inclusive eu esqueci, né, essa parte aqui do provider, né, vou colocar aqui, e eu vou fazer até o seguinte, nesse projeto como eu vou trabalhar agora com a chave da API, eu vou armazenar de uma forma mais segura, eu vou vir aqui na DigitalOcean, deixa eu puxar aqui, pegar a chave da API, vou criar uma nova aqui, deixa eu deletar esse cara, eu vou criar uma zerada aqui, vou vir aqui e vou deletar esse também, vou criar um novo token, ok, vou gerar aqui, beleza, vou copiar esse token e agora eu vou fazer o seguinte, vou botar aqui export tf underscore var underscore do underscore token.

**[02:27]** Estou setando aqui a minha variável, minha variable, só que com variável de ambiente, para poder aqui deixar a minha chave muito mais segura. Ok. Vou dar aqui um env só para ver se... Um env com grep, para ver se está lá. Está lá, beleza. Meu token está aqui. E agora eu vou voltar aqui no meu projeto Terraform. Deixa eu abrir aqui. E ele já vai pegar a variável. Eu não preciso nem criar o arquivo tf.var. Agora, o que eu vou fazer aqui? Eu vou voltar aqui no terminal e deletar a minha chave, o meu token.

**[03:14]** Vou vir aqui em aula Terraform e vou deletar esse cara, porque agora eu não vou mais utilizar ele. Volto para o projeto e agora eu posso criar aqui o droplet e a chave SSH. Para isso eu vou vir aqui no registro, no terraform registro e vou procurar aqui o meu droplet, certo? Beleza, está aqui o meu droplet, a documentação e vou copiar aqui essa estrutura. Vou mudar aqui, vou utilizar 2204, o nome vai ser vm-legs, vou botar aqui a região New York City 1, e a máquina pode ser essa máquina aqui mesmo uma vcpu e 1 giga e agora eu preciso incluir a chave ssh eu não vou mais utilizar a chave ssh com data source eu vou vir aqui na documentação novamente e vou colocar ssh e eu tenho aqui ó ssh key e aqui ele já me dá até o exemplo onde eu crio aqui a chave SSH e vinculo também no droplet, como a gente já fez antes, só que agora utilizando realmente a chave criada e gerenciada pelo projeto Terraform.

**[04:36]** Colei aqui, eu vou botar aqui o nome como aula-terraform também, como estava antes, e eu vou mudar aqui a variável no projeto para ssh. Aqui ele já até me mostra o uso da função file e aqui eu vou especificar a chave. Eu vou botar aqui, barra, vou botar aqui no diretório home, barra.ssh, barra terraform.pub Ele vai pegar aqui o conteúdo do terraform.pub e vai colocar aqui como variável no public key. A gente pode até fazer um teste inicial. Posso fazer aqui, ó.

**[05:21]** Terraform console. Opa. Vê aqui. Ah, putz. fazer aqui, terraform console, vou ver aqui, tem que fazer o terraform init, para poder usar o terraform console, aqui terraform init, beleza, deixa eu fazer aqui o download do plugin, terminou aqui, vamos lá, agora sim, terraform console. Faz certo que dá certo. Vou pegar aqui a função com o arquivo. Ele vai pegar esse conteúdo aqui e vai atachar ali na variável public key. Então, beleza. Aqui eu vou ter criado a minha chave SSH lá na DigitalOcean.

**[06:09]** Não preciso mais criar no terminal web e depois pegar a chave lá como data source. Eu vou criar aqui dinamicamente. E aí, eu venho aqui, certo? E vou pegar aqui, ó, SSH keys keys que é o atributo do meu projeto e aqui eu só vou mudar o ssh o default aqui por ssh beleza fingerprint e vai adicionar ok aqui no caso ctrl ser para sair do console terraforme smt para ficar bonitinho na vamos deixar bonitinho e formatado uma boa a beleza vou executar aqui terraforme valideite a lá ó tá válido terraforme plan para executar que o plano de ação meu ver qual é o plano de ação.

**[07:06]** E aqui ele me mostra, ele vai criar o droplet, vai criar a chave SSH com o conteúdo lá da chave pública. E agora, é isso que eu quero fazer? É isso que eu quero fazer. Então, terraform apply. Executa e vai falar, olha, vai ser feito isso. Yes, no caso aqui yes ou poderia colocar lá o auto approve também para ele já ir direto e agora é só esperar vamos ver o que ele vai fazer aqui tá lá ó beleza criou aqui o projeto e agora vamos fazer o seguinte vamos lá na digitalocean e ver o que aconteceu. Vou dar um refresh aqui na tela, insere em Security. E vamos ver o que ele fez aqui. Olha lá.

**[07:52]** Ele criou a chave SSH para mim. Então, agora, eu já posso trabalhar aqui com essa chave, que foi o que eu fiz no projeto na já vinculando aqui direto e se eu for aqui e no meu projeto aqui fabrício veroneschi que é o default a vm labs está lá criado aqui com o meu ip poderia inclusive fazer isso também colocar aqui o output ip e utilizar lá como value opa como value digital ocean droplets web é bom que o autocomplete já ajuda aqui ó ipv4 address novamente pra saber aqui qual é o atributo correto, é só vir aqui na documentação, droplets, e eu consigo ver aqui o atributo, aqui embaixo, IPv4 address.

**[09:00]** E se eu executar aqui de novo, opa, deixa eu ver aqui, faz certo que dá certo, eu não salvei, né, faz certo que dá certo, apply, olha lá, ele vai fazer aqui refresh, no caso aqui eu não tenho nenhuma alteração, ele só vai me mostrar aqui o valor do IP, poderia, né, recapitulandoando também executar o terraform output direto para pegar aqui o ip e agora eu posso acessar o root, arroba, aqui agora vou .ssh terraform executo, olha lá, ele vai lá e conecta para mim no servidor.

**[09:53]** Certinho. E eu também posso fazer aqui, para tornar aqui mais complexo, eu posso colocar também um count aqui. Caso eu quisesse criar várias máquinas e colocar essa chave em todas elas poderia colocar aqui também, no caso vou colocar aqui duas máquinas, duas maquininhas só e aqui no caso poderia mudar aqui para count.index para ele criar aqui no caso duas máquinas novamente vem aqui d apply opa ah tem que mudar o output também faz certo e dá certo e agora vai me retornar uma lista beleza e essa é todas as chaves vão estar vinculadas a essa máquina também a essas máquinas aqui a primeira e manteve e tal a modificando o nome beleza e Deixei terminar. Terminou aqui, certo? Vou dar um clear.

**[11:06]** Abro aqui. A distortion novamente. Está lá, ó. Web 0, 1. Se eu abrir aqui essa máquina, eu consigo verificar uma parte de vinculação da chave. Onde é que eu vejo aqui o vínculo da chave SSH? Deixa eu me lembrar. deixa eu ver se está aqui, não estou achando aqui, não tenho certeza se ele mostra quais são as chaves vinculadas. Mas enfim, aqui eu não consigo, não sei aqui se dá para ver, mas se eu acessar .ssh, terraform, se eu instalar aqui, um ls barra ponto ssh e tem aqui ó autorize keys quais chaves tem autorização para acessar essa máquina se eu ao invés de dar um ls fazer aqui vai estar lá a chave que eu criei.

**[12:47]** No terminal web eu não lembro se dá para ver aqui vinculada à máquina, eu acho que não. Mas você pode conferir dessa forma aqui. Tem que bater a chave, tem que ser igual a que você está utilizando ali para criar. O lance de fazer dessa forma, criando ali a chave SSH direto no projeto é que se você destruir o que foi criado ali no projeto da um terraform destroy vai matar também ali a chave SSH criada vem aqui terraform destroy com yes aí beleza ele vai Terraform, Destroy, com ES. Aí beleza, ele vai destruir inclusive a chave SSH. Então você não pode utilizar essa chave SSH em outros projetos Terraform ou em outras máquinas que você vai criar ali na DigitalOcean.

**[13:39]** Se você executar um Destroy, vai acabar ali com a chave SSH e você vai ter problemas. Mas se você quiser criar uma infraestrutura temporária, não quiser fazer o cadastro direto, você pode utilizar numa boa.

---

← [Terraform console](../m07-funcoes-e-expressoes/dp12-m07-a03-terraform-console.md) · [Introdução](../m09-terraform-modules/dp12-m09-a01-introducao.md) →
