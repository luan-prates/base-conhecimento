---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Volumes e persistência"
aula: 1
titulo: "Volumes e Persistência"
duracao: "06:48"
status: transcrita
conteudo_id: 17826
video_id: "173b5735-6aa2-41a5-84fd-4c838b8f01ea"
temas: []
---

# Volumes e Persistência

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Volumes e persistência](f423-m06-volumes-e-persistencia.md)

← [Personalizando o Nome de Secrets nos PODs](../m05-configmap-e-secrets/f423-m05-a04-personalizando-o-nome-de-secrets-nos-pods.md) · [PV com EmptyDir](../m06-volumes-e-persistencia/f423-m06-a02-pv-com-emptydir.md) →

## Transcrição

**[00:01]** Neste módulo, neste capítulo, nós vamos falar sobre volumes e persistência de dados. Quando a gente pensa no conceito de pods, que é o que a gente viu até o momento, deployment, pods, etc. Então a gente tem aqui, por exemplo, nossos pods. Então imagina que eu tenho um pod aqui, com as réplicas da nossa aplicação. Será que a gente tem quatro pods? Mas poderia ser cinquenta, poderia ser dois, enfim. Então cada pod aqui, a gente tem uma cópia da nossa aplicação rodando aqui dentro. Então... Esse carinha, por ser só, ele não pode armazenar arquivo. Até pode, mas a gente tem que pensar que ele é efêmero, ou seja, ele é feito para morrer. Então, a qualquer momento, se eu reiniciar essa aplicação, ou por qualquer motivo, ou seja, meu cluster, nó onde ele caiu, ele pode morrer por N motivos. E ele é efêmero, ele é feito para morrer.

**[00:53]** Então, ele não é algo que vai rodar aqui eternamente. Então, se eu atualizo uma aplicação, ele mata esse pod, aliás, ele criou outro pod, e depois mata esse pod aqui, porque ele ficou obsoleto, considerando a versão da aplicação. Certo, então, dado esse cenário, a gente entende que essa aplicação tem que ser totalmente stateless, ou seja, ela não pode armazenar volumes, não pode armazenar dados. Até pode, mas eu vou ter um problema, porque, por exemplo, imagine que eu armazene um arquivo local neste pod aqui. E no momento que eu deleto esse pod, esse arquivo é perdido. Porque esse arquivo estava persistindo diretamente no pod e ele é perdido. E pensando também no conceito que a gente já viu, conceito prático, então a gente tem aqui um service, por exemplo. Vou botar aqui a cor. Então a gente tem aqui o nosso service, certo?

**[01:51]** Que é o nosso load balancer, o nosso cluster IP. E ele manda o tráfego para os nossos pods. O tráfego vai cair. Então, por exemplo, uma hora a conexão pode cair em um pod, outra hora pode cair em outro, outra hora em outro. Então, eu não sei exatamente qual pod vai cair. Então, se eu persistir algum arquivo dentro de algum pod, obviamente, então persistir aqui, o usuário vai persistir um arquivo. E depois eu tento ler esse arquivo de novo, eu não vou saber porque pode ter caído em outro pod. Então, a gente tem esse problema. E para resolver isso, a gente tem algumas maneiras. Uma delas é a gente trabalhar com emptyDir, que basicamente eu crio um arquivo, um diretório temporário dentro do pod, onde me permito criar arquivos, mas tem que ter muito cuidado justamente nesse cenário que eu passei aqui, porque se eu crio um arquivo temporário, que tipo de situação que eu vou utilizar ele? Em um arquivo de runtime.

