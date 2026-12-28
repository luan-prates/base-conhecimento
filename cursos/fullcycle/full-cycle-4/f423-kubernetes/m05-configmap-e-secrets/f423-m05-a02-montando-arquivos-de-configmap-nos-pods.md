---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "ConfigMap e Secrets"
aula: 2
titulo: "Montando Arquivos de ConfigMap nos Pods"
duracao: "05:58"
status: transcrita
conteudo_id: 17823
video_id: "d3930971-2aa9-4e67-bc6f-1170c67a47f0"
temas: []
---

# Montando Arquivos de ConfigMap nos Pods

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [ConfigMap e Secrets](f423-m05-configmap-e-secrets.md)

← [Criando e usando ConfigMaps](../m05-configmap-e-secrets/f423-m05-a01-criando-e-usando-configmaps.md) · [Trabalhando com Secrets no K8S](../m05-configmap-e-secrets/f423-m05-a03-trabalhando-com-secrets-no-k8s.md) →

## Transcrição

**[00:00]** Agora eu vou mostrar um outro exemplo bem comum. Imagina o seguinte, a gente tem um arquivo e eu quero montar ele em todos os meus pods. É um arquivo de configuração, talvez por exemplo um arquivo de configuração da Nginx, ou de uma configuração do ambiente, enfim. Então eu vou criar aqui esse arquivo, como é que de, por exemplo, config .json, por exemplo. Vou colocar um conteúdo aleatório, com algumas informações dele, tanto faz aqui as informações dele, e agora eu vou criar uma secret. Ou seja, um config map diretamente com esse arquivo. Fica mais fácil da gente criar aqui. Vou vir aqui, ó. Ctl, create, config, map. Vou chamar esse cara aqui de map, config, recycle file, por exemplo.

**[00:52]** E aqui eu passo, menos menos from, o nosso arquivo, que tá dentro de k8s, k8s, com o nome de, ficou ali, com o nome de config. configmap .json. O arquivo não está aparecendo aqui porque eu deixei ele acima. Deixa eu arrastar aqui para o pacote OS. Beleza? Agora sim. Então, estou criando um configmap com o conteúdo dele sendo este arquivo aqui. Deixa eu ver o que eu fiz errado. Cubo CTL, create, configmap, configmap. Aqui é from file.

**[01:42]** From file. Já que eu estou criando um arquivo, então from file. Pronto. Você dá um cubo CTL. Get. config map, a gente consegue ver aqui o nosso config map, que é justamente este daqui, ó, que a gente acabou de montar. Beleza? Se eu quiser ver o conteúdo dele, eu vou copiar aqui o nome. Então, cupctl cat config map, o nome do nosso config map, e eu posso especificar o formato. Se eu fizer assim, simplesmente vai mostrar os detalhes dele, quanto foi criado, enfim. Agora, se eu fizer assim, menos o formato, aí eu posso passar vários formatos de output. Um deles, eu quero ver o próprio YAML desse arquivo. Então, veja que esse aqui é o conteúdo dele. Então, ele tem aqui um config .json e este é o conteúdo que a gente injetou nele. Obviamente, eu podia ter criado esse cara aqui manualmente. Então, o nosso data pegaria um config .json e passaria os dados conforme a gente fez aqui. Mas, do jeito que a gente fez, simplesmente criando o config .map com o arquivo ficou muito mais simples.

**[02:39]** Então, a gente teve um passo só. Beleza. Então, a gente já tem o nosso arquivo. E agora, qual que é o nosso próximo passo? Eu vou ir lá no nosso container e vou montar. o conteúdo desse arquivo dentro dos nossos pods. Então como que a gente faz isso? Eu vou vir aqui no nosso deployment. O que muda agora? Aqui bastante cuidado com os alinhamentos. Agora aqui eu vou colocar o nosso nó nosso volume volume mount. Então eu vou montar dentro de app.config e aqui eu passo o volume. Então eu estou montando aqui o nome do volume chamado app.config.volume. Então pego a config volume, pego nosso arquivo de configuração, lembrando que o nome dele é este daqui, deixa eu copiar aqui, copiar, o que importa aqui no final das contas é este nome aqui, vou até deixar aqui com um nome diferente, só para mostrar que não tem muito a ver, então estou montando este volume, dentro do meu pod vai ter esse diretório, app config, e o volume que eu estou pegando dele, deste config map aqui, beleza, então vou copiar aqui, deixa eu só deixar aqui separado, vem aqui então faço um, kubectl apply -f e passa nosso arquivo eu peguei o caminho full mas não tem problema já configurou kubectl get pods beleza então vamos aguardar aqui vamos

**[04:24]** aguardar ó já criou vou escolher qualquer um aqui agora vou acessar ele então kubectl exec -it pego nosso pod se eu fizer assim ó bash ou sh eu já tô dentro do pod mas eu quero simplesmente mandar um comando lá dentro então ls A gente montou ele dentro de /config. Então quero ver o que tem lá dentro. /config. E veja que lá dentro tem o nosso arquivo config.json. Se eu quiser ver o conteúdo dele. Deixa eu colocar aqui e trocar o ls pelo cat. E aqui eu pego o nosso arquivo config.json. E está lá. O conteúdo dele está lá dentro. Então isso aqui é algo muito legal. Um ponto legal também. Se eu alterar este config map aqui. O conteúdo dele. Ele automaticamente altera no pod, mas tem algumas ressalvas. Por exemplo, se essa aplicação leu esse arquivo em um tempo só, então se ela não ler de novo, ela não vai pegar a informação atualizada. Então, normalmente, quando você altera o conteúdo de um config map, costuma-se reiniciar esses nossos pods também.

**[05:28]** Porque com isso, a aplicação iria reler novamente essas configurações, esse arquivo que está mapeado dentro do nosso pod. Então aquela imagem que eu mostrei lá no nosso início, essa daqui, ela fez muito justo. Então a gente colocou aqui os nossos pods, montou o volume, que vem justamente do nosso config map. Lembrando, reforçando sempre, de nunca, jamais, colocar informações sensíveis dentro de um config map. E sim, variáveis de ambiente, configurações, etc.

---

← [Criando e usando ConfigMaps](../m05-configmap-e-secrets/f423-m05-a01-criando-e-usando-configmaps.md) · [Trabalhando com Secrets no K8S](../m05-configmap-e-secrets/f423-m05-a03-trabalhando-com-secrets-no-k8s.md) →
