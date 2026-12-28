---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway com Kong e Kubernetes"
modulo: "Conceitos Básicos"
aula: 3
titulo: "Modelos deployment kong kubernetes"
duracao: "08:20"
status: transcrita
conteudo_id: 8569
video_id: "58ee47d0-b0f8-4a09-acd8-66b59e076875"
temas: []
---

# Modelos deployment kong kubernetes

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway com Kong e Kubernetes](../f308-api-gateway-com-kong-e-kubernetes.md) › [Conceitos Básicos](f308-m01-conceitos-basicos.md)

← [Kubernetes ingress kong](../m01-conceitos-basicos/f308-m01-a02-kubernetes-ingress-kong.md) · [Instalando kong](../m01-conceitos-basicos/f308-m01-a04-instalando-kong.md) →

## Transcrição

**[00:00]** Bom, pessoal, na aula anterior a gente viu um pouco de como o Kong ingressa e começa a trabalhar com elementos do Kubernetes, agora a gente vai ver um pouquinho como a gente pode fazer o deployment do Kong API Gateway no Kubernetes. Então o primeiro modelo que a gente pode ver, é importante a gente saber alguns modelos, os dois modelos principais do Kubernetes, para que você escolha o que faça mais sentido para a sua companhia. Então entender os deployments é bem importante para que você consiga, na hora de colocar o Kong API Gateway em produção, você entender o que isso afeta e o que não afeta. Então o primeiro módulo, o primeiro módulo que a gente vai falar do deployment do Kubernetes, do Kong API Gateway no Kubernetes, é usando o banco de dados.

**[00:52]** Então a primeira parte, lembrando que como o banco de dados está instalado, aí depende da sua empresa. Tem, em geral, a recomendação é para não usar deployments do tipo Stateful no Kubernetes, por exemplo o banco de dados, poder colocar esse elemento fora do ambiente containerizado, depende da empresa e como você trabalha com o banco de dados. A gente não recomenda nada relacionado ao banco de dados, porque depende muito da sua empresa, como você trabalha com o banco de dados. Então é a primeira parada, a gente vai fazer, lembra do Kubernetes API Server, então nesse caso o API Server está lá, dentro do Kubernetes, e você tem os pods de controle do Kong, ou Control Plane, lembra no primeiro módulo lá a gente falou um pouco de modelos de deployment relacionado a Control Plane e Data Plane.

**[01:49]** Então nesse módulo do banco de dados, você vai fazer a configuração através de Ingress, por exemplo, configurar um Ingress que vai se transformar em uma rota, o Ingress Controller vai receber essa configuração do API Server, o objetivo do Ingress Controller aqui, você vai ter um pod de Control Plane, lembra que aqui um ou mais, em geral mais, pods de Control Plane, que ele vai receber essa configuração, vai receber esse evento do Kubernetes e fazer a configuração no Control Plane. O Control Plane, a sua tarefa aqui, é fazer a escrita dessa configuração, daí já em objeto Kong, do objeto que o Kong entende, por exemplo, rota, plugins e tudo mais, ele vai pegar essa configuração e vai aplicar no banco de dados.

**[02:38]** Do outro lado, você tem os proxys de Data Plane, os pods de Data Plane, que na real são os pods que vão receber fluxo de requisição de clientes, aqui denotado pela seta verde, então a gente está falando de dados aqui, onde chega o request, quando a gente está falando da seta verde, e a seta vermelha, ela representa configurações de controle na real. Então, uma vez que o Control Plane fez a escrita aqui no banco de dados, o Data Plane é capaz de ler do banco de dados a configuração e subir o runtime do Kong com todas as configurações realizadas, vindas lá do Kubernetes, que passaram por Windows Controller, que chegou no Control Plane e que escreveu no banco. Então a parte importante que a gente tem que lembrar aqui, que a gente vai ter os pods aqui de Control Plane, que vão fazer a escrita no banco de dados, e os pods de Data Plane, que vão fazer, na real, a leitura das informações do Kong do banco de dados, subir com o runtime e tudo certo.

