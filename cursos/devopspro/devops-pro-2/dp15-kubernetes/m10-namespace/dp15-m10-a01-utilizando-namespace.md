---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Namespace"
aula: 1
titulo: "Utilizando Namespace"
duracao: "12:18"
status: transcrita
conteudo_id: 109
video_id: "90fe89bb-e86d-4211-b8ec-fc440241e6c6"
temas: []
---

# Utilizando Namespace

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Namespace](dp15-m10-namespace.md)

← [EndPoint](../m09-endpoint/dp15-m09-a01-endpoint.md) · [Comunicação entre Namespaces](../m10-namespace/dp15-m10-a02-comunicacao-entre-namespaces.md) →

## Transcrição

**[00:00]** O Namespace torna possível que eu crie vários clusters Kubernetes lógicos dentro do meu cluster físico do Kubernetes. Ou seja, eu tenho vários mini clusters dentro do meu cluster Kubernetes. Isso me dá uma flexibilidade gigante quando eu preciso separar os meus ambientes dentro do Kubernetes. Eu posso ter a mesma aplicação em ambiente produção homologação e desenvolvimento o ideal é que produção não esteja junto que esteja realmente num cluster separado mas além da separação de ambiente eu também posso criar separação por aplicação onde eu coloco cada usuário acessando exatamente aquilo que cabe a ele. Fora que eu consigo limitar a quantidade de recursos para cada namespace. Assim, eu garanto que um setor de desenvolvimento não vai consumir mais recursos do que deveria dentro do meu cluster Kubernetes. Bora ver na prática como é que namespace funciona. Antes de começarmos a trabalhar com namespace, eu vou te mostrar os namespaces que já fazem parte do cluster kubernetes.

**[01:10]** kubectl get namespaces. Aqui eu tenho os quatro namespaces que já fazem parte de um cluster kubernetes. Eu tenho o default, que é um namespace padrão para os objetos que não tem namespace definido o kubesystem que é um namespace para objetos de sistema do cluster kubernetes o kubepublic que é um namespace criado para acesso público ou seja qualquer um pode acessar o kubepublic e o kubenodeleave que são objetos associados a cada nó do Cluster Kubernetes para verificar o status dele, verificar a saúde de cada nó. Então agora, sabendo dos namespaces que já fazem parte do Cluster Kubernetes, bora criar os nossos namespaces.

**[01:58]** Mas antes eu vou criar aqui os objetos que eu vou trabalhar aqui nesse vídeo. Eu vou criar aqui dois deployments, usando aquela imagem que a gente já trabalhou, que é o Nginx com o fundo azul e o fundo verde. Eu vou começar aqui criando no padrão, no default, no namespace default, e a gente vai depois mexer isso para cada namespace para separar eles em ambientes diferentes. Então vamos lá. Primeira coisa aqui, criar um arquivo. Deploy. Opa. Deploy blue em ambientes diferentes. Então vamos lá, primeira coisa aqui, criar um arquivo deploy blue.yml e eu vou criar aqui o meu deploy com o Nginx com fundo azul. API version apps v1 kind deploy deployment metadata name deploy do deploy blue spec selector, vou colocar aqui o selector já um app blue, ai já copio aqui para colocar na label do pod tem, op template, metadata, labels, falta aqui em cima o match label match label beleza tá certo e aqui eu vou no meu pod. Ele já coloca aqui o nome, blue app, image, pubdev, io, barra index, color, blue. Ok, aqui nada de novo

**[04:25]** Para criar o deploy green Como vai ser muito parecido Só vou trocar o blue por green Eu vou copiar esse cara aqui Para não ter que digitar novamente E vou criar aqui o green Deploy Green .yaml Ok Vou mudar aqui utilizando o Visual Studio Code se eu marcar aqui o blue e segurar o ctrl B várias vezes ele vai marcando onde tem ocorrência do blue eu já tenho todas as ocorrências aqui e eu vou botar win ok, essa alteração que eu preciso fazer aqui para utilizar o meu manifesto.

