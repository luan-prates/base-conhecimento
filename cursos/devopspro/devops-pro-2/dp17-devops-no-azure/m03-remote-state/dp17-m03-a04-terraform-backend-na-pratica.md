---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps no Azure"
modulo: "Remote State"
aula: 4
titulo: "Terraform Backend na Prática"
duracao: "15:39"
status: transcrita
conteudo_id: 1167
video_id: "3a0d5a51-882d-4a37-bff7-be624aefc23a"
temas: []
---

# Terraform Backend na Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps no Azure](../dp17-devops-no-azure.md) › [Remote State](dp17-m03-remote-state.md)

← [Criação via Azure CLI](../m03-remote-state/dp17-m03-a03-criacao-via-azure-cli.md) · [Introdução](../m04-azure-container-registry/dp17-m04-a01-introducao.md) →

## Conteúdo

Terraform Backend:
[https://developer.hashicorp.com/terraform/language/backend/azurerm](https://developer.hashicorp.com/terraform/language/backend/azurerm)

## Transcrição

**[00:00]** Então vamos lá, vamos começar agora a trabalhar com o Terraform, com o nosso estado sendo armazenado no Azure. Primeira coisa, é claro que eu tenho que ter o Azure CLI, ter autenticado aqui, ter o Terraform e tudo mais, como a gente já utilizou aqui em outras aulas. Então isso eu não vou entrar aqui em detalhe de novo. E é claro, deixa eu até mostrar aqui novamente, a gente vai utilizar aqui o provider do Azure. Esse carinha aqui. Isso aqui não vai mudar, igual a gente já fez aqui em outras aulas. O que vai mudar é a configuração do projeto. Então, eu já posso pegar aqui a configuração inicial, esse use provider aqui e utilizar sem problema nenhum.

**[00:53]** Então, vem aqui. Vou criar aqui o meu arquivo. Deixa eu já abrir aqui o VS Code, utilizando a extensão do Terraform e tudo mais. E aí eu vou criar aqui o ó, o main.tf. Certo? E aí eu vou colar aqui. Beleza? Depois disso, depois de declarar aqui o uso do provider, o Terraform settings e aqui o provider, é claro, eu também vou colocar aqui o features, certo? Como eu fiz nas outras aulas. E eu vou adicionar aqui também o subscription ID. E declarar aqui também, em variables, o az subscription ID.

**[01:39]** Para eu especificar qual subscription ID eu vou utilizar, certo? E aí eu venho aqui, var Subscription ID. Isso a gente já fez em outras aulas, beleza? Agora que as coisas vão ser um pouco diferentes. Para utilizar o Remote State, o estado remoto no Terraform, eu preciso habilitar aqui, eu preciso declarar no terraform settings o back-end que é a forma que eu posso trabalhar de forma remota com o estado do terraform eu já falei sobre back-end já mostrei mais detalhes sobre back-end no curso de terraform se você tiver alguma dúvida tem aula lá sobre isso sobre gerenciamento de estado.

**[02:29]** Cara, lá eu entro no detalhe em relação a esse recurso. Aqui a gente vai habilitar no Azure. Então, eu vou colocar aqui o back-end e eu preciso escolher qual é o back-end que eu vou utilizar. No caso aqui, eu já até mostro o autocomplete aqui, eu vou utilizar o Azure RM, certo? E aí, eu tenho aqui as configurações desse back-end. E a melhor forma de você ver isso é na documentação. Eu vou colocar aí embaixo, no vídeo, aqui embaixo desse vídeo aqui na plataforma. Mas, de qualquer forma, a gente vai entrar lá na documentação. Deixa eu pegar o link aqui. Certo? Vai estar aí embaixo, é só você acessar. E aqui, eu tenho toda a documentação com tudo que é necessário para acessar aqui o back-end, para configurar o back-end.

**[03:17]** E aí, eu posso fazer via variável de ambiente ou também aqui direto no código. Aqui, eu tenho aqui um exemplo de qual configuração que eu posso ter. Então, eu posso pegar esse aqui, copiar e colar, ou eu posso utilizar as variáveis de ambiente. Aqui eu tenho vários modos de autenticação aqui também. Mas aqui embaixo, deixa eu vir aqui mais aqui embaixo, eu tenho a par... Aqui, ó, eu tenho todas as informações as variáveis que eu posso botar e tudo mais então aqui eu vou fazer o seguinte eu vou pegar essa configuração aqui cadê não cadê cadê aquela configuração que eu tinha pegado aqui ó eu vou pegar essa configuração aqui e vou colocar aqui para gente utilizar isso aqui já vai me atender a lá Opa já tinha colocado aqui o bloco beleza não tem problema E aí ok agora o que que eu vou fazer aqui eu vou deletar essas linhas aqui depois, deixa eu já deletar aqui, para ficar melhor, beleza, ok, deixa eu remover aqui também, ok, e aqui também, e aí eu vou colocar os valores que eu vou definir aqui, baseado no que eu criei, Primeira coisa que eu tenho que botar aqui é o Resource Group Name.

**[04:48]** E aí, eu vou vir aqui no painel, o Resource Group Name. Vamos pegar aqui o nome do meu Resource Group, que é aula RG. Aqui eu estou mostrando para você no painel, para você ver como pegar. Mas, se você já tiver, não tiver não tem problema só colocar aí direto né então aqui eu quero ser bem didático e bem direto na informação onde você pode pegar essas informações eu vou agora pegar o e aqui o meu container name agora eu entro aqui ok vamos pegar aqui o nome do meu container TF State beleza TFState, beleza?

**[05:48]** E aí eu vou colocar aqui o nome do meu container. E aí o que aqui vai ser o nome do arquivo? Vou botar terraform.tfstate. Tão simples quanto isso. E aí agora eu posso vir aqui e executar. Terraform, botar umão fmt e formatar e aí eu faço aqui o terraforme e Nietzsche e aí ele vai inicializar aqui o meu projeto é baixar isso para o guinja lá inicializou o beck and certo e aí ele vai baixar aqui tudo deixa ele terminar aqui e quando eu pego uma aguinha rapidinho a beleza foi tempo de beber uma água e aí agora vamos ver aqui nós vamos fazer aqui um refresh e vamos ver o que que aconteceu a entrar no container. Ah, ele já criou aqui o meu arquivo Terraform TF State.

**[06:48]** Então, tudo que eu criar agora no meu projeto vai estar ali no Terraform TF State, que vai estar remoto, está ali na minha conta do Azure. Então, dessa forma, você consegue trabalhar executando pipeline em CICD, você pode trabalhar executando pipeline em CICD, você pode trabalhar com diversas pessoas no projeto, aplicando aqui o projeto que não vai ter que se preocupar com envio de arquivo e nada disso, cara é uma boa prática você trabalhar dessa forma com Terraform e se você estiver trabalhando com Azure, cara a melhor forma de você armazenar, sem dúvida, é com o blob storage. Então, beleza, só para a gente testar aqui, eu vou criar aqui um resource group, deixa eu botar aqui um bloco de resource, vou botar aqui o Azurem underscore isso se grupo certo vou deixar aqui como resource group ok vou definir aqui o name certo e aí eu vou botar aula remote State certo e vou colocar aqui o location. Vou deixar aqui, ó.

**[08:06]** É ist us2. Certo? E aí agora eu executo terraform plan. Vamos lá. Ele vai mostrar aqui o meu plano de execução. Ah, beleza. E olha só que interessante é ele não só armazena na o a minha informação na o meu estado lá no blog stories mas ele também tem um state lock o que que é o state lock e evita que eu execute aqui um apply paralelo. Digamos que eu estou executando aqui um Terraform apply. E aí estou fazendo alteração ali no meu estado.

**[08:52]** Eu estou criando ali recursos novos ou estou tirando? Se alguém executar ali em uma outra máquina o Terraform apply com o mesmo projeto, por eu estar aqui com o estado, o state lock, ele não vai executar. Ele só vai liberar depois que executar aqui o meu apply. Então, isso garante com que eu tenha consistência no meu projeto. Eu não vou ter execução paralela. Então, beleza. Aqui, ele mostra o plano de execução. eu vou botar aqui o terra form apply para ele criar aqui é para mim de novo é o melhor para ele criar que o recurso para mim e aí ele vai mostrar o plano de execução de novo né pegando aqui o state lock também na pegando ali o estado atual e fazendo um lock ou e as aí agora ele vai executar e vai começar a criar aqui não o meu o meu recurso grupo é rapidinho né porque eu não sei se você é rapidinho então eu não vou nem cortar aqui ó começou a criar, beleza, já foi.

**[10:11]** Se eu vir aqui agora, aqui no meu painel, está aqui o aula Remote State. Agora, um ponto muito importante. Nesse momento aqui, o que eu fiz? Eu trabalhei com as informações do meu armazenamento, com o meu storage, só que eu botei aqui hardcode. E isso não é uma boa prática, trabalhar dessa forma, colocando as informações de acesso aqui no meu estado direto no código. Isso vai para um repositório e tudo mais, então não é uma boa prática. Então eu posso substituir isso aqui pelo back-end config. Ao invés de eu deixar dessa forma aqui, deixa eu até copiar aqui para facilitar a minha vida, mas ao invés de utilizar aqui esses campos, eu posso fazer o seguinte, vou botar aqui no notepad, só para ter uma colinha com as informações.

**[11:04]** Mas o que eu posso fazer eu posso ao invés de colocar lá eu posso vir e colocar isso direto na execução na linha de comando eu posso vir aqui ó terraform e Nietzsche E aí ao invés de botar o limite sem os parâmetros na sem nada eu vou botar aqui também o beck and config certo E aí aqui o que que eu vou deixa eu formatar direitinho pra ficar legal, ó, só pra ficar coerente com o comando.

**[11:52]** E aí eu coloco cada um desses parâmetros, né, lá no... na inicialização do meu comando. Beleza? Aqui, ó, beleza. Ok. Ok. E aíleza? Aqui, ó. Beleza. Ok. Ok. E aí eu coloco aqui, ó. Beleza? Vamos lá. Ó, back-end config. Aqui tá um. Aí eu vou copiar aqui, né? Facilitar um pouquinho a vida. Né? E aí eu pego aqui esse. Ok. Pegar aqui, fazer a mesma esse. Ok. Vou pegar aqui e fazer a mesma coisa. Ok. Ah lá, foi. E agora eu vou pegar esse próximo aqui.

**[12:39]** Certo? Ok. Ok, ó. Foi. E aí, executo ele também vai fazer a configuração inicial, só que agora, os parâmetros para eu trabalhar com o estado lá no meu blob storage estão aqui na execução da linha de comando então, se eu tiver numa pipeline eu posso colocar esse comando na minha pipeline e essas informações, esses parâmetros, eu posso deixar armazenado num secret do GitHub Actions, por exemplo. Não preciso colocar isso no meu código. Mas aí, o comportamento aqui é o mesmo. Se eu vir aqui, se eu der um apply, ele vai ver lá que não tem já não tem nenhuma alteração na porque eu não alterei nada a beleza mas eu viro aqui agora mudar aqui para State novo exemplo, e executar aqui novamente, olha lá, terraform apply, ele vai me mostrar que agora tem alteração. E aí, eu posso executar se eu quiser.

**[13:54]** Olha lá, vamos lá. Beleza. E aí, beleza. Mostrou ali que agora tem alteração. Então, dessa forma, você consegue utilizar o Blob stories para armazenar os seus arquivos de objeto ou também para na ter aqui o seu estado do terraform a gente olhar aqui de novo a containers aqui TF State aqui eu tenho o meu estado terra fome se eu pegar aqui né vou botar aqui a url a lá eu tenho aqui na o estado do meu projeto é claro que cara você tem que proteger isso aqui num liberal acesso sim de forma pública como eu fiz e tudo mais mas você consegue trabalhar de forma colaborativa não o ideal é a gente vir aqui ó vamos ver aqui ó no meu história já caos e mudar aqui né o Axis botar aqui para desabilitado. Salvar aqui.

**[15:06]** Vamos lá. Provavelmente se eu atualizar aqui agora, não tem acesso. Mas, não tem acesso público. Mas, se a gente ver aqui, ó. No plano, a gente ainda consegue acessar. Vamos lá, ó. Terraform Plano. Vamos lá. E demora aqui um pouquinho. pouquinho a lá não mudou nada eu simplesmente proteger o meu arquivo ainda tenho acesso aqui pelo terraform então não deixa público pra você proteger o seu projeto certo

---

← [Criação via Azure CLI](../m03-remote-state/dp17-m03-a03-criacao-via-azure-cli.md) · [Introdução](../m04-azure-container-registry/dp17-m04-a01-introducao.md) →
