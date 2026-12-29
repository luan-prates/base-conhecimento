---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps no Azure"
modulo: "Remote State"
aula: 3
titulo: "Criação via Azure CLI"
duracao: "06:31"
status: transcrita
conteudo_id: 1166
video_id: "3a4df6f0-4556-4ec1-8aa3-b76b0eb40afd"
temas: []
---

# Criação via Azure CLI

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps no Azure](../dp17-devops-no-azure.md) › [Remote State](dp17-m03-remote-state.md)

← [Como criar um Storage Account](../m03-remote-state/dp17-m03-a02-como-criar-um-storage-account.md) · [Terraform Backend na Prática](../m03-remote-state/dp17-m03-a04-terraform-backend-na-pratica.md) →

## Transcrição

**[00:00]** Pronto, aqui está todo zerado. Agora não tem mais nada aqui na minha conta do Azure. E agora nós vamos fazer aqui o mesmo processo, só que fazendo via linha de comando. Então eu vou sair aqui dessa tela e vou vir aqui para o meu terminal. Lembrando, você tem que ter já autenticado o seu Azure CLI, você tem que ter instalado como a gente já fez aí nas aulas anteriores. Então, eu não vou fazer aqui de novo, vou só criar realmente o Storage Account. E aí, para isso, eu tenho três comandos que eu vou executar. O primeiro é para criar o meu Resource Group. Então, eu vou executar aqui o azgroup create, meu resource group, então eu vou executar aqui o az group create passando aqui o name, o nome do resource group, e aí eu vou botar aqui aula resource group, aula rg vou passar aqui o location, opa botar aqui, location e aí vou definir aqui o ist o s2, beleza?

**[01:08]** Executo aqui. Ele vai criar para mim. Deixa ele completar lá, ó. Já criou aqui para mim. E agora, eu vou criar o storage account. Então, de novo, az, só que agora, storage account create certo e aí eu vou passar aqui o name e aí eu vou chamar de aula tf certo vou passar aqui o resource opa resource group tá certo e aí eu vou botar aqui o nome do resource group que eu utilizei, que vai ser o aula RG, que eu acabei de criar. A localização, o location, que vai ser o ist, opa, ist us2, certo? ist us2.

**[02:11]** certo este o s2 vou passar aqui o sku que é o tipo de história de que eu tô criando e no caso vai ser o standard standard rrs certo e vou passar aqui o kind que é o tipo, no caso vou trabalhar com o storage v2 botar aqui v2 e aqui no caso eu vou habilitar também o encryption service no caso aqui eu vou botar blob beleza? E aí ele vai criar aqui pra mim o storage account deixa eu ver o que que eu fiz aqui deixa eu ver aqui que que eu fiz aqui de rato a botar em blog né não tô criando um blog não WordPress né Bob né vamos lá executa aqui de novo e aí vai fazer a criação para mim esse processo ele vai demorar assim como demorou no terminal web fazendo a mesma coisa só que com linha de comando e aí você pode criar aqui um shell script criar variável né para pegar o nome do história de account e tudo mais então vamos esperar ele terminar aqui terminando a gente vai executar o próximo comando ah, já foi, já até foi aqui enquanto eu estava falando, ele já foi então vamos criar agora aqui o container, e aí eu executo o az storage container create é o comando de criação do container eu vou passar aqui o nome eu vou botar tf state, certo? e vou passar aqui o nome, eu vou botar tfstate, certo?

**[03:46]** E vou passar aqui o account name, o nome do meu storage account, que no caso, aula tf. Executo, e aí ele vai criar aqui para mim, beleza? Olha lá, criou, ok. Agora, eu posso vir aqui no meu terminal web e ver o que ele fez. Ele criou a aula Resource Group, a aula TF, o meu Storage Account. Se a gente vir aqui, ele está com o acesso anônimo desabilitado. A gente pode vir aqui e reabilitar. Mas, na prática, a gente trabalhando com terraform, com a persistência remota, não vai fazer diferença isso aqui.

**[04:32]** É só para a gente conseguir visualizar aqui de boa. Então, vou salvar aqui. Beleza. Ok, ela foi. Vou vir aqui em overview, vamos dar um refresh aqui. Ver o que vai acontecer. Beleza. Olha lá. Está Enable. Se eu vir aqui em Containers, olha lá, TF State. Olha lá, eu já tenho o acesso aqui. Aí eu posso fazer o upload do arquivo assim como eu fiz antes. Só vem aqui, X-Wing, Upload, e aí eu venho aqui, ó, eu consigo acessar, né, pegando aqui a URL, né, vou pegar aqui, ah, e no caso aqui tá sem acesso, né, porque faz certo que dá certo, eu tenho que mudar aqui, né, também o access level, do Ok aqui ele tá aplicando vamos ver lá de novo opa deixa eu ver aqui ó vamos lá agora aqui ao RR vamos lá opa não está acessando porque você não está acessando vamos ver aqui novamente beleza agora sim tem que fazer o refresh para ele pegar o endereço novo e aí ok aqui eu consegui acessar beleza?

**[06:00]** então você viu aqui como criar o meu container, tanto na interface web, quanto na linha de comando. Agora, vamos ver como integrar o meu blob storage do Azure com o Terraform, para poder trabalhar aqui com a persistência dos dados do meu projeto, com o meu TF State no Azure, sem ter que me preocupar com o arquivo TF State local. Vamos lá.

---

← [Como criar um Storage Account](../m03-remote-state/dp17-m03-a02-como-criar-um-storage-account.md) · [Terraform Backend na Prática](../m03-remote-state/dp17-m03-a04-terraform-backend-na-pratica.md) →
