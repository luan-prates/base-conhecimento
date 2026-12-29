---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Repositórios Privados"
aula: 2
titulo: "Montando o repositório privado"
duracao: "08:55"
status: transcrita
conteudo_id: 723
video_id: "cd12b4a7-4692-4fbb-8555-8628f6cf6555"
temas: []
---

# Montando o repositório privado

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Repositórios Privados](dp06-m09-repositorios-privados.md)

← [Introdução](../m09-repositorios-privados/dp06-m09-a01-introducao.md) · [Criação das credenciais](../m09-repositorios-privados/dp06-m09-a03-criacao-das-credenciais.md) →

## Transcrição

**[00:00]** Bom, então agora o primeiro passo aqui é criar o nosso repositório privado lá no Docker Hub. Você, por padrão, pode criar qualquer quantidade de repositórios lá no Docker Hub, desde que seja público. Na sua conta gratuita, você pode criar um repositório privado e quando você assina, você pode utilizar quantos você quiser de forma privada. Mas aqui a gente só precisa de um eu vou mostrar aqui pra você como fazer com a conta gratuita então você não precisa investir nada pra fazer aqui essa aula certo então eu vou compartilhar que a minha tela eu já tenho aqui já estou autenticado com o meu usuário aqui fabrício veronês tem aqui o meu repositório com todas as imagens que eu utilizo de forma pública e aí eu vou fazer o seguinte eu vou eu estou indicado com meu usuário aqui Fabrício Veronese tem aqui o meu repositório com todas as imagens que eu utilizo de forma pública e aí eu vou fazer o seguinte eu vou utilizar aqui um repositório que já existe vou utilizar aqui o web color né que a gente já utilizou aqui várias vezes o repositório onde eu tenho a aplicação web com fundo azul e verde, eu vou criar um outro aqui, só que privado.

**[01:07]** Vou criar o webcolorprivi, para criar aqui um repositório de exemplo. É importante o seguinte, eu vou utilizar esse repositório aqui, mas no passo a passo, faz aqui junto comigo, que é provável que depois esse repositório não exista quando você estiver assistindo aqui a aula. Então, faz comigo aqui o passo a passo para você entender como criar um repositório privado no Docker Hub e para você utilizar o seu repositório, beleza? Então, vamos aqui. Eu vou vir aqui em criar repositório e aqui eu tenho a opção para colocar visibilidade. E como você vê, eu tenho aqui ó eu posso utilizar um repositório privado no caso aqui eu não estou utilizando nenhum então vou ver aqui o private e vou fazer aqui a criação desse repositório como eu disse vou criar aqui o web color priv certo e vou criar aqui o meu repositório.

**[02:06]** Então, com ele criado, eu já tenho acesso, eu já posso utilizar ele aqui tranquilamente. Mas, para isso, eu tenho que subir a imagem. Então, eu vou fazer o seguinte. Eu não vou fazer todo o processo de criação da imagem, pegar o código, executar o Docker Build, nada disso. Eu vou simplesmente pegar a imagem WebColor e vou colocar lá no repositório privado as duas imagens, tanto a Blue quanto a Green. Então, eu vou fazer o seguinte, eu vou executar aqui, no caso o Docker e uma GLS. Eu não tenho nenhuma imagem aqui, porque o meu repositório está zerado, o meu Docker está zerado. Então, tá zerado então eu vou executar aqui o docker 1 para baixar a imagem é fabrício veronês barra web color blue opa certo e aí ele vai baixar aqui a imagem na imagem web color blue beleza deixei terminar de baixar aqui vamos lá ok agora eu vou botar aqui o green certo ele vai baixar que a imagem também e agora com as duas imagens aqui na minha máquina docker image ls eu tenho aqui as duas imagens agora a gente vai fazer o seguinte eu vou executar o doc tag na para mudar o nome da minha imagem melhor para adicionar aqui um nome a imagem que vai ser o meu repositório privado para poder subir lá para o repositório. Então, eu vou pegar aqui com as duas imagens, tá? Fabrício Veronese, WebColor, no caso aqui, o Blue.

