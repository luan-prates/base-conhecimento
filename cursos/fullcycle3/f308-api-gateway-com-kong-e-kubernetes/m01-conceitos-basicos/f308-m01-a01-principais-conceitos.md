---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway com Kong e Kubernetes"
modulo: "Conceitos Básicos"
aula: 1
titulo: "Principais conceitos"
duracao: "04:49"
status: transcrita
conteudo_id: 8567
video_id: "3e6c9676-bd0f-4eb6-9c61-411d736bcbd1"
temas: []
---

# Principais conceitos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway com Kong e Kubernetes](../f308-api-gateway-com-kong-e-kubernetes.md) › [Conceitos Básicos](f308-m01-conceitos-basicos.md)

[Kubernetes ingress kong](../m01-conceitos-basicos/f308-m01-a02-kubernetes-ingress-kong.md) →

## Transcrição

**[00:00]** Bom pessoal, a gente vai falar um pouquinho de Kong API Gator, a gente vai relembrar alguns conceitos importantes, esse é o módulo que vai tratar de Kong API Gator dentro do ecossistema de Kubernetes, então a gente vai falar bastante de API Gator, mas antes é importante a gente lembrar os principais conceitos do Kong, então quando a gente fala dos principais elementos que a gente configura no Kong, que são objetos de manipulação do Kong, uma vez que configurados o Kong consegue atuar, são esses os principais, as rotas, os services, os plugins, os consumers, os upstreams e os targets, mas essa figura aqui ela mostra um pouco melhor de como são esses elementos, como é que eles atuam, na verdade é a área de atuação de cada um, então essa figura é importante para quando a gente pegar o objeto do Kong, lembrar do objeto do Kong, fazer a relação com o que ele representa na nossa infraestrutura, no nosso ecossistema, então vamos lá, então quando a gente fala de downstream, quando a gente fala de clientes, do seu API Gator, do Kong API Gator, é o objeto que representa isso no Kong, são os consumers, então toda vez que você vê consumers, tanto no arquivo declarativo, tanto quanto no Kong ou quanto o API de consumers, você vai lembrar ali que são pessoas ou sistemas que vão consumir suas APIs, então consumers está relacionado ao consumo da sua API, já vindo um pouquinho mais para a direita aqui, a gente pode ver a figura representada pelo proxy, que é o Kong API Gator aqui, e a gente vê dois principais

**[01:43]** objetos do Kong, as rotas, então quando a gente fala das rotas, a gente está falando lá do barra API, barra batch, com as configurações, timeout, hostnames, que a gente já viu nas aulas anteriores, e os plugins, os plugins na verdade são os comportamentos que você gostaria de colocar no seu proxy, por exemplo, eu gostaria de colocar características de rate limit, eu vou colocar um plugin de rate limit, como a gente fez nas aulas anteriores, então esses dois objetos aqui, rotas e plugins, na verdade eles atuam mais dentro do runtime ali do Kong, dentro do runtime do Lua, como a gente viu, do OpenREST, então a gente coloca código para executar aí dentro, então rotas e plugins lembre-se de comportamentos de proxy.

**[02:30]** A outra mais para a direita aqui, o último da direita, a gente vai falar de upstream, o upstream na realidade é uma abstração de back-end, de um endereço que o Kong vai fazer o proxy, então, por exemplo, os objetos do Kong relacionados a essa característica de objetos e endereços de rede, são os services, na verdade é uma abstração do seu back-end, por exemplo, eu tenho o back-end de batch, e ele expõe uma API, então eu tenho um service de batch para o Kong aqui, upstream, por exemplo, se você está trabalhando um sistema de DMS, por exemplo, batch.api.com, então você define isso como upstream, e os targets, na real, são os IPs que esse upstream pode ter, os endereços atingíveis desse upstream, então a gente pode entender como upstream é uma abstração de rede para os targets, que de fato é onde está a execução do processo, onde está a execução do seu sistema, lembrando que, em geral, esses casos aqui de upstream e targets, você acaba usando mais quando você está usando a ideia de máquinas virtuais, quando você não está em um ambiente mais containerizado que prover isso, como por exemplo o Kubernetes, prover a abstração de serviços para você, prover a abstração de rede para você, então, no caso que você estiver usando máquinas virtuais, que você estiver usando bare metal, em geral você vai atuar com esses upstream e targets aqui, para você criar a ideia de mapeamento da sua rede, então quando a gente fala dos principais objetos do Kong, que a gente vai atuar, são os consumers,

**[04:12]** as outras, os plugins, os serviços upstream e os targets, é bem importante relembrar esse conteúdo, porque a gente vai falar deles durante o curso, desse módulo, a gente vai usar esses elementos aqui, configurando, lembrando que agora a nossa vida está virada um pouquinho para o ambiente Kubernetes, então a gente vai usar o Kong com APIs e com objetos do Kubernetes, então é bem importante que daqui a pouco a gente vai ver como que a gente configura cada um desses elementos dentro do Kubernetes, então até a próxima pessoal.

---

[Kubernetes ingress kong](../m01-conceitos-basicos/f308-m01-a02-kubernetes-ingress-kong.md) →
