---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Administração"
modulo: "Kubernetes com Kubeadm - Single Control Plane"
aula: 9
titulo: "Diretório /etc/kubernetes"
duracao: "09:17"
status: transcrita
conteudo_id: 1088
video_id: "84e0b2fd-3bbc-4a0f-8497-96957628bf4d"
temas: []
---

# Diretório /etc/kubernetes

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Administração](../dp16-kubernetes-2-0-administracao.md) › [Kubernetes com Kubeadm - Single Control Plane](dp16-m02-kubernetes-com-kubeadm-single-control.md)

← [Rodando a aplicação](../m02-kubernetes-com-kubeadm-single-control/dp16-m02-a08-rodando-a-aplicacao.md) · [Introdução](../m03-kubernetes-com-kubeadm-ha-etcd-no/dp16-m03-a01-introducao.md) →

## Transcrição

**[00:00]** Agora que a gente tem aqui o Cluster Kubernetes funcional, tá funcionando, a gente fez um teste aqui, fizemos o deploy e funcionou. Vamos entender um pouquinho mais por debaixo dos panos. Se a gente olhar aqui e executar o kubectl get namespace, você vai ver que eu tenho diversos namespaces aqui. aqui. Esse do Tiguera e Calico, o API Server e o System, são referentes ao próprio Calico, a instalação que a gente fez aqui do CNI. Mas, se a gente vir aqui, Cube System e executar Cube CTL get all menos n Cube System, eu vou conseguir ver os principais serviços, os principais processos para gerenciamento do cluster Kubernetes.

**[00:52]** Aqui eu tenho o core DNS para resolução de nomes dentro do cluster Kubernetes, eu falo sobre isso nome do service, domínio do service. Eu tenho aqui o ETCD. Então, você vê que o ETCD está sendo executado aqui no meu control plane. No caso aqui, ele está rodando como um pod. Eu tenho aqui o API server. Eu tenho o controller manager. Eu tenho o kubeproxy, que no caso aqui está sendo executado em cada uma das máquinas, se a gente vir aqui, o getall-n-o-wide, você vai ver aqui que cada um desses pods, deixa eu diminuir aqui um pouquinho para ficar melhor da gente enxergar mas você vai ver aqui ó que cada um desses pods aqui do cubiprox estão sendo executados em máquinas diferentes cada um está sendo executado em uma máquina eu tenho aqui ó o cubi schedule também e aqui eu tenho o deployment o dimon 7 que vai fazer o gerenciamento tudo isso eu falo no kubernetes aplicações então você consegue ver aqui os processos sendo executados o cálculo também que a gente viu antes quando a gente viu lá pelo name Space do cálculo agora vamos ver algumas configurações importantes aqui que eu tenho na minha máquina não é no curso kubernetes, mas na máquina que executa o control plane.

**[02:26]** Se você entrar aqui no diretório barra etc barra Kubernetes, eu tenho vários arquivos e diretórios referentes à configuração do meu Cluster Kubernetes. Aqui, admin.conf, por exemplo, é o meu arquivo de configuração do kubectl desse cluster. Então, se a gente abrir aqui, cat admin.conf, eu tenho exatamente o arquivo que eu utilizei para configurar o meu kubectl. Então, admin.conf é esse arquivo de configuração do kubectl. arquivo de configuração do kubectl eu tenho o kubelet config também o arquivo de configuração para o kubelet se comunicar com o cluster kubernetes eu tenho o controller manager que tem aqui o mesmo objetivo só que é o controller manager para ele se conectar com cluster eu tenho aqui o scheduler que é para fazer a comunicação com do scheduler com o cluster kubernetes eu tenho aqui também o diretório pki que são os certificados é onde tem aqui os certificados do cluster kubernetes então aqui ó você vê todos os certificados e chaves do Cluster Kubernetes, o API Server com ETCD, o API Server com Kubelet, o API Server.

**[03:50]** Eu tenho aqui a autoridade certificadora do Cluster Kubernetes, eu tenho aqui também do ETCD. Então, tudo que é certificado do Cluster Kubernetes fica dentro desse diretório PKI. A gente vai ver depois mais sobre certificados certo agora um outro também muito importante é esse carinha aqui ó é esse diretório manifestes se eu entrar aqui no diretório manifestes você vai ver que eu tenho aqui ó alguns arquivos eAML. Eu tenho aqui o etcd.yaml, eu tenho o kube-api-server.yaml, eu tenho o kube-controller-manager.yaml e o kube-scheduler.yaml. O que é esse diretório manifestos e por que ele é importante na execução e no gerenciamento do cluster Kubernetes?

