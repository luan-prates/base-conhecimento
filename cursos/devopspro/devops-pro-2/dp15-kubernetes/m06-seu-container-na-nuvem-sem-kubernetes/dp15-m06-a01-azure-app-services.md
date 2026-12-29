---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Seu container na nuvem sem Kubernetes"
aula: 1
titulo: "Azure App Services"
duracao: "06:15"
status: transcrita
conteudo_id: 97
video_id: "2d47cab6-18ee-4686-8834-8859878d2a94"
temas: []
---

# Azure App Services

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Seu container na nuvem sem Kubernetes](dp15-m06-seu-container-na-nuvem-sem-kubernetes.md)

← [Instalação com Kubeadm](../m05-cluster-kubernetes-com-kubeadm/dp15-m05-a01-instalacao-com-kubeadm.md) · [Introdução](../m07-os-elementos-basicos-de-um-deploy-no/dp15-m07-a01-introducao.md) →

## Transcrição

**[00:00]** Sem sombra de dúvida, vocês vão utilizar muito o Kubernetes para fazer o deploy da aplicação de vocês, para rodar as aplicações de vocês em produção. Mas nem sempre o Kubernetes é necessário. Pode ser que você está subindo uma aplicação muito simples ou você quer subir previamente em algum ambiente para você fazer um teste pequeno. E as ferramentas de nuvem nos dão várias soluções sobre isso. O Edge App Service é uma várias soluções sobre isso. O App Service é uma das opções pra isso. Você consegue subir um container lá e executar ele individualmente, ele vai conseguir escalar de forma automática e você consegue testar sua aplicação lá pra ver se tá tudo certo. E o melhor de tudo, ele tem uma camada lá de opção que é cem por cento gratuita. Lógico que tem algumas limitações, mas você consegue utilizar no ambiente para testar. Vamos dar uma olhada como é que a gente pode fazer isso com tudo que você aprendeu até agora. Para a gente criar um container utilizando a nossa imagem lá no Azure App Service, nós vamos utilizar o VS Code. É isso aí. Não vai precisar entrar no portal aí não vai precisar entrar no portal não vai precisar do Azure Série I nada disso pelo próprio VSCode você consegue selecionar a imagem lá pelo dockerhub ou qualquer outro repositório que você esteja usando e o Azure App Service pega a imagem cria um container e a sua aplicação tá no ar de boa lembrando 0800 a gente vai utilizar uma camada free, que te dá 60 minutos por dia para você testar a sua aplicação, mais do que o suficiente para você conseguir testar a sua aplicação, poder fazer os seus testes.

**[01:34]** Então, não tem desculpa para você não subir a sua aplicação para o Azure App Service. Como eu vou utilizar o VS Code, eu tenho que instalar uma extensão que eu ainda não usei aqui no curso que é o edgeappservice bem sugestivo né vamos lá instalei aqui já tá instalado beleza agora eu posso fechar aqui outra extensão que eu vou utilizar aqui também é a do docker só que a do docker está lá no vídeo instalação junto com o vetscode eu acredito que você já tenha instalado se não instala logo eu venho aqui ó na extensão do docker eu tenho aqui o docker registry se você não tiver ele aqui já conectado é só clicar aqui ó conectar um registro você escolhe qual o resto que você vai conectar e de boa bota o teu usuário e senha que ele vai conectar numa boa que no caso já tô conectado e aqui também no Azure App Service eu já tô conectado mas caso não tivesse conectado você ia ter opção aqui de conectar para o Azure App Service.

**[02:46]** Agora vamos lá, na instalação do Docker, eu venho aqui, kubedev.io, que no caso é a minha imagem lá, API conversão, está no namespace kubedev.io. Aqui, API conversão. E eu vou fazer o deploy utilizando a V1. Clico com o botão direito, deploy image to azure app service, ele vai pedir aqui o nome do meu webapp, vou botar aqui our kubedev, beleza, ele vai pedir um resource group no caso não tem vou criar um novo com o mesmo nome ele vai pedir o Linux app Service plan ele vai pedir o Linux app Service plan vou criar aqui um novo também mesmo nome vou seguir aqui o padrão do nome e aqui são os planos como eu falei para vocês eu vou ver aqui ó free aqui tem como ver a parte de preço seleciona aqui ele abre uma página com os preços aqui ó gratuitamente básico padrão premium isolado e aqui diz que cada um deles tem máximo de de instância, no caso só posso ter uma, o básico pode ter três, por aí vai vou escolher aqui o free localização Brasil, tá lá ó, criando o meu Azure App Service com a imagem da API conversão aí já criou posso abrir aqui o site vou colocar aqui ó URL ele demora um pouquinho tá não é não é muito rápido então se demorar um pouquinho aí para vocês é assim mesmo

**[04:59]** aí ó nossa aplicação no ar rodando lá no Azure Appames s e vamos dar uma olhada agora no portal ver o que ele fez o portal com o trecho o meu foi criado lá um portal aqui ó nosso é criou o meu Azure App Service e o meu App Service Plan. Vem aqui, beleza, tem um dashboard aqui com os dados, inclusive ele mostra aqui ó, que eu acessei, ó, vem aqui em container settings, aqui ó, Docker Hub, repositório privado, meu login e senha, a imagem que eu estou utilizando e aqui o log de deploy, extraiu a imagem, aqui eu vejo tudo que está acontecendo e tá indo lá funcionando novamente gratuito, muito simples de fazer, a gente fez a só pelo verso como só vemos aqui no portal para verificar se está tudo ok então vai lá não tem desculpa coloca a sua aplicação é de fs e compartilha no grupo telegram que eu quero ver

---

← [Instalação com Kubeadm](../m05-cluster-kubernetes-com-kubeadm/dp15-m05-a01-instalacao-com-kubeadm.md) · [Introdução](../m07-os-elementos-basicos-de-um-deploy-no/dp15-m07-a01-introducao.md) →
