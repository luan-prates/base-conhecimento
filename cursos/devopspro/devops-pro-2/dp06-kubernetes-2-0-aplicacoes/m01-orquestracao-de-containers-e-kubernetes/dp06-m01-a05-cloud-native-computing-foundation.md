---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Orquestração de Containers e Kubernetes"
aula: 5
titulo: "Cloud Native Computing Foundation"
duracao: "14:35"
status: transcrita
conteudo_id: 627
video_id: "7326da7a-f8e0-44fb-bda8-c0f9e86fa995"
temas: []
---

# Cloud Native Computing Foundation

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Orquestração de Containers e Kubernetes](dp06-m01-orquestracao-de-containers-e-kubernetes.md)

← [VMs x Kubernetes](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a04-vms-x-kubernetes.md) · [Arquitetura do Kubernetes](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a06-arquitetura-do-kubernetes.md) →

## Conteúdo

CNCF Landscape
 https://landscape.cncf.io/

 Certified Kubernetes Software Conformance
 https://www.cncf.io/training/certification/software-conformance

Certified Kubernetes Application Developer (CKAD)
 https://www.cncf.io/training/certification/ckad

Certified Kubernetes Administrator (CKA)
 https://www.cncf.io/training/certification/cka

 Certified Kubernetes Security Specialist (CKS)
 https://www.cncf.io/training/certification/cks

 Kubecon
 https://www.cncf.io/kubecon-cloudnativecon-events

 KCD Brasil
 https://community.cncf.io/kcd-brasil

## Transcrição

**[00:00]** Antes da gente continuar aqui a falar sobre o Kubernetes, eu quero bater um papo com você sobre a CNCF, a Cloud Native Computing Foundation. Eu já falei antes, quando estava falando sobre o Kubernetes, que a Cloud Native Computing Foundation é uma fundação que está abaixo da Linux Foundation, que cuida de diversos projetos com foco em arquiteturas e soluções de cloud, de cloud native, nativas para a nuvem. Aplicações, soluções e aplicações que são criadas já prontas para rodar no ambiente de cloud. E por que é importante você saber sobre a existência da CNCF e sobre como você pode utilizar ela para se aperfeiçoar, para você se atualizar e entender mais sobre outras ferramentas e arquiteturas.

**[00:54]** Porque no site da CNCF, que eu estou mostrando aqui para você agora, eu tenho não só os projetos, que a gente vai ver daqui a pouquinho, mas eu tenho também aqui os radares de tecnologia, onde ele mostra diversos segmentos de tecnologia, como por exemplo, DevSecOps, gerenciamento de múltiplos clusters, gerenciamento de uso, de teste e adoção em relação ao mercado. Quais que eles recomendam que você utilize, que você adote ou que você, pelo menos, teste.

**[01:39]** Então, vale muito a pena você acompanhar esse radar aqui da CNCF e também tem, e aí o ponto mais importante até mais do que o radar, são os projetos que fazem parte aqui da CNCF. Se você olhar aqui, são diversos projetos que fazem parte aqui da CNCF. Eu tenho projetos para definição e construção de aplicações. Eu tenho para Continuous Integration e Delivery. Eu tenho para Streaming e Mensageria. Eu tenho para Banco de Dados. Eu tenho para Scheduling e Orquestração. Service Mesh. Então, se você quiser criar uma solução, uma arquitetura baseada em elementos de cloud, uma solução, uma arquitetura baseada em elementos de cloud, em elementos de nuvem, e você quiser algo que rode em qualquer plataforma, que seja open source, e que você não tenha problema na hora de migrar de um cloud provider para o outro, que você não tenha problemas de locking, faz muito sentido você não só conhecer o landscape da Sense7, mas também você utilizar como base de consulta.

**[02:48]** Por exemplo, eu estou aqui com um requisito de um projeto e eu preciso de um API Gateway. Puts, cara, eu tenho diversas soluções de API Gateway em cada Cloud Provider, ou melhor, tem ali a solução de gerenciamento de API Gateway para cada Cloud provider na AWS tem um no Azure tem outro e por aí vai mas cara eu quero ter uma solução agnóstica que rode em diversos Cloud providers porque a minha solução tem que ser multi Cloud não tem problema você pode entrar aqui no landscape da CNCF consultar aqui a parte de API Gateway e ver as opções que você tem. E aí, cara, você como um bom arquiteto, uma boa arquiteta de soluções, um bom profissional DevOps, SRE e tal, você vai pegar aqui algumas ferramentas, você vai levantar o funcionamento de cada uma delas e fazer ali uma POC, uma prova de conceito para testar e ver se vai atender as necessidades antes de começar a criar um plano de adoção, de implementação.

