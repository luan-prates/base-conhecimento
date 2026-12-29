---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Terraform"
modulo: "Terraform Modules"
aula: 7
titulo: "Seu módulo no Terraform Registry"
duracao: "18:25"
status: transcrita
conteudo_id: 276
video_id: "d9d315df-a502-44ac-95e5-2425679add87"
temas: []
---

# Seu módulo no Terraform Registry

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Terraform](../dp12-terraform.md) › [Terraform Modules](dp12-m09-terraform-modules.md)

← [Criando um módulo na prática](../m09-terraform-modules/dp12-m09-a06-criando-um-modulo-na-pratica.md) · [Introdução](../m10-estado-no-terraform/dp12-m10-a01-introducao.md) →

## Transcrição

**[00:00]** Bom, beleza. Então, agora você conseguiu criar o módulo do WordPress, o WordPress Digital Ocean, mas a gente tem um problema aqui. Esse módulo está num diretório local na nossa máquina aqui e, putz, eu não quero isso. Quando eu crio um módulo, eu quero ter reaproveitamento, eu quero ter a capacidade de parametrizar ali para customizar o que vai ser criado da infraestrutura no módulo, mas eu também quero ter a capacidade de distribuir, porque não adianta só criar o módulo para só você consumir, mesmo assim, localmente na sua máquina. Então, agora eu quero mostrar para você como você consegue colocar o módulo em um repositório, no Terraform Registry, para conseguir distribuir. Até com você mesmo em outras máquinas, com outros membros da sua equipe e também para a comunidade. Mas é importante o seguinte, você não precisa só distribuir no Terraform Registry. Você pode utilizar diversas formas para armazenar o seu módulo, principalmente quando você está trabalhando de uma forma privada, onde você quer restringir o acesso. Você pode colocar em repositório Git, você pode colocar no seu GitHub, no Terraform Registry, você pode colocar em S3, GCS Bucket, que é o armazenamento do Google.

**[01:27]** Tem diversas formas, mas eu vou te mostrar aqui o principal, que é o Terraform Registry, certo? E para fazer isso, eu vou ter que ter um cadastro no Terraform Registry. Esse cadastro é gratuito, você não paga nada para ter esse cadastro. Você só vai ter que ter uma conta no GitHub. No caso, provavelmente você já tem. E para fazer aqui, você vai vir em Sign In e vai botar aqui, Sign In with GitHub. E aí você vai fazer o cadastro, no caso já tem, já está aqui Fabrício Veronese. Eu entro aqui no meu profile e mostra quantos providers eu tenho, quantos módulos eu tenho e quantos policy libraries de pede para eu selecionar um repositório no GitHub. Você vê que, putz, é automático.

**[02:28]** Vem aqui, olha lá. Ele vê que não tem nenhum repositório ainda, mas vamos ver aqui, então, como fazer com que ele enxergue aqui um repositório meu no GitHub e registre aqui como módulo no Terraform Registry. Aqui, ele já me dá uma documentação aqui no link, onde ele me explica todo o passo a passo para fazer essa criação. E um detalhe muito importante é que eu tenho que ter aqui um padrão de nomenclatura. Eu tenho que seguir esse padrão aqui. Terraform, o nome do provider e aqui, no caso, o nome do meu módulo. No caso aqui, o provider do meu módulo. No caso aqui o provider é DigitalOcean, eu criei um módulo específico para DigitalOcean. Então eu vou seguir aqui esse padrão e criar um projeto lá no meu GitHub. Eu já estou com o meu GitHub aqui aberto, vou vir aqui em new e vou pegar aqui esse padrão, deixa eu pegar ele aqui na terraform provider name, certo?

**[03:29]** Vamos acertar aqui, provider eu vou botar digitalocean e aqui o name vai ser wordpress.do, certo? Dessa forma assim, digitalocean wordpress.do, beleza? O repositório vai, aí, DigitalOcean WordPress DO. Beleza? O repositório vai ser público, eu não vou adicionar aqui nada porque eu vou criar aqui o meu módulo ainda, vou subir o código do módulo que eu acabei de criar. Então, beleza, vou criar aqui o repositório. Ele já me dá aqui como subir o meu código, né? Então, eu vou voltar aqui para o meu projeto, no caso eu não vou subir o projeto inteiro, eu vou subir só o módulo, então eu vou ver aqui no meu terminal, domls, modules, que é esse cara que eu vou subir, do wp stack, domls aqui ó esses caras que eu vou subir então eu venho aqui git init para adicionar o repositório beleza já vou adicionar esses caras aqui no repositório e subir Deixa eu botar aqui git add. Adicionei. Git commit.

