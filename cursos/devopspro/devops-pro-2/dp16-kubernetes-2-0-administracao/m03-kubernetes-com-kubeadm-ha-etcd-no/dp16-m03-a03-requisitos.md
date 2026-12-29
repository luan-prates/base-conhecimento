---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Administração"
modulo: "Kubernetes com Kubeadm - HA - ETCD no Control Plane"
aula: 3
titulo: "Requisitos"
duracao: "09:26"
status: transcrita
conteudo_id: 1090
video_id: "99d07d80-2d1c-4435-845b-80b3d50acc23"
temas: []
---

# Requisitos

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Administração](../dp16-kubernetes-2-0-administracao.md) › [Kubernetes com Kubeadm - HA - ETCD no Control Plane](dp16-m03-kubernetes-com-kubeadm-ha-etcd-no.md)

← [Material Complementar](../m03-kubernetes-com-kubeadm-ha-etcd-no/dp16-m03-a02-material-complementar.md) · [Instalação do HAProxy](../m03-kubernetes-com-kubeadm-ha-etcd-no/dp16-m03-a04-instalacao-do-haproxy.md) →

## Transcrição

**[00:00]** Legal, então agora vamos entender aqui os requisitos e a arquitetura do que a gente vai fazer aqui nesse cluster Kubernetes com alta disponibilidade. Como eu disse, ele é muito parecido com o modelo anterior, onde eu tenho ali o control plane e uso o worker nodes, mas eu tenho alguns elementos a mais. Então vamos revisar aqui no diagrama. Eu peguei aqui a arquitetura que eu já mostrei aqui em algumas aulas lá do próprio site lá do Kubernetes e quando nós criamos o cluster Kubernetes anteriormente, como é que funcionava? Eu tinha aqui o control plane, certo? E aqui eu tinha os dois worker nodes. Dessa forma aqui.

**[00:47]** Certo? Aqui. Dessa forma. Os worker nodes. E aqui eles faziam já a comunicação entre si. Certo? Esse foi o modelo que nós fizemos antes. E aí caso o control plane aqui ele caia. O cluster Kubernetes ele vai continuar rodando com que tem mas caso tem alguma alteração ou caso aconteça alguma coisa nada vai ser feito porque eu não tenho control plane para gerenciar nesse modelo aqui com alta disponibilidade você vê que é diferente eu vou ter aqui mais de um control plane, no caso aqui eu vou ter três control planes, mas eu já falei aqui no capítulo de introdução a importância de ter mais do que três control planes, cinco control planes para cima. Quando eu falei lá sobre o algoritmo de Raft, onde ele garante aqui que eu tenho uma tolerância maior a falhas, nesse modelo aqui só com 3, se um control plane cair, já era.

**[01:50]** Se eu tiver 5, aí eu já posso ter 2 ali indisponíveis e por aí vai. Mas, cara, a gente aqui vai trabalhar com 3, que está de bom tamanho, que vai mudar aqui só a fase de adicionar mais de um control plane. Então, está tudo certo. Então nós vamos ter três control planes. Vamos ter os worker nodes. Aqui no caso também vou trabalhar com três worker nodes. E agora a gente vai ter um elemento a mais aqui. A gente vai ter aqui o load balance. E essa caneta aqui não está legal. Vamos botar aqui uma outra cor. Mas eu vou ter aqui... Enfim, não está legal, mas beleza. A gente vai ter aqui o Load Balancer. O Load Balancer vai ser o meu ponto de comunicação com o cluster Kubernetes.

**[02:36]** Ao invés de eu acessar direto o Control Plane, o API Server do control plane, eu vou acessar pelo load balance e o load balance vai fazer para mim o balanceamento de carga e vai gerenciar as chamadas no API Server. Ponto importante aqui, nós vamos trabalhar com esse modelo aqui utilizando o stack de ETCD, ou seja, o ETCD vai estar rodando nos control planes então eu tenho aquele acoplamento maior do etcd com o cluster kubernetes mas eu tenho uma facilidade de gestão aqui do cluster kubernetes é esse modelo aqui é utilizado em boa parte das empresas e também utilizado nas provas de certificação.

**[03:26]** Então, está tudo certo. E aqui, como load balancer, eu vou utilizar o H-Proxy, certo? Eu não vou entrar aqui a fundo em relação ao H-Proxy, mas aqui eu vou utilizar. Poderia utilizar o Nginx? Poderia, mas normalmente a gente utiliza o HProxy, certo? E em relação aos requisitos de máquina e as máquinas que eu vou criar, eu tenho que ter aqui pelo menos 3 control planes, certo? Vou ter aqui o load balance, que vai ser o HProxy, e mais 3 máquinas que vão ser os worker nodes. Então eu vou ter aqui um total de sete máquinas. Eu vou utilizar também aqui no ambiente da DigitalOcean, por ser mais barato, por ser mais simples de criar.