**[03:53]** Então, aqui ajuda muito, cara. Isso aqui ajuda realmente bastante. Eu sou muito fã dos projetos, assim, da ideia da CNCF. Eu utilizo muito aqui para a base de consulta é para soluções que eu desenvolvo para laboratórios que eu vou montar para aulas que eu dou aqui pra vocês conteúdos no youtube tal então recomendo muito que vocês utilizem esse cara aqui consultem sempre vejo é quer dizer que você vai conhecer todas essas ferramentas aqui? Cara, impossível. Eu não conheço ninguém que conhece aqui todas essas soluções, que já tem utilizado tudo. Sempre tem aqui alguma novidade. Mas utilizar como base de consulta, ou então você ouviu falar sobre uma ferramenta, vir aqui e dar uma olhada é vale muito a pena e um ponto também muito importante é que cada projeto aqui ele tem o seu grau de maturidade na cncf por exemplo se você olhar aqui eu tenho por exemplo aqui o kubernetes o kubernetes ele tá aqui ó como deixa eu tentar dar um zoom aqui o kubernetes ele tá aqui como um projeto graduado.

**[05:05]** Você vê que o Crossplane, que é uma solução de infraestrutura como código que roda no Kubernetes, ele também está aqui no landscape, mas ele está como incubado. E a gente vê aqui, deixa eu ver se eu acho aqui algum que esteja em sandbox. Deixa eu ver aqui. Deixa eu ver aqui. Deixa eu ver. Cadê? Por acaso, eu não estou achando aqui nenhum. Mas vamos ver. Aqui, ó. Esse KO aqui, ele está aqui como sandbox. Então, o que quer dizer cada um desses caras? Graduado, incubado e sandbox. É o nível de maturidade do projeto. Sandbox é aquele projeto que está como experimental, que ainda não é amplamente utilizado pelas empresas, testado ali em produção, rodando realmente num ambiente confiável.

**[05:59]** Esse cara, se você for adotar, se você for utilizar como solução, você pode, mas você for adotar, se você for utilizar como solução, você pode, mas você tem que entender que ele está com um grau de maturidade ainda como iniciante. Vamos dizer assim, ele é um projeto júnior, vamos dizer assim. Por ele ser júnior não quer dizer que ele é ruim. Você pode utilizar aqui numa boa, mas tem que tomar aqui os devidos cuidados, porque principalmente nesses casos ele pode mudar muito a implementação, o modo que é declarado ali as ferramentas, o modo de utilizar de uma versão para outra, porque ele ainda não está estável. E já projeto incubado, são projetos usados com sucesso em ambiente de produção e por pequenas empresas.

**[06:49]** Não por pequenas empresas, mas por um número pequeno de empresas. E já quando a gente fala sobre um projeto graduado, ele já é estável e é amplamente utilizado pelas empresas, você pode utilizar em produção sem problema nenhum, e aí a gente tem aqui o Kubernetes tem aqui o KEDA tem aqui, deixa eu ver outro aqui, deixa eu ver aqui tem o Helm tem aqui diversas soluções, o Argo CD, tem diversas soluções aqui da CNCF mas além de ferramentas aqui que a CNCF gerencia, que a CNCF cuida, nós temos também as certificações. Boa parte dessas ferramentas aqui, elas, boa parte delas, não, mas as principais mas as principais ferramentas elas tem ali as suas certificações que são gerenciadas, aplicadas pela CNCF eu vou focar aqui só na de Kubernetes a primeira certificação aqui não afeta muito a gente, afeta empresas que tem ali uma solução de Kubernetes que é Certified Kubernetes Software Conformance.

**[08:07]** Essa certificação aqui, certificado, significa que a distribuição Kubernetes que tem essa certificação, ela segue os padrões de uso de API e de comandos da CNCF. Isso significa que é um Kubernetes padrão homologado pela CNCF. Ou seja, todo o comportamento definido ou esperado de um Kubernetes da CNCF, que é um Kubernetes vanilla, vamos dizer assim, ele vai ser seguido. O modo de executar o kubectl, o modo de chamar uma API, a estrutura de API, claro, levando em consideração a versão do Kubernetes, ele é seguido. Então, quando a gente pensa em portabilidade de uma aplicação, de um cluster Kubernetes para o outro, ter esse certificado de conformidade do Kubernetes garante que cada cluster Kubernetes vai ter o mesmo comportamento.

