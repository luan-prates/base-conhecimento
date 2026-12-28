---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Volumes e persistência"
aula: 2
titulo: "PV com EmptyDir"
duracao: "05:36"
status: transcrita
conteudo_id: 17827
video_id: "0a6ad4d6-45cb-4284-aa3d-44b5f69e2687"
temas: []
---

# PV com EmptyDir

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Volumes e persistência](f423-m06-volumes-e-persistencia.md)

← [Volumes e Persistência](../m06-volumes-e-persistencia/f423-m06-a01-volumes-e-persistencia.md) · [Criando PV e PVC](../m06-volumes-e-persistencia/f423-m06-a03-criando-pv-e-pvc.md) →

## Transcrição

**[00:00]** Então agora vamos ver na prática como funciona a nossa questão de armazenamento de arquivos. Armazenamento de dados. Então eu vou criar um novo diretório aqui chamado, por exemplo, k8s, só para ficar separadinho. Storage. Beleza? Vou começar criando aqui um arquivo. Vou criar aqui, ó. 01, por exemplo. Int. Gear. Vou criar ele como pod, em vez de ser deployment. Pode ser um pod e um deployment também, tanto faz. Arquivo emul. E vamos lá, vamos começar a configuração dele. A gente começa com o nosso API Ration. Deixa eu ver se ele me ajuda a completar aqui. V1. O tipo é pod. Metadata dele. A gente coloca aqui as informações, no caso o nome. Eu sugeri o emptyGearPod. Gostei desse nome. Beleza?

**[00:49]** A spec dele. Vamos ter um container. Vou chamar esse container aqui de app. Beleza? A imagem Nginx. Olha só que ele já está sugerindo aqui. E eu vou explicando aqui o que tem em cada ponto. Beleza. Então a gente tem o nosso container. Então a gente pode ter vários containers aqui nesse pod. Mesma coisa para o deployment. A gente já viu isso. Então temos aqui o nome de app. Estou utilizando a imagem do Nginx. Vou pegar a versão latest. Aqui é o grande ponto. Eu estou montando agora um volume. O nome desse volume é empty volume. Por isso que tem esse cara aqui. Então o nome aqui tem que ser o mesmo. Certo? Então se eu colocar aqui empty volume xyz.

**[01:39]** Aqui também tem que ser x, y, z. Ele está montando esse volume dentro aqui. Eu poderia montar com o nome de, por exemplo, barradeira. Acho que fica até melhor. Só para a gente exemplificar. Então, no resumo, dentro desse pod aqui, ele vai criar lá dentro de barradeira esse volume vazio. Beleza? Então, integer. Por isso que montou dessa forma. Como eu disse, esse caso aqui é só para a gente conseguir ter acesso a... recursos que eu vou utilizar durante o runtime dessa aplicação. Certo? Então vamos subir esse pod aqui e vamos ver as coisas acontecerem. Deixa eu copiar o caminho relativo. Abre o meu terminal. Clico CTL. Apply. Menos F.

**[02:25]** Lembrando que eu já estou dentro, conectado nesse kind aqui. Coloca aqui o nosso arquivo. E pod created. Clico CTL. Get pods. Está aqui. Está criando o nosso container. Vamos aguardar criar. Pronto. Criou o nosso MTG pod. Vou copiar o nome dele aqui. E eu vou acessar ele. Então, kubectl exec menos it. Então, eu vou acessar ele. Pega aqui o nome do nosso pod. E eu vou acessá-lo com um bash. Menos menos bash. Eu poderia rodar um comando aqui direto, se eu quisesse, para ls. Mas, no caso, eu quero acessá-lo com um bash. Beleza? Estou lá dentro do pod. Se eu der um ls que é a barra deira, veja que existe. Então, ls deira existe. Então, eu vou criar aqui um arquivo chamado, por exemplo, sei lá, um arquivo chamado teste.

**[03:18]** Então vou fazer aqui um echo. Vou chamar aqui de fullcycle. E aqui eu vou jogar lá pra dentro de barradeira. Nosso arquivo chamado teste ou runtime.log, por exemplo. Beleza? Agora se eu der um ls aqui de novo, veja, ele tem o nosso runtime. Se eu sair aqui do pod e voltar, esse arquivo vai existir. Então perceba que essa aplicação pode usar esse diretório que a gente montou, durante o runtime dela, sem nenhum problema. O que que acontece? Agora se eu vier aqui e deletar esse pod, então kubectl delete, vou deletar o nosso pod, por exemplo, o nosso pod emptygear, você vai ver que esse cara vai perder. Ele vai sumir. Beleza.

**[04:11]** Deletei. Vamos reiniciar esse pod aqui de novo. Veja que esse pod não existe mais. E aqui eu vou recriar o nosso pod. Então kubectl, vou aplicar aqui de novo. Vamos ver aqui. Já criou. Vou acessar ele de novo e vai ver que aquele arquivo se perdeu. Então, kubectl exec, beleza. Então, ls barradeira. Veja que não existe mais. Ele existia durante o runtime ali, mas a partir do momento que eu reiniciei meu pod, ou seja, deletei meu pod, ou reiniciei, tanto faz, esse arquivo é perdido. Então, dado um cenário que esse arquivo, ou arquivos, diretórios, enfim, serão utilizados apenas durante a execução daquele programa, sem eu precisar recuperá-lo depois, está tranquilo. Esse formato aqui é super válido. Então, dado esse cenário aqui, para esse tipo de aplicação, atendeu. Mas eu não posso armazenar um arquivo que depois eu vou tentar recuperar. Jamais. Beleza?

**[05:09]** Então, esse aqui é a forma de você trabalhar com um diretório onde você armazena dados temporários dentro do pod. Você precisa de volumes temporários. Então, a gente montou aqui o volume out com este nome aqui. A gente trabalha com o emptyDir. Essa classe aqui. E a gente montou esse cara no Barradeira. Poderia ser qualquer diretório. Então, ele cria esse diretório Barradeira dentro dos nossos pods.

---

← [Volumes e Persistência](../m06-volumes-e-persistencia/f423-m06-a01-volumes-e-persistencia.md) · [Criando PV e PVC](../m06-volumes-e-persistencia/f423-m06-a03-criando-pv-e-pvc.md) →