**[04:14]** Recomendo que você faça ali também. Testa depois na AWS, no Azure, se você quiser, ou se você tiver o seu ambiente virtualizado, o seu labs local, também pode fazer sem problema nenhum e aqui eu vou ter os mesmos requisitos que eu tinha no laboratório anterior em relação a rede e tudo mais só pra gente revisar aqui eu vou pegar de novo a documentação então eu vou ter que ter aqui as máquinas com uma configuração, peguei aqui errado o link, não tem problema. Mas eu vou ter aqui as minhas máquinas com pelo menos 2 GB de RAM e 2 VCPUs, aqui no caso do Control Plane. Os Worker Nodes variam, depende do que você vai executar, mas aqui eu vou trabalhar também com 2 GB e 2 VCPUs, você pode colocar algo maior ou menor, eu recomendo mais, menos que isso, não.

**[05:11]** E as máquinas precisam ter comunicação de rede, precisam ter os mesmos nomes diferentes na rede, endereços MAC diferentes também, e tem que ter a comunicação entre si. Lembrando também a parte de firewall, as portas que precisam estar abertas. Abri aqui errado o documento também. Mas aqui lembrando a tabela de portas que eu tenho que ter aqui no firewall. No caso do HProx, eu tenho que ter ali no firewall. No caso do HProx, eu tenho que ter ali a porta, no caso a 6443, que é a porta do API server. Eu vou ter ali o load balance, ele vai bater na 6443 e vai redirecionar ali para o servidor.

**[06:00]** Então, você vai utilizar aqui da mesma forma. Eu poderia fazer uma outra porta e fazer ali o redirecionamento? Poderia, mas aqui não vou fazer isso. A gente vai utilizar aqui a 6443 também. Tem também a parte de rede, os requisitos de rede do cálico, que é o CNI que a gente vai utilizar. Então, todas as regras de rede, de firewall, eu preciso ter implementado aqui também. Em relação a isso, nada muda, as máquinas também nada vai mudar. A única máquina que eu vou fazer diferente aqui vai ser a máquina do H-Proxy. Ela não precisa ter 2 GB ou 2 VCPUs como tem as outras máquinas aqui eu vou colocar 1 GB uma vez CPU e tá tudo certo como eu disse eu criei aqui o meu ambiente na digitalocha então aqui ó eu tenho o cp1 o cp2 o cp3 vão ser as máquinas de control plane eu tenho aqui aqui o WN1, WN2 e WN3 aqui que vão ser os worker nodes, eu tenho o LB que vai ser a minha máquina aqui de load balancer, vai ser aqui o meu H-proxy, certo?

**[07:16]** Como eu disse, não vou entrar aqui muito a fundo no H-proxy, mas eu vou mostrar para você aqui como configurar, ok? HProxy, mas eu vou mostrar para você aqui como configurar. Outro ponto muito importante. Assim como na aula anterior que eu mostrei para você como criar o cluster Kubernetes utilizando o modelo simples, não se prende aqui em relação a comandos que eu vou utilizar. Entende o processo, entende as etapas. Não se liga nesses comandos que eu vou digitar que eu vou copiar aqui e colar porque junto com esse vídeo vai ter também uma apostila aí embaixo com tudo descrito direitinho para você fazer essa instalação com custa Kubernetes utilizando alta disponibilidade e aí só aqui para você, eu estou utilizando aqui o MOBA externo também, lembrando que você tem que ter acesso via SSH também aos servidores.

**[08:13]** Então está aqui, eu vou ter tudo aqui já se comunicando, beleza? Já está tudo comunicando direitinho. Então esses são os requisitos e o setup de ambiente que você vai ter que ter O que a gente vai fazer A partir de agora Quais são as etapas que a gente vai fazer Primeiro eu vou configurar o load balance Eu vou configurar o hproxy Para apontar Para o meu servidor Ou melhor para os meus servidores que vão ser Os control planes Depois a gente vai fazer praticamente Todo o processo que a gente fez antes instalar o container de instalar o clube a DM o cublet e o cubit TL nas máquinas inicializar um cluster kubernetes e o que vai mudar aqui ao invés de antes fazer o join ali dos work no gente vai fazer o join dos control planes então são algumas etapas a mais fazem toda a diferença e a diferença aqui é que você vai ter que ter aqui os hardware a mais você vai ter que ter três control planes e também aqui o load balancer certo então agora que você já sabe os requisitos setou aí o ambiente vamos começar aqui a fazer a criação do nosso cluster kubernetes

---

← [Material Complementar](../m03-kubernetes-com-kubeadm-ha-etcd-no/dp16-m03-a02-material-complementar.md) · [Instalação do HAProxy](../m03-kubernetes-com-kubeadm-ha-etcd-no/dp16-m03-a04-instalacao-do-haproxy.md) →
