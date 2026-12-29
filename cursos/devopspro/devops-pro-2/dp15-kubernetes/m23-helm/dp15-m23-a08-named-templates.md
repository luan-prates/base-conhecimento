---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Helm"
aula: 8
titulo: "Named Templates"
duracao: "06:50"
status: transcrita
conteudo_id: 178
video_id: "089f1bfe-a505-4167-858d-c6982503d18f"
temas: []
---

# Named Templates

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Helm](dp15-m23-helm.md)

← [Estrutura de Loop](../m23-helm/dp15-m23-a07-estrutura-de-loop.md) · [Dependência de Charts](../m23-helm/dp15-m23-a09-dependencia-de-charts.md) →

## Transcrição

**[00:00]** Um recurso muito interessante que eu tenho também aqui na criação do meu Chart com o Helm é o uso de templates auxiliares. Por que isso? Vamos olhar aqui o caso, por exemplo, do Mongo Service. No Mongo Service, eu repito várias vezes aqui o nome do meu service. Então, com isso, eu estou muito suscetível a escrever errado você vê que toda hora eu vou ali e copio e colo, mas se eu tiver que alterar esse valor em algum lugar já fica mais chatinho, porque eu tenho que lembrar onde eu botei cada um desses caras e isso pode gerar erro para mim para resolver isso eu utilizo os templates auxiliares que são templates que eu configuro num arquivo underscore coloco lá um nome .tpl e esse arquivo vai ter templates ali que eu vou definir e posso utilizar em vários locais do meu chart dos meus templates aqui no chart então vamos fazer isso usando esse exemplo aqui do do nome do service eu poderia até mudar isso colocar mais opções como por exemplo aqui ó o selector do mongodb mas eu vou focar só aqui no nome do certo? Primeira coisa que eu vou fazer então é criar aqui ó, underscore ponto TPL. Pô Fabrício, eu preciso usar eu posso utilizar aqui outros?

**[01:38]** Pode. O que é importante aqui é você colocar o na frente. Porque o na frente ele caracteriza que é importante aqui é você colocar o underscore na frente, porque o underscore na frente ele caracteriza que é um template auxiliar. Ele não vai tentar criar aqui manifestos como ele faz com todos os outros. Então você tem que ter aí o underscore, senão pode dar zica. Então aqui eu vou colocar a definição do template aí para isso eu utilizo define e coloco o nome do template que no caso aqui ó vai ser mongodb.service opa service.za. Coloco aqui o end.

**[02:40]** E aqui dentro eu coloco o que eu quero que seja retornado com chamar esse template no caso eu vou pegar aqui o nome do meu meu service e vou colocar aqui dentro beleza pegando aqui o nome da minha release eando para o Mongo Service E concatenando ali Mongo Service Esse é o nome do meu Serviço do Mongo Então beleza, vou pegar aqui agora E vou trocar onde eu utilizo Esse cara, que no caso é no ConfigMap Apeio aqui ConfigMap Eu vou mudar aqui o host Para utilizar O Template eu vou mudar aqui o host para utilizar o template e vou pegar o nome lá que é mongodb.serviceName e aqui no final preciso passar o contexto aqui que eu tô utilizando que no caso é parecido com o que eu fiz lá no range eu estou passando o contexto atual de objetos, aí vai utilizar de boa o rig name sem problema nenhum beleza aqui eu faço essa alteração vou copiar aqui também e vou utilizar no próprio service aqui beleza só isso vou testar cadê aqui o upgrade botar aqui dry run debug o que que ele deu aqui tem pret linha 3

**[04:29]** deixa eu ver aqui o que que aconteceu ah vou botar aqui junto beleza só não botar aqui junto beleza agora eu olha aqui meu mongo db o serviço do mongo db cadê aqui secret ap config map pegou certinho e aqui, pegou também então se eu executar agora de boa, kubectl get pods tá lá funcionando ele nem alterou porque acaba que o resultado do template é igual e se eu executar aqui ó na aplicação tá lá funcionando do mesmo jeito então sempre que você for reaproveitar algum template ou reaproveitar alguns valores, crie esses templates auxiliares que aí você tem ali uma facilidade na hora de trocar, na hora de fazer alguma alteração

**[06:12]** que já vai replicar certinho em todos os lugares. Dá para colocar aqui em outros locais, eu não vou me atentar a isso. me atentar a isso se você quiser fazer para treinar é o ideal faz aqui por exemplo no service aqui no selectors, tem aqui no deployment também da API dá para replicar esse template aqui criar alguns templates auxiliares para te ajudar aí nesse chart eu não vou me atentar a isso aqui porque a ideia é mostrar o recurso

---

← [Estrutura de Loop](../m23-helm/dp15-m23-a07-estrutura-de-loop.md) · [Dependência de Charts](../m23-helm/dp15-m23-a09-dependencia-de-charts.md) →
