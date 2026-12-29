---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps no Azure"
modulo: "Remote State"
aula: 1
titulo: "Introdução"
duracao: "05:08"
status: transcrita
conteudo_id: 1164
video_id: "947f1067-2430-4395-813c-af07714849ff"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps no Azure](../dp17-devops-no-azure.md) › [Remote State](dp17-m03-remote-state.md)

← [Security Group](../m02-redes-e-maquinas-virtuais/dp17-m02-a06-security-group.md) · [Como criar um Storage Account](../m03-remote-state/dp17-m03-a02-como-criar-um-storage-account.md) →

## Conteúdo

Terraform Backend:

[https://developer.hashicorp.com/terraform/language/backend/azurerm](https://developer.hashicorp.com/terraform/language/backend/azurerm)

Valores do blob storage:

[https://azure.microsoft.com/en-us/pricing/details/storage/blobs/](https://azure.microsoft.com/en-us/pricing/details/storage/blobs/)

## Transcrição

**[00:00]** Fala aí, beleza? Seja bem-vindo, seja bem-vinda a mais esse nosso capítulo aqui do curso de DevOps no Azure. E esse capítulo aqui, ele é dedicado para apresentar para você um serviço de storage do Azure, como armazenar arquivos no Azure. E não só isso, mas eu vou te mostrar como integrar esse serviço com o Terraform, para você armazenar o estado, ou seja, armazenar as informações do seu projeto Terraform de forma remota no Azure, sem se preocupar com o arquivo TF State na sua máquina, certo? E como é que eu vou fazer isso? Qual serviço eu vou utilizar para isso? Vai ser o serviço Azure Bob Storage, o serviço de armazenamento de objetos do Azure.

**[00:49]** E aí você pode estar pensando, pô, Fabrício, o que é um objeto? O que é essa parada de armazenamento de objetos? Um objeto nada mais é do que uma imagem, um documento, um vídeo, um arquivo de áudio, um backup, caso você esteja fazendo ali um backup arquivo de log qualquer arquivo que você queira armazenar de forma remota no Azure você pode utilizar o blog stories para isso porque cada arquivo seu vai ser considerado um objeto. E a vantagem do uso do Blob Storage é que você consegue acessar esses arquivos via HTTP ou HTTPS e também pode integrar com as suas aplicações.

**[01:36]** Comparando com outros serviços de cloud, ele tem ali o mesmo papel que o S3 da AWS. Então, se você já conhece o S3, aqui o Blob Storage tem o mesmo papel. Mas, diferente do S3, o Azure Blob Storage tem também a sua arquitetura e os seus componentes. Quando você vai criar um serviço do Blob Storage para armazenar os seus objetos você vai criar o Stories de account a poder criar aí a sua conta de armazenamento depois você vai criar o container e dentro do container você vai armazenar os arquivos como se você tivesse criando uma bucket no S3. E o Azure Web Storage, ele tem também boa parte das vantagens do S3 em relação à AWS.

**[02:31]** Você tem replicação geográfica, você tem alta disponibilidade, você vai pagando conforme o armazenamento, conforme você vai aumentando o armazenamento, você vai pagando mais, então a cobrança é progressiva. E para você ter uma ideia em relação a valores, eu peguei aqui o arquivo, certo? Onde tem a precificação do Blob Stories, deixa eu compartilhar aqui. Ele está carregando aqui a página, beleza? E a gente consegue ver a tabela de preços do Blob Stories. Você vê aqui que ele tem duas categorias, ele tem o Standard e também o Premium e aí você vê que o Premium tem uma latência menor, ele tem uma otimização em relação a transações e por aí vai.

**[03:21]** E aqui você tem a tabela de preços que você vai pagar. E aí tem aqui, ó, os primeiros terabytes, quanto custa, ó, mais ou menos aqui, 88 centavos por giga, né, por giga, então você vê que, cara, é muito barato, né, em relação ao armazenamento, né, isso aqui é em relação ao mês, então você vê que o armazenamento aqui vale muito a pena, você tem em relação à capacidade reservada.

**[04:07]** Enfim, tem aqui a parte de transferência de dados, porque você também paga pela transferência dos dados. Mas enfim, é importante você ver aqui o link, vai estar aí embaixo, no vídeo da plataforma, para você dar uma olhada aqui e entender os modelos de cobranças, valores e quanto você vai pagar aqui utilizando o Blob Stories. Mas ele é um serviço bem barato, certo? Então, agora que você entendeu aqui o que é o Blob Stories, mais ou menos como é que ele funciona, os objetivos dele e que dá pra trabalhar com ele integrado com o Terraform para armazenar os estados, vamos fazer aqui na prática a criação do nosso blob storage, do nosso container, para poder colocar lá o arquivo de estado do Terraform e não se preocupar mais com o armazenamento local e poder trabalhar de uma forma colaborativa com o Terraform e o Azure.

---

← [Security Group](../m02-redes-e-maquinas-virtuais/dp17-m02-a06-security-group.md) · [Como criar um Storage Account](../m03-remote-state/dp17-m03-a02-como-criar-um-storage-account.md) →