**[02:50]** Então imagina que você tem um tipo de aplicação, que o motor que roda ela ali, ele precisa de um arquivo temporário, onde ele armazena dados de memória. Enfim, tem tipos de aplicações que fazem isso. Então, nesse caso, nesse cenário, é válido fazer isso, porque se perdeu, ok, são dados de runtime que você está dando aqui, utilizando só naquele momento. Então, tranquilo nesse cenário. Agora, se você precisa realmente persistir isso, aí existe outra estratégia. A gente tem o nosso PV, Persistent Volume, E tem o PVC, Persistent Volume Claim, onde eu defino... As regras de bind para acessar esse arquivo, acessar esse volume. Então, quando a gente pensa em volume, então, Imagine aqui, a gente tem aqui o nosso volume.

**[03:37]** Vou pegar esse cara aqui para representar o volume. Então, eu teria aqui um volume de 1GB, Por exemplo. Então, vou colocar aqui que vai ter 1GB. Beleza. Aí, para mim ter acesso a esse carinha aqui, Para todos os pods terem acesso a ele, deixa eu colocar aqui para cima, eu Colocaria um PVC, vou Chamar aqui até 1GB, para ficar bem claro. Então a gente tem aqui um Persistent Volume PV. Essa é a abreviação mais comum que a gente escuta aí. E na frente dele aqui, a gente coloca um, deixa Eu ver outra cor, um PVC.

**[04:26]** Persistent Volume Claim. Então basicamente aí eu faço o bind, ao invés de ligar os meus pods aqui, no PV, Eu ligo no PVC, que eu defino todas as regras aqui de acesso, permissões, etc. E com isso eu consigo acessar esses arquivos. Na prática o que acontece? Deleto meu pod, um outro pod é criado, Mas a gente já definiu que meu deployment, ou HPA, Ele vai manter aqui sempre no mínimo 4 pods. Então, se eventualmente um cair, ele vai criar um outro. E a gente trabalhou com essa arquitetura aqui, Onde a gente tem um Persistent Volume, então um volume persistente, Que seria um disco mesmo, pensando ali em uma GKI da vida, Então você tem um disco, um disco SSD ali. Então esse dado é persistido. Um ponto de limitação que é importante deixar claro aqui.

**[05:14]** Quando eu persisto aqui no arquivo, Então ele não permite que vários pods escrevam no mesmo arquivo. Então, Por exemplo, tem um arquivo aqui chamado teste.txt armazenado no nosso PV. E esse cara está montado em todos esses nossos pods aqui. Um pod, Ele pode escrever nesse arquivo e os outros podem ler. Então, Existe essa limitação. Então, é importante você tomar cuidado com isso. Por mais que você vai persistir um volume, Então mesmo que um pod aqui seja deletado e recriado, Ele vai ter acesso àqueles arquivos que foram persistidos, então, Tem essa limitação de escrita e leitura. Leitura, todos podem ler, mas escrita apenas um. Então, ele não permite essa múltipla escrita. Isso vai ficar até complicado. Imagina, você abre um arquivo, outro usuário também abriu, Os dois estão fazendo alterações, E qual vai salvar? Então, essa limitação realmente faz sentido.

**[06:07]** Então, agora a gente vai ver na prática como isso aqui vai funcionar. Toda essa arquitetura aqui. E você analisa, porque dependendo do tipo de situação, faz sentido você ter isso, Esse tipo de arquitetura aqui, dependendo do não. Porque, por exemplo, Você vai armazenar arquivos da sua aplicação, Então, você pode utilizar um armazenamento de arquivos, Um S3 da Amazon, um Cloud Storage da GCP, enfim. Então você tem outras soluções para determinados casos. Então você vai trabalhar como banco de dados. Você pode seguir essa arquitetura aqui para persistir o banco de dados. Ou você pode utilizar um serviço gerenciado, que é o que a maioria das aplicações em produção faz. Beleza? Um dado desse cenário, vamos ver se aqui na prática funciona.

---

← [Personalizando o Nome de Secrets nos PODs](../m05-configmap-e-secrets/f423-m05-a04-personalizando-o-nome-de-secrets-nos-pods.md) · [PV com EmptyDir](../m06-volumes-e-persistencia/f423-m06-a02-pv-com-emptydir.md) →
