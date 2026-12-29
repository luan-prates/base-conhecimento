---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps no Azure"
modulo: "Azure Container Registry"
aula: 2
titulo: "Introdução ao Azure Container Registry"
duracao: "07:13"
status: transcrita
conteudo_id: 1169
video_id: "bc739320-d11d-4b97-aa04-6042e7a99a9e"
temas: []
---

# Introdução ao Azure Container Registry

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps no Azure](../dp17-devops-no-azure.md) › [Azure Container Registry](dp17-m04-azure-container-registry.md)

← [Introdução](../m04-azure-container-registry/dp17-m04-a01-introducao.md) · [Criação do Azure Container Registry com Terraform](../m04-azure-container-registry/dp17-m04-a03-criacao-do-azure-container-registry-com-terraform.md) →

## Conteúdo

Valores:

[https://azure.microsoft.com/en-us/pricing/details/container-registry/](https://azure.microsoft.com/en-us/pricing/details/container-registry/)

## Transcrição

**[00:00]** Antes da gente ir para a prática e criar aqui os nossos Azure Container REST, trabalhar com Docker, com Helm, vamos entender direitinho o que é o ACR, o Azure Container REST e os recursos que ele tem aí para oferecer para você utilizar nas suas soluções. Então, para isso, eu vou compartilhar com você a página aqui do ACR. E, como eu disse, o Azure Container Register, ele é o repositório não só de imagens, Docker ou de containers para o Azure. E por que eu digo isso? Porque o Azure Container Register, ele já mostra aqui de cara, ele é um registro para Docker ou para qualquer artefato que implemente o Open Container Initiative Images.

**[00:53]** Ou seja, qualquer imagem ou artefato que seja compatível com o OCI Images, o Open Container Initiative Images, ele vai suportar aqui para ser utilizado. Então, na verdade, é um repositório de artefatos ou CI. Inclusive, ele mostra aqui, ele fala aqui sobre isso. Então, você não vai utilizar o ACR só para imagens Docker, só para imagens de container. Qualquer artefato que seja compatível com o CI vai funcionar. Pô, mas é só isso? Não. Ele tem diversos recursos que também te ajudam no gerenciamento dessas imagens e também na construção dessas imagens. Aqui ele mostra alguns elementos que você pode utilizar aqui.

**[01:44]** Então, imagens docker, Helm, Open Policy Agents, certo? Então, você pode utilizar de diversas formas. Mas, além disso, ele tem aqui outros recursos muito importantes, como, por exemplo, replicação geográfica. O que é isso? Pô, Fabrício, eu tenho um projeto que roda aqui no Brasil e eu tenho também um que roda na Europa então o mesmo projeto roda no Brasil e na Europa e eu quero ter repositórios nos dois lugares isso é a replicação geográfica então você consegue trabalhar com o seu repositório em múltiplas regiões. Aqui, o fato dele trabalhar já com artefatos OCI, você consegue também automatizar o processo de construção da imagem.

**[02:37]** Digamos que você não queira construir a imagem na sua máquina ou numa pipeline, você quer enviar direto para o ACR e ele constrói a imagem e publica você consegue fazer isso você tem níveis de níveis grandes de segurança aqui porque o que conecta ele integra com o Microsoft entra na que a parte de autenticação e controle de acesso do próprio Azure. Então, você tem essa integração aqui com ele. Além disso, você tem suportes a webhook, caso você queira colocar em um evento, assim que tiver lá a sua imagem disponível, tiver construído, você consegue fazer essa integração. E sobre valores, você vai ver aqui que o Azure Container Registry é um serviço bem contra você não tem ali um custo muito alto trabalhando com ele aqui ó a gente pegando aqui vou colocar aqui os Estados Unidos né vou colocar aqui no caso em real ele mostra aqui uma conversão de R$ 5,86.

**[03:46]** Hoje, no momento que eu estou falando aqui, o real está em volta de R$ 6,00. Está um pouquinho mais, um pouquinho menos. Então, a conversão aqui está um pouco menor. Mas, de qualquer forma, é uma aproximação. menor mas de qualquer forma é uma aproximação mas você consegue ver aqui ó que o preço diário do ACR incluindo aqui ó 10 gigas é de mais ou menos ali 97 centavos né menos de um real aqui você consegue armazenar as suas imagens e olha 10 GB dá para bastante coisa se você otimizar a construção das suas imagens aqui no modo standard ele tem aqui uma camada de preço diferente e o premium aqui também ó mas não é só armazenamento tem também aqui ó a parte de webhs. Quantos webhooks você pode configurar no Basic, no Standard e no Premium.

**[04:48]** Além disso, também suporte a replicação geográfica. Ele mostra que você vai pagar por volta de R$10 para cada região que você vai replicar. Então, você vê que não é um custo absurdo. E você pode também pagar por histórias extras, né? Se você passar ali da cota aqui da camada que você está utilizando, você pode pagar aqui, né? Esse valor aqui por dia, né? Para cada giga. Aqui, no caso, é por dia também, é por dia. Então você vai gastar aqui uns 30 reais aqui por dia, por mês. Aqui você vai pagar um pouco mais e aqui você vai pagar quase 300 reais, mais ou menos isso, botando aqui que está uns 10 reais.

**[05:41]** Então, cara, é de boa. Se você pegar a solução como um cara, é de boa. Se você pegar, assim, a solução como um todo, é de boa. Você vai ver que o ACR tem um custo muito pequeno. E, além disso, tem a parte de construção dos containers, ou melhor, das suas imagens. Você pode colocar lá o seu projeto para ser construído e você vai ter aqui, vai pagar 0.00059 segundos, não, centavos por segundo de execução. Então você vê que é um valor que vale a pena o investimento. É muito melhor do que você colocar num serviço de imagem pública, como, por exemplo, o Docker Hub.

**[06:27]** Vale a pena você utilizar o Azure Container Azure, principalmente se você estiver utilizando o Azure de uma forma geral. Então, se você está trabalhando no ambiente Azure, está trabalhando com o AKS ou com o Azure Container Apps, ao invés de você colocar no seu docker hub, colocando sua imagem pública, coloca integrado aqui com o serviço do Azure. Eu recomendo bastante se você tiver utilizando todo o seu ecossistema Azure. Então agora que você entendeu o ACR, quais são os recursos que ele tem e os valores, vamos agora criar aqui na prática os nossos registros. A gente vai criar aqui dois utilizando o Terraform.

---

← [Introdução](../m04-azure-container-registry/dp17-m04-a01-introducao.md) · [Criação do Azure Container Registry com Terraform](../m04-azure-container-registry/dp17-m04-a03-criacao-do-azure-container-registry-com-terraform.md) →
