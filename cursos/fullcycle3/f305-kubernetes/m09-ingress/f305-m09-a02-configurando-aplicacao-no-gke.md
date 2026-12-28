---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Ingress"
aula: 2
titulo: "Configurando aplicação no GKE"
duracao: "06:02"
status: transcrita
conteudo_id: 6943
video_id: "a62d1cae-efa9-4882-ac12-650f588492c7"
temas: []
---

# Configurando aplicação no GKE

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Ingress](f305-m09-ingress.md)

← [Visao geral](../m09-ingress/f305-m09-a01-visao-geral.md) · [Instalando ingress nginx controller](../m09-ingress/f305-m09-a03-instalando-ingress-nginx-controller.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a parada é o seguinte, se você olhar aqui na minha tela, eu estou no Google Cloud Platform e eu criei aqui pra gente um cluster entre aspas Kubernetes com uma única máquina, eu não estou afim de gastar dinheiro aqui. E o que acontece? A gente vai usar esse camarada aqui para que nós possamos configurar toda a aplicação que a gente criou até agora e depois a gente vai fazer o nosso processo de configuração de instalação do Nginx Ingress para a gente e também nós vamos fazer toda essa configuração. Maravilha? Então vamos fazer isso agora. Se você nunca usou o Google Cloud Platform com o Kubernetes Nginx, o GKE, que é conhecido, basicamente o que você tem que fazer é clicar aqui em connect, ele vai gerar essa linha aqui, você tem que ter instalado o gcloud, que é aquele command-line interface do Google Cloud e ele vai fazer o setup automaticamente aqui das suas credenciais na sua máquina.

**[01:01]** Então eu vou chegar aqui, vou colar esse camarada e prontinho, ele acabou de gerar bonitão as minhas credenciais. Então se eu dar um kubectl aqui, get nodes, eu estou pegando aqui o curso full cycle, estou pegando o node lá no Google GKE. Então olha que maneiro galera, até agora a gente tem feito tudo na nossa máquina e o mais louco de tudo é que tudo que a gente fez agora você vai perceber que nós vamos repetir isso lá no Google Cloud Platform. E você vai ter uma experiência muito legal agora porque é o seguinte, a gente tem um monte desses arquivos aqui, vocês concordam comigo? Que a gente criou para fazer um monte de coisa?

**[02:00]** Então olha só que maneiro, vamos imaginar que por algum momento você estava na sua máquina e você quer fazer esse deploy em algum cloud provider, ou você está num cloud provider e quer fazer esse deploy em algum outro cloud provider. O que você vai fazer vai ser o seguinte, prepare-se porque é muito complexo. Você vai fazer o seguinte, você vai dar um kubectl como você queira chamar, apply-f, aí você vai passar basicamente o diretório onde estão os seus arquivos de manifesto. Aí você vai dar enter, aí ele vai saindo aplicando todos esses caras aí automaticamente pra você e basicamente perfeito. A única que ele não reconheceu foi do kind, porque a gente estava usando o local kind e esse aqui é feito pro kind mesmo, então não existe na API do Kubernetes e então em tese a gente já tem que ver os nossos pods sendo criados aqui, kubectl get pods, você vai ver que a gente já está criando aqui o MySQL, o go-server, esse aqui é um deployment, esse aqui era só o pod com o replica-set, eu acho que vamos ver como é que vai ser. Deixa ele criando o container aí pra gente, daqui a pouco ele baixa e faz a criação, a não ser que eu tenha tirado aqueles contêineres do ar, aqueles contêineres não, a imagem, mas eu acredito que não. Então vamos ver se ele vai criar esses camaradas, já tem um pod rodando, então provavelmente esse aqui vai começar a

**[03:41]** rodar, então está criando aqui o outro container do MySQL, vamos aguardar esses pods começarem a funcionar aqui, o MySQL 2, espero que a gente tenha recurso computacional, ele está matando esse cara aqui que era uma replica-set porque o deployment está subindo, vamos aguardar e teremos em tese a nossa aplicação funcionando, então olha só que maneiro galera, rodei um comando e já está tudo lá no ar, outra coisa que a gente vai precisar fazer também é dar um kubectl, get-services, e aqui você vai ver que eu tenho o go-server-service que a gente criou, que é um load balancer, e se você olhar aqui, pela primeira vez você vai perceber que eu tenho um external IP, por quê? Porque esse serviço aqui é do tipo load balancer, mas imagina que se eu tivesse um monte desse serviço aqui, desses tipos de serviços, diversas aplicações, eu ia ter um monte de external IP, eu ia ter que estar saindo pagando por isso, então vamos ver se essa parada primeiramente está funcionando, o que eu vou fazer é o seguinte, eu vou chegar aqui no meu browser, rodar essa parada e está aqui, Hello, I'm Wesley, I'm 36, ok? Perfeito, está rolando bonitão aqui, então galera olha só a facilidade para a gente conseguir colocar a nossa aplicação no ar, é rodar os manifestos do kubernetes e a parada já está funcionando,

**[05:22]** então por isso que é muito legal você trabalhar com soluções em multicloud, fica muito mais tranquilo para você conseguir rodar isso em qualquer ecossistema, maravilha? Então o seguinte, nós já temos a nossa aplicação agora aqui no ar rodando, você percebe que a gente tem aqui um serviço do tipo load balancer, o que eu vou fazer é no nosso próximo vídeo, a gente vai começar a atacar a parada do ingresso, e uma vez que a gente tem essas paradas do ingresso vai ficar mais fácil você entender esse conceito aqui que eu acabei de falar, maravilha? Então até o nosso próximo vídeo!

---

← [Visao geral](../m09-ingress/f305-m09-a01-visao-geral.md) · [Instalando ingress nginx controller](../m09-ingress/f305-m09-a03-instalando-ingress-nginx-controller.md) →