**[09:08]** Não importa se está rodando na AWS, se está rodando no Azure, se está rodando no Google. Esses clusters, se eles têm esse certificado, ele vai ter o mesmo funcionamento. Você vai aproveitar todo o seu conhecimento de Kubernetes, não importa onde ele esteja sendo executado. Então, procure sempre ver se o Kubernetes que você está utilizando é certificado. Se, inclusive, você quiser ver aqui no dashboard, no landscape da CNCF, eu tenho aqui, deixa eu ver aqui ó provider certifyers Kubernetes hosted na empresas que hospedam Kubernetes aí tem a AWS Alibaba e por aí vai se você quiser ver aqui ó é providers de Kubernetes certificados tem aqui também inclusive tem aqui o que nós vamos utilizar aqui Um, dois que a gente vai utilizar aqui no curso de Kubernetes Deixa eu ver aqui Cadê, cadê, cadê, cadê?

**[10:16]** Deixa eu procurar, ver se eu acho aqui, por exemplo, o Minikube Ah, está aqui, distribuições de Kubernetes Estava vendo aqui no lugar errado K3S é uma opção que você pode utilizar cadê aqui o minikube, cadê, cadê, cadê bom, enfim ele está por aqui, está aqui em algum lugar porque é muita coisa aqui para visualizar deixa eu ver se tem, ah, está aqui tem como buscar aqui, minik cube aqui ó eu tenho aqui ó solução de kubernetes então consigo ver aqui é quais opções de kubernetes que eu posso utilizar certo e você pode procurar aqui ver se é certificado ou não. Mas todos que a gente vai utilizar aqui têm o certificado, vão ter ali o mesmo comportamento.

**[11:08]** Certo? Além disso, eu tenho as certificações que já são voltadas para nós, profissionais, que é o Certified Kubernetes Application Developer, o CKA, que esse aqui é focado para quem trabalha com desenvolvimento de aplicações e quer ser capaz de criar soluções baseadas, ou melhor, criar aplicações que podem ser executadas corretamente no Kubernetes. Esse profissional certificado com o CK, ele tem essa capacidade de colocar aplicações para rodar no ambiente Kubernetes. Esse aqui, por exemplo, é o foco do Kubernetes Aplicações, o curso que você está assistindo agora. É você se preparar para a CKA, para você ser capaz de rodar aplicações no ambiente Kubernetes.

**[11:58]** Além disso, eu tenho a CKA, ou melhor, esse aqui é a CKA-D, de Developers, e esse aqui é a CKAD de developers esse aqui é a CKA que é o administrator para profissionais de administração do cluster Kubernetes, um gerenciar um cluster Kubernetes esse aqui é mais voltado para profissionais que tem um skill de infraestrutura o conteúdo dessa certificação vai estar no Kubernetes administração e eu tenho aqui o de segurança, que é voltado para segurança do cluster Kubernetes. E aí o conteúdo desse aqui vai estar um pouco na administração, um pouco aqui na aplicação, porque é voltado para segurança e segurança é uma responsabilidade em comum de quem trabalha com desenvolvimento, quem trabalha com infraestrutura, quem trabalha com DevOps e por aí vai, certo?

**[12:50]** E além das certificações e dos projetos, nós temos também os eventos. Existe a Kubicon e a Cloud Native, que são eventos internacionais que acontecem todo ano. Aqui, 2023 foi na Europaa 2024 vai ser em paris vai ter também ó nos estados unidos então é esse evento aqui inclusive tem transmissão online vale muito a pena você assistir se você puder ir presencialmente, cara, fantástico, você tem network, conhecer as pessoas ali envolvidas nos projetos, pô, vale muito a pena. E existe também o KCD, que é o Kubernetes Community Day, que são eventos organizados pela comunidade em diversos pontos do mundo.

**[13:40]** E existe, claro, o KCD Brasil, que é o Kubernetes Community Day Brasil. Inclusive, no momento que eu estou gravando aqui, vai rolar um Kubernetes Community Day em São Paulo, aqui no Brasil. E eu vou estar lá. Você provavelmente pode estar assistindo depois, mas existe, fica por dentro. Todos os links da CNCF que eu falei aqui, eu vou colocar aí embaixo para vocês ficarem ligados. Então, além de conhecer aqui a CNCF, verificar as ferramentas que fazem parte aqui do Landscape, vale muito a pena você acompanhar aqui o blog deles e ver aqui os posts. Eles fazem sempre entrevistas aqui com profissionais, falam sobre ferramentas, tendências.

**[14:30]** Então, cara, é um lugar que eu recomendo que você acompanhe.

---

← [VMs x Kubernetes](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a04-vms-x-kubernetes.md) · [Arquitetura do Kubernetes](../m01-orquestracao-de-containers-e-kubernetes/dp06-m01-a06-arquitetura-do-kubernetes.md) →
