---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Deploy nas Cloud Providers - Codeflix"
modulo: "AWS"
aula: 10
titulo: "EC2 introdução"
duracao: "06:55"
status: transcrita
conteudo_id: 11594
video_id: "ad4474ac-08d5-486d-bb0a-81c27fca0814"
temas: []
---

# EC2 introdução

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Deploy nas Cloud Providers - Codeflix](../f314-deploy-nas-cloud-providers-codeflix.md) › [AWS](f314-m03-aws.md)

← [IAM prática](../m03-aws/f314-m03-a09-iam-pratica.md) · [EC2 Windows](../m03-aws/f314-m03-a11-ec2-windows.md) →

## Transcrição

**[00:00]** Legal, então agora a gente vai falar sobre Elastic Compute Cloud, ou também conhecido como EC2, o serviço de computação da AWS. Basicamente, um serviço de criação de máquinas virtuais da AWS. É interessante o seguinte, a EC2 foi um dos primeiros serviços a serem criados para a AWS, pela AWS, junto ali com o S3, VPC. O EC2 foi um dos primeiros serviços disponibilizados pela AWS. E ele permite a criação de máquinas virtuais no ambiente AWS. Você pode ter máquinas virtuais utilizando a arquitetura x86, que é a arquitetura tradicional, ou a arquitetura de processadores ARM, que é mais próximo das máquinas Mac e também dos nossos celulares.

**[00:50]** Inclusive, é importante te falar aqui que algumas aplicações, inclusive, faz mais sentido você colocar nesses processadores ARM. Por quê? Porque eles são mais baratos e algumas vezes as aplicações rodam até melhor. E junto com essas duas arquiteturas de processadores, eu posso criar máquinas virtuais Windows, Linux e Mac, certo? E um ponto muito importante também é em relação à cobrança das EC2. As máquinas EC2 são cobradas pela AWS para você a cada segundo, mas eu tenho um mínimo de uso de 60 segundos. O que isso significa? Significa que se você criar uma máquina virtual agora, você botou lá um Windows na máquina virtual e criou ela.

**[01:41]** Depois de, sei lá, 30 segundos, você, putz, não era um Windows, eu queria criar uma máquina Linux. E aí você vai lá e tem que recriar essa máquina, excluir a máquina e criar uma nova, você, na verdade, vai ser cobrado 60 segundos e não os 30 segundos que ela ficou no ar, porque tem esse tempo mínimo de utilização. Agora, você foi lá, criou a máquina Linux, utilizou por, sei lá, uma hora. Uma hora cravado. Você vai ser cobrado ali uma hora. Uma hora e um segundo. Uma hora e um segundo que você vai ser cobrado. Então, a EC2 é cobrada por segundo, tendo esse mínimo de 60 segundos, um minuto, certo?

**[02:27]** E você pode criar as suas máquinas EC2 na AWS com acesso público, ou seja, acesso direto à internet ou não. Criar em redes públicas ou privadas, que a gente vai ver logo depois. E é importante o seguinte, as máquinas EC2 têm diversos tipos na AWS. Eu tenho na AWS o tipo de uso geral, que são instâncias tradicionais, vamos dizer assim, tem um equilíbrio entre CPU e memória. Normalmente, para aplicação web, aplicação de uma forma geral, você vai utilizar esse tipo de EC2, certo? Eu tenho também otimizadas para a computação, que são máquinas que já têm ali um foco, tem uma eficiência maior em CPU.

**[03:17]** Então, aplicações que vão ter um consumo maior de CPU, você vai utilizar esse tipo de máquina. Você tem também otimizadas para memória, memória RAM. Então, elas têm um foco ali em utilização de memória RAM, tem ali mais memória RAM do que as outras máquinas. Então, por exemplo, um Redis, que você vai utilizar para cache das suas aplicações. Provavelmente, você vai utilizar um tipo de máquina com foco em memória RAM, porque a gente sabe que o Redis consome muita memória RAM. Eu tenho também para computação acelerada, que é no caso de GPU, máquinas que têm uma placa de vídeo eficiente quando você vai rodar aplicações de machine learning, que precisa de processamento de cálculo de número flutuante.

**[04:07]** Você vai utilizar esse tipo de máquina. Você tem também otimizadas para armazenamento, que são máquinas que exigem um armazenamento maior dos dados. Então, por exemplo, banco de dados. Você tem muito armazenamento de dados num banco de dados. Então, provavelmente, você vai utilizar esse tipo de instância. E eu tenho também otimizações para alta performance, principalmente para aplicações que trabalham muito com simulação, com cargas de aprendizado muito grandes. Você vai utilizar esse tipo de instância. Aqui, no link aqui embaixo, que eu vou colocar também na plataforma, tem aqui a documentação da AWS que explica melhor sobre cada um desses modelos, como é que funciona, e aqui quais são os modelos de instância, tamanho de instância que você pode utilizar.

**[05:02]** E aí tem aqui a largura de banda também da rede. Então, isso tudo é muito importante você analisar antes de criar uma instância. Por quê? Digamos que você vai trabalhar com stream de vídeo. Você precisa de um grande armazenamento e também de uma largura de banda muito grande. Não só de banda de rede, mas também de EBS, que é a parte de armazenamento. Então, é importante você ter aqui isso em mente na hora de você escolher a instância que você vai executar a sua aplicação para você economizar em relação a custos, em relação a cloud, e também ter uma boa performance da aplicação sem comprometer o orçamento, beleza?

**[05:48]** É importante também o seguinte, eu falei lá atrás sobre os modelos de serviços da AWS, do Infrastructure as a Service, o Platform as a Service, o Software as a Service, a Infraestrutura como serviço, a Plataforma como serviço e o Software como serviço. E a EC2, ela entra no modelo de Infraestrutura como serviço. Então, esse modelo de serviço da AWS, o EC2, é um modelo em que você vai ter o máximo de responsabilidade, que você vai tratar realmente como se fosse uma máquina virtual no seu data center, mas o data center está lá na AWS, beleza? É o mais próximo do modelo que a gente tem on-premise, ok?

**[06:37]** Então, agora vamos fazer o seguinte, eu quero mostrar para você como criar máquinas virtuais na AWS de duas formas, ou melhor, utilizando dois sistemas operacionais, utilizando o sistema Windows e o sistema Linux. Então, nós vamos criar aqui duas máquinas virtuais, beleza?

---

← [IAM prática](../m03-aws/f314-m03-a09-iam-pratica.md) · [EC2 Windows](../m03-aws/f314-m03-a11-ec2-windows.md) →
