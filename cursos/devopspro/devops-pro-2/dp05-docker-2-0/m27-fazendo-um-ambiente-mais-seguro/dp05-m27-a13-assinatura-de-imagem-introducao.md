---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Docker 2.0"
modulo: "Fazendo um ambiente mais seguro"
aula: 13
titulo: "Assinatura de Imagem - Introdução"
duracao: "07:35"
status: transcrita
conteudo_id: 604
video_id: "468ed81f-572f-4a3a-82be-5fbba4e072e6"
temas: []
---

# Assinatura de Imagem - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Docker 2.0](../dp05-docker-2-0.md) › [Fazendo um ambiente mais seguro](dp05-m27-fazendo-um-ambiente-mais-seguro.md)

← [Trivy - Inventário de softwares instalados (SBOM)](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a12-trivy-inventario-de-softwares-instalados-sbom.md) · [****Cosign - Gerando par de Chaves****](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a14-cosign-gerando-par-de-chaves.md) →

## Conteúdo

Página da SigStore:
 https://docs.sigstore.dev/signing/quickstart/

## Transcrição

**[00:00]** Agora você já sabe como fazer verificação de segurança da sua imagem em relação à vulnerabilidade, fazer inventário dos seus pacotes, verificar o que tem instalado, o que está rodando em cada imagem, em cada container. Agora eu vou falar sobre um assunto que também está relacionado à segurança. Como é que você garante que a imagem que está sendo executada no seu ambiente de homologação, de produção, de desenvolvimento, enfim, que está rodando no seu ambiente, foi realmente construída por você? E aí? Você deve estar pensando assim, ah, pô, Fabrício, eu vejo lá pela minha tag, pelo namespace, pelo repositório, pela versão, dá pra saber. Pô, tá ali, eu defini isso, subi lá pro repositório, cara, aquela imagem foi feita por mim.

**[00:58]** Mas será que realmente acontece isso? Imagina esse cenário aqui. Imagina o cenário onde você tem aqui o seu ambiente, ambiente de execução, certo? Você tem aqui o seu ambiente de execução e aí você tem aqui você, você aqui, sua máquina, sua máquina. Deixa eu até... Ih, botei aqui errado. Mas sua máquina está aqui, Deixa eu até... Ih, botei aqui errado. Mas sua máquina está aqui. Deixa eu diminuir aqui um pouquinho. Você tem aqui a sua máquina. E aqui a gente tem o seu registro, o registro da empresa. Vou botar aqui doc registro. Eu contei registro. Enfim, pode ser o seu registro rodando na AWS, no Azure, em qualquer lugar.

**[01:46]** Vou até colocar aqui cores diferentes. Vou colocar aqui um pouquinho diferente, fazer uma firula. E, cara, como é que vai ser o processo de construção quando você vai colocar lá para construir a imagem e executar num container? Você vai pegar aqui a imagem, a imagem que você construiu, e vai construir aqui a imagem da maneira que a gente viu aqui, com docker build e tal. Essa imagem vai para o docker registry, e do docker registry vai ser executada no ambiente. Aí, beleza. Vamos supor que eu coloquei aqui a imagem sei lá kubedev.io barra imagem é a imagem qualquer vou botar aqui xpto vou botar aqui xpto v1 essa aqui é a imagem que você acabou de criar, colocou no Docker REST, botou no ambiente de execução e beleza.

**[02:49]** Agora, vamos supor o seguinte, vamos supor que você tem aí alguém da equipe que, cara, não está com boas intenções, sei lá, acabou de ser mandado embora, ou então está, meu irmão, está com o F ligado, ou realmente quer causar um caos ali na empresa porque está afim. A gente sabe que isso acontece. Isso não é legal, mas a gente sabe que acontece e a gente tem que se prevenir em relação a isso. Aí vamos supor que esse profissional que é interno tem ali todos os acessos necessários para rodar a imagem, pegue ali, simplesmente, e faça, ou então consiga as credenciais de acesso do repositório, pegue ali na máquina dele, aqui no ambiente dele, máquina XPTO, e faça ali a construção da mesma imagem aqui, ou melhor, não da mesma imagem, mas a imagem com o mesmo nome que você definiu, né?

**[03:54]** A pessoa tem acesso lá ao repositório, né? Porque tem ali as credenciais, conseguiu de alguma forma, colocou essa mesma imagem lá no hash depois que você construiu a sua imagem. Só que essa imagem aqui que ele criou, que ela criou, está ali com um código malicioso, está minerando Bitcoin, enfim. Tem algo que não deveria estar lá. Se você colocar para executar aqui no seu ambiente vai ser essa imagem aqui que vai ser a bola da vez e que vai ser executado no ambiente e não vai ter como garantir que essa imagem foi construída por você ou não certo isso aqui é um problema de segurança sério a fabrício mas isso não acontece brother acontece sim já passei por alguns casos em que tinha esse problema de segurança de pessoas tentando colocar algo que não deveria no ambiente de produção então isso acontece sim isso daí é mais comum do que você imagina.

**[05:06]** Então, esse tipo de coisa você tem que prevenir. E aí que entra um recurso fantástico, que é a assinatura de imagem. O que acontece? Toda vez que você criar uma imagem, você vai assinar essa imagem como é que você vai fazer isso você vai criar um par de chaves bem parecido ali com um acesso SSH você vai ter aqui é um key pair onde você vai ter uma chave com a externa com final.key na com o final .key, e você vai ter uma outra chave aqui com o final .pub.

**[05:57]** E aí, quando você assinar a sua imagem, você vai adicionar essa chave .key na imagem, você vai subir a imagem e a assinatura e aí dessa forma você só vai executar no seu ambiente de execução de containers, no seu Kubernetes, no seu Docker, enfim, caso a imagem seja assinada. Por quê? Aí, dessa forma, esse tipo aqui de manobra de alguém mal intencionado não vai acontecer. Por quê? Porque por mais que esse profissional, essa pessoa tenha acesso ao repositório, ela não tem acesso às suas chaves. E aí você garante que realmente você que construiu aquela imagem.

**[06:45]** Como se fosse a assinatura de um contrato. Você pode considerar da mesma forma. E aí, para fazer isso, nós temos a ferramenta fantástica que é o Cosign. O Cosign é um projeto da Sign Store, onde você tem aqui diversos projetos para garantir segurança no seu ambiente de containers. E o Cosign é um deles, onde você consegue assinar a sua imagem. Eu vou colocar o link aqui do projeto aí embaixo, certo? Para você verificar. Mas a gente vai ver como fazer esse processo aqui na prática a partir do próximo vídeo. Então vamos lá aprender como fazer a assinatura da imagem para garantir que isso aqui não aconteça.

---

← [Trivy - Inventário de softwares instalados (SBOM)](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a12-trivy-inventario-de-softwares-instalados-sbom.md) · [****Cosign - Gerando par de Chaves****](../m27-fazendo-um-ambiente-mais-seguro/dp05-m27-a14-cosign-gerando-par-de-chaves.md) →