**[04:46]** Opa. Menos m. Commit inicial. Adiciono aqui. Beleza. Se você está com alguma dificuldade em relação a git e github, dá uma olhada lá no módulo de git e github, certo? Eu não vou abordar isso aqui. Ok. Então, já adicionei aqui, deixa eu executar aqui um git log. Opa, git log. Tá lá, meu commit inicial. Beleza. E agora eu vou seguir aqui os comandos para subir esse cara para o meu repositório remoto. Vou executar aqui o comando, git remote, para adicionar o diretório remoto, dar um git branch aqui, para mudar aqui para main, beleza?

**[05:35]** E agora aqui eu executo o git push. Beleza? Ele vai subir para mim, vai pedir aqui a minha senha. Opa! Vai dar certo, bota a senha direito, né Fabrício? Beleza, ele vai subir para mim. A Rapport vai pedir aqui a minha senha. Opa, vai dar certo, bota a senha direito, né Fabrício? Beleza, subiu aqui. E agora, vamos ver aqui o meu repositório. Vou dar um refresh. Está lá, beleza, o meu projeto já está aqui. E agora, eu dou um refresh e vamos ver o que vai acontecer. Olha lá, já aparece aqui para mim Terraform Digital Ocean WPDO. Eu venho aqui, aceito o contrato e eu quero agora publicar. E olha só que detalhe aqui importante. Eu não criei nenhuma release tag, ou seja, eu não criei nenhuma versão do meu modo.

**[06:24]** release tag, ou seja, eu não criei nenhuma versão do meu módulo. Inclusive, aqui, ó, é uma outra, é um outro requisito que eu preciso ter, ó. Eu tenho que taguear esse cara. Aí eu tenho que seguir a semântica, ó, ver 1.0.4, né, semântica de versionamento. Então, aqui, ó, eu vou, então, agora, adicionar aqui git tag. E aí, eu vou botar a versão 1.0.0. Beleza? Vem aqui, git push. Também, tags. Dá para subir a tag. Beleza? Deixa eu botar aqui a minha senha. Olha lá, subiu. Vamos dar uma olhada aqui no repositório. você vê que é simples o processo, só tem algumas que a gente tem que seguir, beleza, tag, se eu der um refresh agora vamos ver, aqui, ok, vamos ver ele já começa a publicar o projeto para mim já consigo ver aqui o projeto, ou melhor, o módulo aqui no ar.

**[07:27]** E aqui ele já me mostra até como eu faço para consumir aqui esse módulo. Ao invés de utilizar aqui o source como a minha pasta do projeto Terraform, eu posso pegar aqui e endereçar esse carinha, deixa eu mudar aqui, e consumo dessa forma. Posso até inclusive vir aqui e deletar esse cara. Deleta essa pasta, deixa eu deletar aqui também. Cadê, cadê, cadê? Deixa eu pegar aqui o delete, a delete está aqui também. Cadê, cadê, cadê? Deixa eu pegar aqui o delete. Ah, delete está besteira. Barra, ponto, ponto não, aula terraform init e agora vai baixar o módulo aqui ó da onde está lá no registro eu venho aqui ó aqui ó no módulo todo aqui certo e aí agora vou executar o Terraform plan,

**[09:12]** aqui no caso eu já estou com a infraestrutura criada, mas eu posso, por exemplo, também ir aqui e fazer um destroy. Mas você vê que eu já tinha a infraestrutura criada e ele não viu diferença nenhuma. Eu só mudei o endereço ali da distribuição lá. Fiz o destroy, ele destrui tudo. Posso recriar sem problema nenhum aqui. Beleza? Deixei terminar aqui. Mas eu posso também fazer o seguinte. Eu posso inserir exemplos e alterar ali a estrutura colocando a estrutura, colocando uma documentação, colocando alguma forma ali para o usuário entender o que é o projeto, né? Então, eu vou fazer até o seguinte, eu vou sair aqui e vou criar um diretório, ó, de DO underscore WP, aqui traço WP, tá, para poder clonar de novo aqui o projeto, porque eu deletei lá a pasta, deixa eu pegar aqui, e fazer o seguinte, vou copiar, Vou executar aqui o git clone, pegar o projeto lá de novo e dar uma melhorada, dar uma documentada lá no projeto.