**[04:42]** Quando a gente está executando os containers no Cluster Kubernetes, quando a gente está criando os pods, os deployments no Cluster Kubernetes, eu vou fazer essa execução, essa criação, utilizando o kubectl apply ou kubectl create e por aí vai. Então, eu estou sempre me comunicando com o API server para poder fazer a criação de um pod, certo? Mas, pô, beleza Fabrício, mas e esses pods que são criados aqui pelo system, né? Se eu vir aqui, kubectl, get, get all, eu boto aqui só get pod, mas que estão lá no Kubisystem, como é que eles são criados se eu não fiz a criação aqui desses componentes do ETCD, do API Server, e como é que eu faço para alterar as configurações, já que se eu alterar aqui, eu vou perder, o meu cluster Kubernetes vai ficar fora do ar. O que acontece? Esses arquivos de manifesto dentro do etcd kubernetes manifestos são arquivos que o kubelet fica olhando dentro desse diretório e ele garante a criação e execução aqui nesse ambiente, no ambiente aqui local então isso significa que esse é tcd aqui que tá sendo executado no control plane e a especificação desse carinha aqui ó desse é tcd aqui. E amo se eu abrir aqui ó é tcd Opa é tcd.yaml, eu tenho a especificação aqui do pod que está em execução e ele vai executar nessa máquina aqui.

**[06:35]** Então sempre que eu quiser executar um pod dentro de um nó específico, eu posso fazer dessa forma. Não é recomendado, tá? A não ser que seja um pod de execução desse caso aqui do control plane. Mas qualquer arquivo de manifesto que eu coloque nesse diretório e tenha especificação de um pod, o Kubelet vai criar aqui para mim. Então, se eu alterar aqui qualquer um desses arquivos, ele vai restartar esse pod, ele vai executar novamente aqui, ele vai destruir e vai executar novamente. Então, dessa forma, a gente consegue fazer algumas alterações no API Server, no ETCD, no Controller Manager, no KubeSchedule e por aí vai.

**[07:21]** Eu altero aqui o manifesto e o Kubelet vai re kubelet ele vai reexecutar, ele vai parar o pod e vai executar aqui novamente pra mostrar pra você isso funcionando eu vou fazer o seguinte, eu vou criar aqui um novo arquivo esse arquivo, esse manifesto ele vai tá aí na documentação vai tá aí embaixo pra você copiar e colar mas eu vou criar aqui um nginx.yaml, certo? E aí beleza, vou criar aqui o arquivo, vou colar aqui o conteúdo e nada mais é do que um pod, tá? Aqui ó, especifiquei aqui um pod, botei o nome de nginx kubelet e estou utilizando aqui a imagem nginx, certo? E aí eu vou salvar aqui e aí em alguns momentos, depois de um tempinho, ele vai estar aqui em execução.

**[08:16]** Já está aqui, nginx kubelet cp. E já criou aqui para mim esse pod. Então eu tenho o pod do nginx que eu criei, do deployment que eu criei. E eu tenho agora aqui mais um que é o que eu especifiquei lá no arquivo, no diretório. Na verdade é tc kubernetes manifest. Se eu alterar aqui, ele vai alterar também. Deixa eu alterar aqui, por exemplo. Eu vou mudar aqui o nome botar aqui ó teste enginex kubrat se eu salvar aqui vamos ver o que ele vai fazer get pode falar e já restartou aqui e tá em execução então toda vez que eu for fazer alguma alteração no API server e nos meus componentes eu vou alterar direto aqui no diretório etc.kubernet.manifest.

**[09:08]** A gente vai ver mais sobre esse diretório, sobre a parte de certificado nos próximos capítulos, mas é importante você já saber disso.

---

← [Rodando a aplicação](../m02-kubernetes-com-kubeadm-single-control/dp16-m02-a08-rodando-a-aplicacao.md) · [Introdução](../m03-kubernetes-com-kubeadm-ha-etcd-no/dp16-m03-a01-introducao.md) →