**[03:39]** É importante lembrar que os pods de controle, eles têm dois containers, então você pode ver aqui o container do Windows Controller e o container do Kong, do Control Plane, então aqui a gente tem um pod com dois containers, por outro lado o Data Plane, ele não tem dois containers, ele só tem o runtime do Kong, ele só tem o Kong API Gateway aqui para receber o tráfego de fora e fazer a distribuição de requests aqui baseado em alguma rota que o Kong foi configurado. Então lembra disso. Outra parte importante, todos os elementos desses, tanto os pods de controle quanto os pods de Data Plane, necessitam de ter a configuração habilitada de rede para o banco de dados, ou seja, qualquer lugar que esses pods de Data Plane subirem, ele tem que ter acesso ao banco de dados, o mesmo para o Control Plane e para o Windows Controller, isso é bem importante, que esse banco de dados tem que ser atingível tanto pelo Control Plane quanto pelo Data Plane.

**[04:50]** Então esse é o modelo com banco de dados. Só que também tem um modelo que já é mais um approach baseado para o Kubernetes, lembra o Kubernetes ele funciona muito bem para rodar workloads que não tem tanto estado, que tem um pouco estado ou nenhum estado, então isso já é uma filosofia do Kubernetes. Então o Kong API Gateway também permite o deployment usando o DBLS, usando o Kubernetes. Isso é bem legal. Uma parte importante é que quando você faz a configuração do ingresso no API Server, o Controller vai receber esse evento e vai configurar o Data Plane.

**[05:38]** Lembra uma parte importante desse fluxo. Todo Data Plane vai ter um Controller, então os pods do Kong sempre vão ter dois containers, um do Controller e um do Data Plane. Por que isso? Porque o Controller que vai ficar aqui, do lado, como uma espécie de sidecar do Data Plane, ele vai receber as aquisições do Kubernetes, o Kubernetes lembra, quando a gente enviar um objeto ingresso para o Kubernetes, o Kubernetes vai publicar um evento assim e fala, opa, chegou o objeto ingresso. Aí, como o Data Plane tem um Controller e esse Controller está interessado em objetos ingressos que tem a classe do Kong, que são para o Kong, ele vai fazer essa configuração em uma espécie de local host aqui para o Data Plane.

**[06:31]** Então ele vai pegar esse objeto, transformar esse objeto do Kong e vai fazer a chamada aqui, local host por API do Kong, para fazer a configuração do Data Plane. Perceba que pode ser uma boa requisição, por que? Uma boa situação, porque eu não tenho estado do Kong em nenhum banco de dados e caso aconteça algum problema no Kubernetes e eu tenha que recriar esse ingresso, o Controller vai fazer toda a configuração necessária no Data Plane, porque o Controller fica do lado do Data Plane. Então, você vai ter muitos pods, todos eles com dois containers, um container relacionado a fazer a configuração do Kong API Gator e o outro API Gator representado pelo Data Plane.

**[07:25]** O fluxo de dados sempre vai vir, lembra que nunca vai vir para o Controller, o fluxo de requisição do cliente sempre vai vir pelo Data Plane, sempre vai vir pelo Kong API Gator e vai fazer o despacho aqui para os serviços. Então o fluxo de requisição é a seta verdinha aqui, o fluxo de configuração e de controle é a setinha vermelhinha que quando a gente despacha um objeto ingress, a gente cria lá no Kubernetes e o Kubernetes vai avisar o Controller do Kong, vai ser avisado que tem um ingresso para você trabalhar. Beleza? Na próxima aula a gente vai ver um pouquinho de como fazer esse primeiro deployment usando as ferramentas Open Source na nossa máquina, para a gente começar a brincar um pouco com o Kong API Gator usando o Kubernetes.

**[08:18]** Então, até lá pessoal!

---

← [Kubernetes ingress kong](../m01-conceitos-basicos/f308-m01-a02-kubernetes-ingress-kong.md) · [Instalando kong](../m01-conceitos-basicos/f308-m01-a04-instalando-kong.md) →
