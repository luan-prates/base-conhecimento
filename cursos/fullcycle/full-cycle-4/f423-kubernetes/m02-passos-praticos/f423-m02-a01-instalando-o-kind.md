---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Passos práticos"
aula: 1
titulo: "Instalando o KIND"
duracao: "02:39"
status: transcrita
conteudo_id: 17760
video_id: "fbda0d27-566c-47cb-b085-ab5b598035dd"
temas: []
---

# Instalando o KIND

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Passos práticos](f423-m02-passos-praticos.md)

← [K8S](../m01-introducao/f423-m01-a05-k8s.md) · [O Famoso KUBECTL](../m02-passos-praticos/f423-m02-a02-o-famoso-kubectl.md) →

## Transcrição

**[00:00]** Então agora o que a gente precisa fazer? Você pode utilizar alguma ferramenta online para rodar seu projeto aqui, para fazer nosso laboratório, porém você vai ter custos. Então, por exemplo, a gente utilizou o GKE da GCP, com o EKS da AWS, mas você vai ter custos. Então, para esse momento, como você vai ter laboratórios práticos, você vai fazer coisas, vai errar, é importante você não gastar. Se você quiser, fique à vontade, obviamente. Mas... Para esse momento, eu recomendo que você utilize alguma ferramenta gratuita, como por exemplo, o Minikube, que é muito famoso, foi utilizado por muitos anos, e a minha favorita, que hoje talvez seja até mais popular, não tem dados sobre isso, qual que é mais popular, mas eu gosto bastante desse. Então eu vou utilizar o Kind para este nosso treinamento aqui. Beleza.

**[00:49]** O Kind é bem fácil de utilizar. Eu gosto muito dele, pra gente trabalhar com clusters, multi-clusters, enfim, você pode mudar de contextos. Ele é realmente muito útil. Então é importante você ter aqui uma ferramenta, seja o Docker, o Docker, sei lá, não precisa ter o teu Docker Desktop consumindo muito recurso computacional. Você tem o Docker, o Podman, o Podman eu acho ele muito bom. Tem alguns pequenos probleminhas ali, mas nada que atrapalhe você utilizar o Podman. O Podman, inclusive, ele é mais leve do que a própria interface do Docker. Ou essa outra ferramenta aqui, o Podman. Beleza. No meu caso aqui eu vou utilizar o Docker, mas eu tenho um pod instalado aqui também. Então, tanto faz qual você tem aí para gerenciar containers. E a gente pode fazer a instalação dele. Então, ele mostra como que você faz a instalação. Então, você pode fazer a instalação independente do seu sistema operacional.

**[01:38]** Certo? Para quem está no Mac, é que eles sugerem que você faça a instalação com Go. Então, se você quiser a instalação com Go, você precisa, obviamente, ter o Go instalado. Para quem está no Mac aqui, basta simplesmente digitar um comando: 'brew install kind'. Só isso e nada mais. Para quem está no Windows, usando Chocolatey, basta esse comando. E está aqui para outros sistemas operacionais também, para o Windows, Mac, Linux. Então, tem tudo aqui muito bem documentado. Lembrando que o site é esse aqui, o Kind. Se você não achar esse site, simplesmente pesquise Kind, digitando o S no Google e você vai chegar até ele aqui. Então, com isso você faz a instalação do Kind. Uma vez que você tem o Kind, você vem aqui no seu terminal. E você tem aqui o comando do Docker disponível.

**[02:28]** Então é importante que você tenha um Docker aqui rodando. Ou o Podman também. Então, com isso a gente vai conseguir fazer o nosso laboratório. Beleza?

---

← [K8S](../m01-introducao/f423-m01-a05-k8s.md) · [O Famoso KUBECTL](../m02-passos-praticos/f423-m02-a02-o-famoso-kubectl.md) →
