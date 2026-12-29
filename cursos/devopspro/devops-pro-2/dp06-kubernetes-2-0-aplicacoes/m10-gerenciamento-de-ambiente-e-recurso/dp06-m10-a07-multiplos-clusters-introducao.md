---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Ambiente e Recurso"
aula: 7
titulo: "Múltiplos Clusters - Introdução"
duracao: "04:53"
status: transcrita
conteudo_id: 732
video_id: "c2ffefb5-f5fd-4053-92e2-1d2a5b0fbe92"
temas: []
---

# Múltiplos Clusters - Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Ambiente e Recurso](dp06-m10-gerenciamento-de-ambiente-e-recurso.md)

← [Namespace - Objetos Namespaceds](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a06-namespace-objetos-namespaceds.md) · [Múltiplos Clusters - Escolhendo o KubeConfig](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a08-multiplos-clusters-escolhendo-o-kubeconfig.md) →

## Transcrição

**[00:00]** Bom, você já entendeu agora como trabalhar com namespaces no cluster Kubernetes para criar clusters Kubernetes lógicos dentro do seu cluster. Mas, quando a gente trabalha em ambientes mais complexos, quando a gente quer trabalhar com alta disponibilidade das nossas aplicações, trabalhar com diversos microserviços, muitas vezes a gente vai trabalhar, sim, com mais de um cluster Kubernetes também. Tem um cluster Kubernetes, talvez, de homologação, um de produção, de teste, ou até para o contexto dos seus microserviços. É muito comum você ter clusters Kubernetes que servem apenas um setor, uma squad ali da empresa. Então você vai lidar sim com vários clusters Kubernetes e eu agora quero te mostrar como fazer isso. A forma que a gente tem para se comunicar com cluster Kubernetes é definindo a configuração de acesso no kubectl utilizando o kubiconfig, que por padrão fica lá na nossa pasta pessoal no .kub o arquivo de config.

**[01:08]** Mas agora eu quero te mostrar a estrutura desse arquivo e como você vai fazer para incluir vários clusters kubernetes nesse config e também como mudar entre esses clusters utilizando o contexto. Então vamos lá, deixa eu te mostrar aqui a minha tela e eu vou abrir aqui o VS Code, certo? O VS Code ele vai mostrar aqui para mim dois arquivos de configuração. Os arquivos de configuração eles seguem o padrão YAML, então nada mais é do que um arquivo YAML, assim como os arquivos de manifesto e abrindo aqui o arquivo eu tenho algumas informações deixa até tirar aqui pra ficar melhor de visualizar é aqui eu estou trabalhando com um curso internet da dista ouça isso acontece com qualquer coisa que o bernet então você pode fazer um teste e, criando um cluster Kubernetes com o Kind e outro com o K3D.

**[02:06]** Vai ter o mesmo efeito aqui, certo? E o que são essas informações aqui? Aqui, essa primeira informação é em relação ao meu cluster. Aqui, eu tenho as informações dos meus clusters. Quais são os clusters Kubernetes que eu tenho configurado aqui no meu arquivo de configuração, o contexto, que é a combinação do meu usuário e do meu cluster, e aqui no caso eu tenho também o meu usuário. É claro, o certo seria mais ou menos isso aqui, o usuário, aqui o cluster e aí o contexto. O contexto tem nada mais é do que a combinação dos dois. O meu cluster e o usuário para eu poder saber qual cluster que eu vou acessar e qual usuário que eu vou utilizar.

**[02:55]** Então, aqui na configuração do cluster, eu tenho o nome do meu cluster, certo? O nome do cluster Kubernetes que eu estou utilizando. Eu tenho o certificado de autoridade, nada mais é do que o certificado nome do cluster kubernetes que eu estou utilizando eu tenho o certificado de autoridade nada mais é do que o certificado do cluster e aqui o endereço do meu cluster kubernetes qual é o endereço que eu utilizo para acessar o api server do meu cluster ok e aqui no usuário eu tenho o nome do usuário e eu tenho também o token do usuário. E aí combinando o token do usuário mais o certificado aqui do meu cluster, eu consigo acessar o cluster Kubernetes. É claro, eu também tenho que ter um endereço. E aí o contexto vai ser justamente a combinação do cluster e do usuário.

**[03:42]** E é claro, aqui o nome. Eu tenho também aqui a informação do current context. O current context, ele nada mais é do que a definição de qual contexto que eu estou utilizando agora. Qual é a combinação de cluster e usuário que eu estou utilizando nesse momento e que os meus comandos do kubectl vão ser aplicados. Então, quando eu estou lidando com vários clusters Kubernetes, eu tenho que ter várias configurações de cluster, várias configurações aqui de usuários e também várias combinações de contexto. Eu vou ter sempre aqui o current context que vai definir qual que eu estou utilizando nesse momento aqui no caso eu tenho duas configurações, eu tenho duas configurações do kubiconfig uma para um ambiente de produção e outra para um ambiente de homologação então nos próximos vídeos eu vou te mostrar como trabalhar com esses arquivos de forma separada, como combinar esses arquivos e também como fazer a troca de contexto entre os clusters.

---

← [Namespace - Objetos Namespaceds](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a06-namespace-objetos-namespaceds.md) · [Múltiplos Clusters - Escolhendo o KubeConfig](../m10-gerenciamento-de-ambiente-e-recurso/dp06-m10-a08-multiplos-clusters-escolhendo-o-kubeconfig.md) →
