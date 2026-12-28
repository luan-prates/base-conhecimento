---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Kubernetes"
modulo: "Objetos de configuração"
aula: 3
titulo: "Variáveis de ambiente com ConfigMap"
duracao: "06:30"
status: transcrita
conteudo_id: 6862
video_id: "e6661a64-18d8-429b-bbee-8d823f805769"
temas: []
---

# Variáveis de ambiente com ConfigMap

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Kubernetes](../f305-kubernetes.md) › [Objetos de configuração](f305-m05-objetos-de-configuracao.md)

← [Utilizando variáveis de ambiente](../m05-objetos-de-configuracao/f305-m05-a02-utilizando-variaveis-de-ambiente.md) · [Injetando ConfigMap na aplicação](../m05-objetos-de-configuracao/f305-m05-a04-injetando-configmap-na-aplicacao.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora a gente vai chegar num momento bem interessante, porque nós ainda vamos trabalhar com essas variáveis de ambiente, mas de uma forma diferente. Se você pensar, não é muito legal eventualmente eu ficar colocando o hardcoded das variáveis de ambiente dentro do meu deployment. Por que não eu ter um arquivo onde eu guardo todas as variáveis de ambiente e daí eu coloco todas essas informações aqui no meu deployment? Então é isso que a gente vai fazer, e pra fazer isso nós temos um objeto do kubernetes chamado de config map. O config map basicamente é um mapa de configuração que você consegue colocar e utilizá-lo de diversas formas na aplicação. Eu vou mostrar aqui como que a gente vai fazer a primeira forma e depois eu vou dar um outro exemplo, fechou? Então vamos lá, a primeira coisa que eu quero fazer aqui é criar um arquivo config map env.yml, eu tô chamando de env porque a gente vai utilizar esse cara no formato de variáveis de ambiente, então vou colocar assim, API version v1, aí eu vou colocar kind, eu vou colocar config map, e agora eu vou colocar metadata, vou colocar name, vou colocar go-server-env, vou colocar aqui data, e eu vou colocar agora aqui o name, Wesley lembrando tá, esse name não precisa ser letra maiúscula, só pra você saber, e aqui eu vou colocar 36. Maravilha! Então basicamente eu criei um mapa de

**[01:41]** configuração, e agora que eu criei esse mapa eu vou fazer uma pequena mudança agora aqui, ao invés de eu trabalhar com esse value dessa forma, eu vou colocar assim, value from, e aqui eu vou colocar assim, config map key ref, e aqui eu vou passar o nome do meu config map, que é go-server-env, e aqui que eu quero pegar que no final das contas é name, fechou? Vou fazer exatamente a mesma coisa aqui para o meu age, e agora eu só vou trocar a minha aqui pra age, então se você perceber os dados eles estão sendo pegos aqui através do meu config map, e aqui no final das contas, eu só tenho as referências, se eu precisar mudar algo eu mudo no meu config map. Um disclaimer, se eu mudar o config map não significa que o meu deployment vai mudar automaticamente, eu preciso recriar meu deployment, atualizar o meu deployment, para o meu deployment ler o config map novo, isso é muito importante você saber, acredite, eu aprendi isso de uma forma muito ruim. Agora vamos lá, o que eu vou fazer aqui vai ser o seguinte, eu vou dar um kubectl apply-f k8s, config map env, acabei de criar o config map, e eu vou mudar o meu deployment também.

**[03:13]** Maravilha, então agora o meu deployment está utilizando um config map, então vamos fazer um carinhamento de porta para eu acessar esse camarada aqui, vamos atualizar esse cara, vamos ver, 1, 2, 3, and go! Maravilha, se você olhar aqui, funcionou, então essa é mais uma outra forma que você pode trabalhar com variáveis de ambiente utilizando o config map, porém existe uma forma mais fácil ainda de você fazer, nem sempre ela vai aplicar para o seu caso, mas nesse nosso caso aqui vai ajudar. Vamos imaginar que eu gostaria de pegar todas as variáveis que estão setadas, todas as keys que estão aqui no meu config map, e transformá-las em variáveis de ambiente, porque imagina o seguinte, às vezes eu tenho aqui 100 parâmetros que eu quero passar como variáveis de ambiente, e acredite, eu tenho uma aplicação que tem quase uns 50, e o que acontece, imagina fazer isso aqui, isso aqui vai ficar uma linguiça infinita, então o que você pode fazer nesse caso aqui, eu vou comentar isso aqui apenas para deixar essa parada aqui mais didática, somente para não atrapalhar vocês, e agora o que eu vou fazer, ao invés de colocar env aqui, eu vou colocar env from, e o env from aqui, eu vou colocar

**[04:53]** config map ref, e aqui eu vou colocar o name do meu config map, name go server env, então quando eu fizer isso, automaticamente o kubernetes ele vai falar, opa, vamos carregar todas essas keys aqui no formato de variável de ambiente, para ver se a parada funciona, então é basicamente isso que ele faz, então se eu chegar aqui, deu um apply no meu deployment, port forward, se eu atualizar aqui, tem que funcionar na boa ainda, maravilha, então essa é mais uma forma de você trabalhar com config map, trazendo esse cara para as suas variáveis de ambiente, isso aqui é extremamente importante você saber, porque a gente acaba agora tendo três formas claras de você utilizar variáveis de ambiente, uma é colocando a env, passando a key e o value, a outra é colocando, usando o config map, e passando a key e o value, vendo o config map, e nós temos esse formato que ele pega todas as keys do seu config map, e acaba colocando aí como variável de ambiente, no seu deployment, maravilha, espero que você tenha gostado até aqui, e vamos para o nosso próximo passo, eu acho que você vai curtir também, vamos lá!

---

← [Utilizando variáveis de ambiente](../m05-objetos-de-configuracao/f305-m05-a02-utilizando-variaveis-de-ambiente.md) · [Injetando ConfigMap na aplicação](../m05-objetos-de-configuracao/f305-m05-a04-injetando-configmap-na-aplicacao.md) →
