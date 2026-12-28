---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Volumes e persistência"
aula: 4
titulo: "Usando PVC na prática"
duracao: "06:21"
status: transcrita
conteudo_id: 17829
video_id: "a4aefe05-95f8-4231-9703-22aab388eff8"
temas: []
---

# Usando PVC na prática

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Volumes e persistência](f423-m06-volumes-e-persistencia.md)

← [Criando PV e PVC](../m06-volumes-e-persistencia/f423-m06-a03-criando-pv-e-pvc.md) · [Namespaces no K8S](../m07-namespaces/f423-m07-a01-namespaces-no-k8s.md) →

## Transcrição

**[00:00]** Então agora a gente vai testar na prática o nosso volume que vai ser persistido. Então eu vou criar aqui um novo arquivo. Chamar ele de 04, por exemplo. 04. E o nome pode ser deployment PVC, por exemplo. API version. Lembrando que esse cara aqui vai ser semelhante a esse deployment que a gente tem aqui. Se quiser copiar essas definições só para adiantar. E evitar erros também. Então, apps v1. Metodologia aqui eu vou colocar um nome diferente só para... A gente tem o nosso exemplo. Vou deixar com três réplicas.

**[00:48]** Ou quatro. Só para demonstrar que realmente funciona. Beleza? Na verdade. AppPVC. Acho que vai ficar melhor esse nome. Beleza? Selector. AppPVC. Template. Cadeira. Tudo o que a gente já viu. Certo? E aqui a gente faz nossos containers. Chamo ele de AppPVC. A imagem eu vou utilizar o Nginx Latest. Vou expor a porta do container 80. E aqui em volume que começa a nossa brincadeira. Então vou montar aqui um volume, presta bastante atenção nesse nome aqui que eu coloquei, PVC Storage, pode ser qualquer nome, tá? Deixa eu precisar chamar aqui o nome que eu quiser. Certo? Vou montar esse cara aqui neste path, então dentro desse meu container, ele vai montar dentro desse path aqui. Deixa eu chamar de barradeira.

**[01:40]** Barradeira temp, por exemplo. Não temp, porque agora a gente está persistindo. Vou deixar dentro de barradeira para seguir aquele exemplo anterior. Beleza? Então, barradeira, a gente monta dessa forma, ok? Aqui só bastante cuidado pra gente seguir o alinhamento certinho, ó. Porque aqui a gente montou este container. Então, bastante atenção nesse alinhamento. Então, este container aqui é PVC, certo? E a gente montou um volume nele com o nome de PVC Storage. E vai montar dentro desses containers aqui, desses pods, esse barradeira. Então, aqui, ó. No mesmo nível aqui do container, a gente vai montar o nosso volume. Especificar o volume.

**[02:27]** O nome aqui tem que ser o mesmo. O nome que eu coloquei aqui. Tem que ser o mesmo aqui. Então. Pra esse volume claim, que é o nosso PVC que a gente criou. É o nosso PVC. Exemplo. Que é esse nome daqui. Então. Esse mesmo nome que eu coloquei aqui. Tem que ser o nome que eu coloco aqui. E aqui. O nome que eu colocar aqui. Tem que ser o nome daqui. Beleza. É só isso. Então. Agora a gente já pode começar a brincadeira. Lembrando que se eu tivesse mais de um container aqui. Se eu tivesse um outro container. Eu poderia utilizar o mesmo volume. Então, esse mesmo volume aqui pode servir em vários containers dentro desse nosso deployment. Então, vamos aplicar esse cara. O nosso PVC ainda está pendente aqui, mas vamos ver se vai dar certo a gente testar ele. Vou aplicar todos aqui, certo? Criou o nosso deployment. Está criando aqui.

**[03:22]** Já criou três pods. Pronto, a gente tem os nossos quatro pods aqui. Vou pegar um de exemplo. Vamos acessar ele. Então, ctl exec -it. Selec com um bash. ls barradeira não tem nada vou criar aqui qualquer arquivo chamado por exemplo touch teste .txt lá dentro da barradeira certo um exemplo .log com ls nossa barradeira tá lá os dois arquivos posso sair dele aqui ó eu vou acessar um outro pote então deixa eu ver qual é o pote que tem eu tava acessando com esse final cf agora vou acessar aqui com outro Acessando aquele final ali.

**[04:18]** 5R, na verdade, é esse daqui. Vou acessar agora com esse daqui, ó. Opsetl. Exec -it. Acesso aqui, ó. Com bash. ls barradeira. Tá ali, ó. Os dois arquivos. Veja que o mesmo arquivo que eu montei no pod, neste outro pod aqui, eu tive acesso aqui. E vice -versa. Então, se eu montar um arquivo aqui, eu tenho acesso lá porque eles estão persistidos. O que é mais interessante agora? Eu vou deletar. Vou pegar aqui um pod. Opsetl. eu vou pegar qualquer um desses podes aqui delete pode vou deletar este pode daqui por exemplo e deletou ele vai ter um outro então se eu dar um curto até ligar tipo de novo ele vai ter um outro pode aqui já até criou beleza isso é acesso qualquer outro pode aqui e certos continuarão persistidos o deleta todos os podes aqui eles vão tirar um persistido seu deletar o meu depósito para recriar ele eles vão tirar um persistido porque eles estão armazenados de forma isolada dos meus pods.

**[05:22]** Então, independente do ciclo de vida dos pods, eles estão armazenados. Só para a gente testar, eu poderia fazer um rollout. Então, cumpre o CTL, rollout, restart. Vou pegar o nosso deployment aqui, e o nosso app .pvc. Acho que é o mesmo que eu coloquei. Vai reiniciar todos, ou seja, vai deletar todos os pods, recriar outros, e os nossos arquivos estarão persistidos. Então, cumpre o CTL, get pods. Eu já recrio aqui, todos com nomes diferentes. Vou eleger qualquer um aqui para a gente acessar. Cups .tl, exec, menos it. E eu vou simplesmente rodar aqui um ls barra deira. Você vai ver que os arquivos estarão persistidos lá. Os arquivos estão persistidos aqui dentro. Maravilha. Então perceba que a gente conseguiu trabalhar com volumes persistidos.

**[06:07]** Independente do ciclo de vida dos nossos pods, esses arquivos, recursos que a gente armazenar dentro desse volume persistente, eles estarão sempre disponíveis para a gente.

---

← [Criando PV e PVC](../m06-volumes-e-persistencia/f423-m06-a03-criando-pv-e-pvc.md) · [Namespaces no K8S](../m07-namespaces/f423-m07-a01-namespaces-no-k8s.md) →
