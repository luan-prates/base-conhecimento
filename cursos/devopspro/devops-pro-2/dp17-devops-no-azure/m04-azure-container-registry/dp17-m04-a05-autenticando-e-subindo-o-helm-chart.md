---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps no Azure"
modulo: "Azure Container Registry"
aula: 5
titulo: "Autenticando e Subindo o Helm Chart"
duracao: "07:17"
status: transcrita
conteudo_id: 1172
video_id: "e92f58fb-db9c-40d6-8304-d1b93e161270"
temas: []
---

# Autenticando e Subindo o Helm Chart

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps no Azure](../dp17-devops-no-azure.md) › [Azure Container Registry](dp17-m04-azure-container-registry.md)

← [Autenticando e Subindo a Imagem Docker](../m04-azure-container-registry/dp17-m04-a04-autenticando-e-subindo-a-imagem-docker.md) · [Introdução](../m05-azure-container-apps/dp17-m05-a01-introducao.md) →

## Transcrição

**[00:00]** Bom, então agora vamos trabalhar aqui com o Helm Chart e o ACR. Primeiro passo, da mesma forma que eu fiz com o Docker, eu preciso também me autenticar aqui nesse repositório. E aí eu vou utilizar aqui o mesmo comando que eu fiz com o Docker. Eu vou usar aqui o az-acr-login. Passando aqui o name, que vai ser o... Opa! No caso aqui vai ser só o name, vai ser o do-p-a-c-r-helm. Executo. E aí, beleza. Ele vai autenticar aqui. Olha lá, foi. É importante você ter o helm aqui também. No caso aqui, eu já tenho.

**[00:47]** E eu vou fazer aqui o seguinte. Eu vou executar aqui, como eu não tenho aqui um Helm Chart específico, eu vou criar do zero aqui com você. Eu vou utilizar aqui, ó, o Helm, Create, e eu vou chamar ele aqui de AulaACR, ACR Helm. Certo? Vou criar esse cara. E aí ele vai criar aqui, ó. Ele criou o diretório aqui com esse chart. Deixa eu até abrir aqui. Certo? Vamos lá. Está aqui, ó, o meu chart. E aí aqui ele já tem os templates. Já tem tudo certo, certo né se eu pegar aqui agora ele tem aqui ó o serviço também tem aqui o depoimento nem sei qual imagem que ele usa aqui vamos dar uma olhada só para a gente ter uma ideia aqui né mas enfim tem aqui é aqui um template deixa eu ver aqui qual imagem que ele usa aí tem aqui uma imagem aqui com repositor e tal vamos ver aqui o valor aqui ó no caso ele usa um nginx beleza então a gente vai subir um nginx e aí o que que eu vou fazer aqui é com esse chart, é importante definir aqui no chart a versão que eu vou estar trabalhando daqui do chart, certo?

**[02:13]** Eu sempre vou mudar aqui. E aí, com o chart agora, o que eu vou fazer? Eu vou executar aqui o comando realme package para poder empacotar esse meu chat executo a ele já empacotou aqui certo e agora que eu vou fazer vou executar o real me poste para subir esse esse meu chat lá no acr e aí eu executo o real me poste passando aqui na o arquivo que ele empacotou certo Opa não era agora e aí eu depois de colocar aqui o meu PECs eu vou botar o endereço e aí eu coloco dessa forma utilizando aqui ó ou se ai porque eu tô utilizando o Open container initiative o formato não o protocolo e aí eu vou botar aqui o endereço do meu resto eu posso copiar aqui e colar e aí executando ele vai subir na lá já subiu para o meu ACR.

**[03:25]** Pô, Fabrício, é só isso? É só isso. Vem aqui em repositórios e olha lá, eu tenho aqui o meu repositório aula ACR Helm. E aí ele já tem aqui, já está aqui de boaça. E aí, vamos testar esse cara? Para isso, eu vou testar com o Kubernetes local. Vou utilizar aqui o K3D Cluster Create, rapidinho para a gente criar, é só um teste, e aí ele terminando aqui eu vou executar o Helm Install, deixei terminar aqui de criar, está pegando a imagem, está criando ali o nó, pegando ali a imagem a imagem beleza daqui a pouquinho ele termina ali vamos ver o processo é rapidinho vamos lá não vou cortar porque ele é bem rápido mesmo tá aí pegando também a imagem do próximo tá criando o de balança tá criando aqui o meu worker Node meu nó. Beleza.

**[04:27]** Deixa ele terminar. Vai, meu filho. Vai. Vamos lá. Está pegando aqui a imagem. A minha internet realmente não está ajudando no dia de hoje. Mas vamos nessa. Pegando aqui a imagem. Vamos lá. Aqui, ele terminou a criação aqui para mim. E aí agora eu posso executar o Helm Install. Utilizando aqui um nome. Vou botar Nginx mesmo. E aí eu tenho que botar o endereço do chart. E aí eu vou de novo colocar aqui o CI barra, barra, coloco aqui, né, o endereço, vamos pegar aqui, eu sempre esqueço né, do endereço aqui, beleza login server, coloco ele aqui, barra o nome que eu coloquei aqui pro chart, e aí eu vou pegar aqui no repositório, ok, aqui, dessa forma, certo?

**[05:32]** E depois disso eu tenho que definir a versão, e aí a versão é exatamente a versão que eu tenho aqui no meu arquivo chat, 0.1.0, ou que vai estar aqui também ó tag 0.1.0 beleza coloco aqui Dom enter e aí ele vai pegar lá o chat vai executar lá ele já fez aqui o deploy para mim né vamos testar ver se tá realmente funcionando nem sei se ele funciona assim dessa forma mas vamos ver eu vou pegar aqui o pódio como você tá não posso pegar aqui direto pelo service vou pegar aqui não é como ctr porte Ford Opa porte Ford o certo a service o nome do sexo que ele gerou E aí eu vou botar aqui 8080, 8080, 80, certo?

**[06:48]** Tão simples quanto isso. Executo e aí vem aqui localhost 8080. Olha lá, funcionou. Ele fez aqui o deploy. Então, dessa forma, você consegue criar os seus repositórios no Azure e também trabalhar com o Docker e o Helm para fazer o deploy das suas aplicações.

---

← [Autenticando e Subindo a Imagem Docker](../m04-azure-container-registry/dp17-m04-a04-autenticando-e-subindo-a-imagem-docker.md) · [Introdução](../m05-azure-container-apps/dp17-m05-a01-introducao.md) →
