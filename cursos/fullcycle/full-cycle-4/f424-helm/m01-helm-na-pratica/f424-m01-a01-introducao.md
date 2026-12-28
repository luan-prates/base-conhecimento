---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Helm"
modulo: "Helm na Prática"
aula: 1
titulo: "Introdução"
duracao: "04:54"
status: transcrita
conteudo_id: 19073
video_id: "07e72721-17d5-463a-8cc8-13a130611cbf"
temas: []
---

# Introdução

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Helm](../f424-helm.md) › [Helm na Prática](f424-m01-helm-na-pratica.md)

[Apresentação](../m01-helm-na-pratica/f424-m01-a02-apresentacao.md) →

## Transcrição

**[00:00]** Olá, seja bem-vindo aqui à nossa primeira aula do nosso curso sobre o Helm. No dia a dia de engenharia de software, quando a gente trabalha com Kubernetes, raramente a gente precisa lidar apenas com os arquivos de manifesto, nossos IEMOS files. E conforme a nossa aplicação vai crescendo, passa a gerenciar dezenas de arquivos, tanto para deployments, services, Wiggers, ConfigMaps, ReplicaSets. O desafio real não é apenas criar esses recursos, mas sim como que a gente gerencia e escala ali em diferentes ambientes. Então, quando a gente está falando de desenvolvimento, automação, produção. Então, nessa aula, a gente vai entender por que o Helm se tornou a peça central para resolver essa complexidade de automação dos nossos deploys. Então, passando aqui no nosso slide, o Helm e o Kubernetes...

**[00:53]** Ele basicamente é um gerenciador de pacotes, como a gente viu lá na nossa primeira aula de apresentação, para todo o ecossistema do Kubernetes. Então, quando a gente estiver olhando o uso dele, vamos analisar os benefícios de estar abstraindo essa complexidade do Kubernetes, de a gente estar gerenciando diversos arquivos de IEMs, os arquivos de manifesto. Mas também a gente vai estar se aprofundando ali sobre as limitações que a gente pode estar encontrando. Então, quando a gente pega aqui como exemplo nessa imagem, tanto de um deploy, a gente controla a réplica 7, fica extremamente humoroso a gente ter que ficar gerenciando todos esses arquivos. Então, quando a gente olha para o Helm, ele vai conseguir abstrair tudo isso através de um único arquivo, onde a gente vai estar chamando ele de chart.

**[01:44]** E esse cara vai ser o responsável por estar fazendo toda a configuração do nosso ambiente. E existe uma dúvida recorrente sobre o Helm e o Kustomize, que é o recurso nativo do Kubernetes. Então também a gente vai estar comparando essas habilidades no detalhe e entender quando é a melhor forma de você estar utilizando os templates do Helm e quanto que o Kustomize... ele pode ser uma alternativa viável ou complementar. Então, a gente tem que tomar um pouquinho de cuidado ali com o over-engine. Então, não é simplesmente a gente só enxergar os benefícios do Helm e achar que em todo projeto ele vai fazer sentido. Não, não é assim que funciona. O mundo não é tão lindo e colorido assim. Então, a gente tem que ter esse entendimento do que cada um se encaixa melhor ali no projeto.

**[02:34]** E quando a gente fala aí da instalação e configuração, também a gente não vai perder muito tempo olhando configurações muito complexas. A gente vai passar pela instalação de um ambiente ali totalmente testável e reproduzível aí na sua casa, onde você consiga estar fazendo o nosso laboratório. E também ali a configuração inicial do Helm. Então, a gente vai preparar todo esse terreno. Os repositórios, como que a gente vai estar criando esses charts, como que a gente vai estar versionando. Então isso é muito importante. E, seguindo adiante, para a gente conseguir fechar o nosso módulo, eu vou também estar demonstrando uma arquitetura ali de como o Helm pode, com seus componentes, ser uma chave de interação com as APIs do Kubernetes para gerenciar o que a gente chama de Helm Charts. Então, quando a gente olha para esse diagrama, é importante entender como que ele interage. Então, o client ali do...

**[03:26]** meu cluster vai passar desde o momento da instalação, do upgrade, como que ele vai estar se comunicando com o control plane, com as APIs do Kubernetes, e fazendo a criação do service, das pods, e como que isso aqui vai estar sendo aplicado dentro do nosso cluster, e também como que é essa interação entre enviar um chart, como que é a questão das parametrizações dos valores, a questão das respostas ali e requests que ele vai estar interagindo. Então, entender o Helm ali, como ele mantém o estado das nossas instalações é o que vai dar segurança ao nosso gerenciamento ali, tanto do upgrade quanto do rollback no futuro. Então, por enquanto é isso, essa primeira aula é um pouco mais alto nível e agora a gente vai estar se aprofundando um pouquinho mais sobre os benefícios e limitações do Helm, também como o conceito do Helm e como ele se aplica diretamente com o Kubernetes.

**[04:29]** Vamos falar um pouquinho sobre o Customize e vamos fazer a instalação do nosso ambiente. Então, ter essa base teórica e a técnica consolidada é o que vai ser esse diferencial. Não apenas vai copiar só comandos, mas realmente entender ali o que realmente projeta uma arquitetura escalável. Beleza? Então, a gente vai estar começando com esses conceitos básicos e instalação. E eu te vejo na próxima aula.

---

[Apresentação](../m01-helm-na-pratica/f424-m01-a02-apresentacao.md) →