**[03:52]** Eu vou mudar, deixa eu copiar aqui, né? Para ficar melhor, né? Vou botar aqui o Priv, né? De privado. Vou botar aqui o Blue, certo? E aí, eu vou ter agora a minha imagem com duas tags, né? É a mesma imagem, né? Só que com duas tags, certo? E eu vou fazer a mesma coisa aqui, o green. Vou botar aqui o green. Opa! Faz certo que dá certo. Opa! Faz certo que dá certo, rapaz. Vamos lá. Vou pegar aqui o green também. O blue aqui eu vou trocar pelo green. Certo? Dessa forma. Beleza. Dá um ALS. Tá lá. Agora eu tenho aqui as duas tags. E agora, o que eu vou fazer?

**[04:37]** Eu vou executar o doc push. Para subir aqui para o repositório. Vou botar aqui o blue certo ele vai aqui subir pra mim vai subir lá aqui inclusive ele fala que já existe na a essas leis web colo então isso monta lá na verdade eu acabei de fazer isso Só simplesmente reaproveitei a imagem E vou botar aqui o green Certo? Vamos lá Aí, beleza Está aqui, ó Dock subindo aqui, ó Imagem Beleza Está lá Então, o que vai acontecer aqui? Se eu olhar aqui agora Dar um refresh aqui no meu repositório Olha lá, beleza Eu tenho aqui as duas imagens.

**[05:29]** Agora, só para ter certeza de que está aqui privado realmente, eu vou fazer o seguinte, eu vou pegar aqui docker image ls e vou remover aqui essas imagens aqui todas. Eu vou vir aqui, ó, docker image rm. Botar aqui o "-f", para forçar aqui a exclusão. docker image ls, "-q", executo. Ah lá, ele vai remover aqui para mim. Se eu vir aqui agora, docker image ls, está lá. Eu vou agora fazer o seguinte é eu no caso agora eu tô com meu usuário aqui autenticado no meu usuário do docker hub eu vou fazer o seguinte eu vou executar aqui um docker logout para remover aqui as minhas credenciais certo e aí eu vou fazer aqui o pool da imagem doc pool Fabrício Veronese a poderia pegar aqui ó pegar aqui da própria do próprio repositório deixou limpar aqui copiar aqui e eu vou botar o blue vamos executar olha lá eu não consigo porque eu não tô autenticado Fabrício Veronese webcaller priv não consigo agora se eu vir aqui docker login colocar aqui o meu usuário na colocar aqui a minha senha vamos ver aqui será que a minha senha. Vamos ver aqui.

**[07:06]** Será que é a minha senha mesmo? Ah, foi. Se eu executar aqui de novo... Opa! Docker Push. Ah, não. Botei um Docker Push. Foi isso? Ah, botei um Docker Push, cara. Que viajei. Vamos de novo aqui. Docker Logout. Aqui é o... Ah, docker push não pegar aqui ó vou pegar aqui direto na tag faz certo dá certo né putz brincadeira vamos pegar aqui tags aqui ó comando agora certinho vamos sim agora sim vamos aqui ó docker logout agora vamos ver agora sim deu vamos aqui, docker logout, agora vamos ver, agora sim, deu acesso negado, inclusive a mensagem muda, está vendo, tem que prestar atenção, acontece, então docker access denied sim, Fabrício Veronese Coloco aqui Cadê Ah, minha senha Beleza Tá aqui, ó Logou, beleza, agora se eu colocar Agora sim, ó Ele funciona Então, eu tô com meu repositório agora Privado O webcolor repositório agora privado. O WebColorPriv, ele está privado, eu não vou conseguir utilizar a imagem se eu não tiver autenticado. Então, agora que a gente tem aqui o repositório privado, vamos ver como fazer isso no Kubernetes. Eu tenho duas etapas aqui para fazer.

**[08:43]** Eu tenho que criar uma secret para armazenar as credenciais de autenticação aqui no repositório e eu tenho que mudar isso no manifesto então agora a gente vai ver como fazer isso

---

← [Introdução](../m09-repositorios-privados/dp06-m09-a01-introducao.md) · [Criação das credenciais](../m09-repositorios-privados/dp06-m09-a03-criacao-das-credenciais.md) →
