---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Service Mesh com Istio"
modulo: "Instalação"
aula: 3
titulo: "Criando cluster"
duracao: "04:07"
status: transcrita
conteudo_id: 7045
video_id: "009c70cb-f35b-4bab-b503-51b1a7ed783b"
temas: []
---

# Criando cluster

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Service Mesh com Istio](../f306-service-mesh-com-istio.md) › [Instalação](f306-m03-instalacao.md)

← [Instalando k3d](../m03-instalacao/f306-m03-a02-instalando-k3d.md) · [Instalando istio ctl](../m03-instalacao/f306-m03-a04-instalando-istio-ctl.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai colocar a mão na massa e a gente vai trabalhar aí com o K3D para criar o nosso cluster. Lembrando, se você falar, ai Wesley, eu não quis instalar o K3D e etc, eu vou dar uma observação aqui muito importante para você na hora que a gente for criar esse cluster. Então, bora lá! Seguinte, meu povo, quando eu vou dar aqui o meu K3D, eu já até tenho o comando meio que pronto aqui para facilitar a nossa vida, você vai ver que eu vou trabalhar com K3D, cluster, create e aqui eu acho que está o nosso ponto principal que eu estava falando. Quando eu coloco o "-p 8000 2.30000 arroba load balancer", o que eu estou falando aqui para ele? Eu estou falando o seguinte, olha, binda a porta 8000 da minha máquina, com a porta 30.000 do meu cluster. E por que eu estou fazendo isso? Porque a partir da porta 30.000 até 32.000 e alguma coisa, nós temos ali a região dos node ports quando a gente vai trabalhar com o Kubernetes. Então, o que eu posso fazer? Eu posso criar um service do tipo load balancer normal no Kubernetes, mas eu falo que o node port é a porta 30.000.

**[01:20]** Então, o que significa? Todas as vezes que eu acessar a porta 8000 da minha máquina, eu vou estar sendo redirecionado para a porta 30.000 do meu cluster e a porta 30.000 do meu cluster vai chamar o serviço que eu quero. Então, isso para a gente é ótimo, porque se a gente quiser acessar algum serviço de fora do nosso cluster, basta a gente bater na porta 8000 que a gente vai ser redirecionado para a porta 30.000. Essa porta 30.000 vai apontar a gente para o serviço que a gente criou no Kubernetes. Legal? E aqui eu tenho menos menos agents que basicamente vão ser os nossos nodes. Então, com esse comando aqui, basicamente, eu vou ter o meu control plane do Kubernetes, o meu master, e vou ter os meus dois nodes ali. Então, eu vou dar um enter aqui para a gente começar a criar, e vai fazer o processo. De forma geral, ele é bem rápido para trabalhar. Vamos aguardar que esse camarada criar. Então, percebam, ele está iniciando o server, está iniciando o agent 0, provavelmente daqui vai também fazer o processo da inicialização do agent 1, e vamos aguardar agora aqui alguns segundinhos até todo esse processo funcionar. Então, vamos lá. Vamos lá. Mais alguns segundos. Show de bola. Agora a gente já tem esse cara aqui. Então, o que eu vou fazer para facilitar a nossa vida? Vou mudar o meu contexto aqui.

**[02:53]** Legal? E agora, com esse contexto, eu posso rodar aquele comandinho maroto. kubectl get nodes, e aqui eu vou ter os nodes do meu cluster. Então, eu tenho aqui o server 0, que é o meu control plane, que é o meu master, e eu tenho o agent 0 e o agent 1, que são nodes normais aqui do meu Kubernetes. Então, eu estou pronto para a gente seguir aqui com a nossa aplicação. Lembrando sempre o seguinte, meu povo, nós estamos trabalhando isso, dessa forma, para que a gente não tenha que criar um cluster lá na Amazon, lá na Digital Ocean, lá no GCP, lá no AKS. Então, o grande ponto aqui mesmo é para facilitar a nossa vida.

**[03:40]** Você consegue fazer coisas similares com o KIND? Consegue. A única coisa que você vai ter que fazer é dar uma olhadinha na documentação do KIND, como que você faz esse bind de porta que a gente acabou de fazer. No K3D, isso acaba sendo muito, mas muito simples mesmo. Maravilha? Agora, no nosso próximo vídeo, adivinha o que a gente vai fazer? Nós vamos iniciar com a instalação do nosso querido e poderoso Istio. Vamos lá!

---

← [Instalando k3d](../m03-instalacao/f306-m03-a02-instalando-k3d.md) · [Instalando istio ctl](../m03-instalacao/f306-m03-a04-instalando-istio-ctl.md) →