**[05:10]** Agora eu vou executar esse cara novamente no name space default, como fizemos nas outras vezes. Kubectl, apply, f, vou colocar aqui cada um separado, deploy blue e o deploy green. I F vou colocar aqui cada um separado depois do e depois do Ok agora eu vou ver como é que ficou aqui CTR get the plan aqui ó fazendo depois dos dois objetos depois do depois aqui eu tive que dar nomes diferentes deploy green e deploy blue porque se eu colocasse igual nome igual ele ia interpretar como uma atualização e ia simplesmente mudar não ia conseguir ter os dois a gente vai ver quando trabalha com namespace dá para utilizar o mesmo nome porque eu estou mudando o ambiente então é de boa a gente vai ver isso lá na frente agora eu vou ver aqui ó cubctl get pods a coloco aqui local roxo 8080, está aqui ó meu blue O green que vai ter o mesmo resultado.

**[06:50]** Olha lá. Agora é o green. Beleza. Então, os deployments estão funcionando. Só que eles estão no namespace default. Porque eu não especifiquei namespace. Eu não criei namespace. Agora eu quero criar namespaces separados, porque eu quero isolar isso. Vamos imaginar que isso é um ambiente homologação e produção, ou até aplicações diferentes. Então vamos lá. kubectl create namespace blue. Já criei aqui o blue. Vou utilizar o mesmo comando e só mudar aqui ó o green beleza já criei os dois namespaces deixa eu deletar aqui o que eu tenho no default e eu posso utilizar aqui mesma coisa ó passando os manifestos vou passar a pasta inteira que ele vai pegar os dois arqu arquivos e já vai deletar para mim.

**[07:45]** Clico em Ctr, Get Deployment, não tem mais nada. Eu já criei também os dois namespaces. Clico em Ctr, Get Namespaces, está lá. os três aqui padrões aqui tem o default e aqui tem o green e o blue que eu acabei de criar beleza agora já tem os namespaces vou fazer o deploy desse cara só que agora eu vou alterar um pouquinho os dois manifestos porque agora eu posso utilizar o mesmo nome de depoimento que aí estão em ambientes separados não vai fazer diferença para mim eu faço aqui ó deploy oi opa depois de nex color vou colocar aqui agora o app vai ser enginexcolor esse cara aqui também vai ser enginexcolor e aqui o green eu vou manter no blue a mesma coisa vou utilizar aqui o control D também mudar aqui no caso aqui tem mais um traço, e agora aqui eu coloco Indie Next Color também, aqui eu vou manter. E para fazer agora o deploy, eu vou limpar aqui, kubectl apply f, vou escolher aqui o deploy blue,

**[09:28]** e agora eu vou setar aqui qual o namespace que eu vou utilizar, no caso, o namespace vai ser o blue. Foi lá, fez o deploy para mim Deixa eu ver aqui, ó Pubctl get deployments Não tá aparecendo pra mim Por quê? Porque eu não setei namespace Então ele vai lá e considera o namespace padrão Se eu mudar agora pra namespace blue Tá lá O meu Nginx Caller rodando de boa. Aqui então eu tenho que setar o meu namespace através da flag n. Tem outra forma também de fazer o deploy setando o namespace.

**[10:17]** Essa forma eu não gosto muito porque eu acabo não podendo reaproveitar muito os arquivos yaml. Que é colocar aqui junto no metadata namespace green aí se eu aplicar agora kubectl apply deixa eu aproveitar aqui o arquivo comando no caso aqui green não tô configurando aqui o namespace no comando, executo, está lá, criou para mim, ver aqui, kubectl get deployments, não está no namespace default, porque o namespace está setado direto no arquivo yaml. Como falei, não gosto muito de utilizar essa forma porque eu acabo não podendo reaproveitar o YAML, prefiro setar o namespace no comando do apply, mas funciona também se for útil para você pode usar de boa. Essa recomendação de não utilizar é minha por conta de só reaproveitamento, mas não é errado.

**[11:27]** Então vamos dar uma olhada aqui no green, ó. Cube CTR, get deployments, green. Olha lá, rodando. Então agora eu tenho os dois aqui separados em ambientes diferentes. Se eu quiser ver os dois no mesmo comando eu posso botar aqui kubectl get deployments all namespace. Eu vou ver os dois deployments aqui porque eu botei para pegar de todos os namespaces. Então eu vejo tudo. Inclusive ele me mostra aqui. Qual o namespace que cada um está rodando. Agora que a gente viu como criar os objetos em namespaces separados. Vamos ver como é que fica isso em relação a comunicação entre eles.

**[12:16]** No próximo vídeo.

---

← [EndPoint](../m09-endpoint/dp15-m09-a01-endpoint.md) · [Comunicação entre Namespaces](../m10-namespace/dp15-m10-a02-comunicacao-entre-namespaces.md) →
