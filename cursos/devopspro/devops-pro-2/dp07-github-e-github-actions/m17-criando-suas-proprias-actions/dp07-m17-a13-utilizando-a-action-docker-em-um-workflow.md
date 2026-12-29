---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "GitHub e GitHub Actions"
modulo: "Criando suas próprias Actions"
aula: 13
titulo: "Utilizando a Action Docker em um Workflow"
duracao: "04:15"
status: transcrita
conteudo_id: 972
video_id: "fd0c4417-cbd1-4118-95ff-3699aa074542"
temas: []
---

# Utilizando a Action Docker em um Workflow

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [GitHub e GitHub Actions](../dp07-github-e-github-actions.md) › [Criando suas próprias Actions](dp07-m17-criando-suas-proprias-actions.md)

← [Action Docker](../m17-criando-suas-proprias-actions/dp07-m17-a12-action-docker.md) · [Versionamento de uma Action](../m17-criando-suas-proprias-actions/dp07-m17-a14-versionamento-de-uma-action.md) →

## Transcrição

**[00:00]** Agora vamos fazer a alteração lá no ActionMan que executa o workflow chamando as nossas actions para ele agora chamar a ActionDocker. Então vamos lá, eu vou voltar aqui na minha tela principal do GitHub e vou procurar aqui o ActionMan. Beleza, está aqui. action-man beleza aqui e aí agora eu vou alterar aqui no código e para primeiro mudar que o nome né para a gente ver que ele tá executando agora com o doc opa o doc e aqui eu vou colocar para executar agora a nossa action fsv-aula action docker-main.

**[00:48]** E aqui eu vou mudar também o comentário para docker. E tem um ponto aqui também muito importante. Eu preciso adicionar aqui também o GitHub repository. Então deixa eu abrir aqui. Pegar lá certinho no action docker pegar aqui o nome certinho é claro que quando você tiver desenvolvendo você vai colocar essas variáveis vai colocar tudo isso aqui na documentação então eu venho aqui github, vou adicionar aqui o repository e aqui eu vou pegar esse cara do GitHub.repository, certo?

**[01:37]** Dessa forma aqui. E aqui o output, mesma coisa, não tem alteração porque vai ser utilizando aqui o comment id então essa simples alteração aqui vai fazer eu executar agora o meu workflow utilizando a action de docker então vem aqui vou alterar vou adicionar aqui action docker e aí beleza vou fazer aqui o commit e o push beleza agora eu vou voltar lá para o repositório e vou abrir aqui uma issue eu vou fazer o seguinte eu vou fechar essas duas aqui na para encher esvaziar e eu vou criar aqui agora a nova isha teste action doc copia aqui coloco na descrição e vou fazer o submit e aí ele agora vai executar vamos ver aqui o resultado se eu botar aqui a execução ele vai criar ali o ambiente ela acertou e olha lá você percebe que ele tá construindo ali a imagem na para depois poder criar o container e aí ele vai adicionar aqui o comentário olha lá beleza executou com sucesso mas você vê que ele passou pela pelo processo de criação aqui da minha imagem se eu for aqui agora na issue, teste action docker, beleza.

**[03:08]** Teste de comentário docker. Então, você agora sabe como criar também uma action utilizando aqui o docker. Mas, de novo, você tem a vantagem que você pode utilizar qualquer código, qualquer framework, você pode montar qualquer tipo de ambiente para executar essa action, mas você tem aí as limitações de que você precisa utilizar um agente de execução baseado em Linux, o seu runner vai ser ambiente Linux, então você vai ter que utilizar o Ubuntu ou seu self-runner baseado em Linux com o doc instalado e você tem esse processo de criação da imagem é claro que você pode utilizar a execução de action baseado em containers como você viu no capítulo sobre containers mas agora você sabe como criar actions utilizando aí as três formas de criação agora no próximo vídeo vamos ver como trabalhar com o versionamento e como escolher a versão da action que a gente vai

---

← [Action Docker](../m17-criando-suas-proprias-actions/dp07-m17-a12-action-docker.md) · [Versionamento de uma Action](../m17-criando-suas-proprias-actions/dp07-m17-a14-versionamento-de-uma-action.md) →
