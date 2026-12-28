---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Service Mesh com Istio"
modulo: "Instalação"
aula: 1
titulo: "Sobre o processo de instalação"
duracao: "02:00"
status: transcrita
conteudo_id: 7043
video_id: "3bd477e1-b9ce-4df0-9d33-2b31c63faa14"
temas: []
---

# Sobre o processo de instalação

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Service Mesh com Istio](../f306-service-mesh-com-istio.md) › [Instalação](f306-m03-instalacao.md)

← [Código-fonte](../m02-codigo-fonte/f306-m02-a01-codigo-fonte.md) · [Instalando k3d](../m03-instalacao/f306-m03-a02-instalando-k3d.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora chegou uma grande hora pra gente, porque a gente vai instalar o Istio e a gente vai, no final das contas, começar a entender todo esse ecossistema na prática. Uma outra coisa bem interessante aí, em relação a tudo isso, é que você vai poder instalar o Istio no seu computador. Você não vai ficar dependente de ter que entrar em uma Google Cloud, no GKE ou no AKS, ou qualquer coisa desse tipo. Você vai poder rodar aí na sua máquina, utilizando um Kubernetes local. No módulo de Kubernetes, especificamente, a gente trabalhou com o Kind, mas no caso aqui do Istio, eu vou recomendar que você trabalhe com outro cara, por dois motivos, no final das contas.

**[00:51]** O motivo número 1 é porque você vai aprender uma nova tecnologia, um outro cara que vai poder te ajudar no dia a dia, ali, a trabalhar com Kubernetes local. E um outro motivo também, é que muitas vezes, nesse nosso caso, a gente vai querer acessar ali a exposição do container no nosso computador, pra gente conseguir ter alguns resultados. E nesse caso aí, tem um camarada que vai nos ajudar bastante, ele acaba sendo mais fácil de utilizar do que o Kind, que é um camarada chamado de K3D. O K3D é uma tecnologia fantástica, basicamente, ele funciona como um wrapper, uma versão simples pra você conseguir rodar aí na sua máquina. Ele é baseado no K3S, que é uma versão minimalista do Kubernetes, feita pela galera do Rancher. Então, no nosso próximo vídeo, adivinha o que a gente vai fazer? Eu vou mostrar, fazer um tour aí no site do K3D, você vai fazer todo o processo de instalação, pra gente começar a brincar com esse cara. Então, vamos lá!

---

← [Código-fonte](../m02-codigo-fonte/f306-m02-a01-codigo-fonte.md) · [Instalando k3d](../m03-instalacao/f306-m03-a02-instalando-k3d.md) →