**[10:29]** Está aqui, beleza. E agora eu vou entrar aqui no projeto e vou colocar uma documentação. Vou colocar aqui um readme.md e aí eu posso colocar aqui introdução um modo de Wordpress para a DigitalOcean com o Terraform. Ficou horrível esse texto, mas a ideia é criar aqui a documentação. E aí eu venho aqui, Git, Git add, Git commit, adicionando o arquivo ID.

**[11:38]** Beleza, vem aqui Git tag, vou botar aqui 1v1.0.1, git push, tags, aqui minha senha, ok, deixa eu colocar aqui, vamos ver vou dar um resync e vai sincronizar aqui e aí deixa eu dar um refresh aqui na tela a última versão é 1.1.0 e aqui ó eu tenho aqui o modo deixa eu ver aqui não tá lá o meu readme deixa eu ver aqui ah eu subi só a tag deixa eu ver se foi aqui git status, git push, vamos ver se ele sobe aqui o código, vai, git me.md,, deixa eu ver aqui.

**[13:10]** Ah, eu acho que eu botei, deixa Vamos ver aqui. Opa, git add, git commit, vm, alteração no readme. Cadê aqui? Beleza. Agora vamos colocar aqui uma git tag. Vou botar aqui v1.0.2. Tá certo, tá certo. Tags, beleza.

**[14:27]** Ok. Vamos dar uma olhada lá. Ah, tem que sincronizar, né? Tá certo, tá certo. Esqueci de sincronizar aqui. Vamos ver. É bem... Ah, agora foi. É bem provável que o problema, na verdade, não era ali o MD minúsculo. É assim porque eu não sincronizei aqui. Faz certo que dá certo. Mas olha aqui. Ele mostra também aqui os inputs que eu posso colocar. Ele mostra também aqui os outputs outputs com todas as descrições. Então aqui eu já começo a conseguir documentar o meu projeto. Inclusive eu posso criar aqui uma pasta chamada examples e colocar aqui também, exemplo simples.

**[15:30]** Eu posso pegar o próprio código aqui da minha implementação inicial, aqui do projeto, e colocar como exemplo. Está aqui, esse carinha aqui. Deixa eu ver aqui. É esse carinha aqui mesmo. Deixa eu pegar ele aqui. No caso eu estou utilizando o WSL examples simples, coloca aqui e agora eu venho no meu mit commit menos m adicionando exemplos a lá, mit push subir aqui aí vamos dar uma olhada, vamos sincronizar aqui e ver a coisa acontecendo.

**[16:52]** Deixa eu ver aqui no latest, deixa eu ver se subiu lá né. Exemplos simples, beleza, deixa eu botar a a minha senha, vamos lá dar uma olhada, sincronizar, ok, deixa eu atualizar aqui, vamos ver, ah, já está aqui, 1.3, olha lá, eu tive que colocar a tag e aqui já me dá exemplos de implementação, se eu vir aqui, exempl está aqui, 1.3. Olha lá, eu tive que colocar a tag e aqui já me dá exemplos de implementação.

**[17:47]** Se eu vir aqui, exemplo simples, eu tenho que colocar um readme também, mesma coisa. Mas ele já me mostra aqui os inputs, os outputs, tudo já documentado. Faltou só colocar aqui o readme e ele apareceria aqui também da mesma forma que foi direto aqui no módulo. Mas dessa forma eu já consigo distribuir o meu módulo e fazer com que outras pessoas consumam de forma documentada. Lembrando, posso fazer de várias outras formas, mas essa aqui é a principal.

---

← [Criando um módulo na prática](../m09-terraform-modules/dp12-m09-a06-criando-um-modulo-na-pratica.md) · [Introdução](../m10-estado-no-terraform/dp12-m10-a01-introducao.md) →
