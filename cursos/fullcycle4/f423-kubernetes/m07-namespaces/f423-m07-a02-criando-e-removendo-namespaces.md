---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Namespaces"
aula: 2
titulo: "Criando e Removendo namespaces"
duracao: "04:21"
status: transcrita
conteudo_id: 17831
video_id: "743f27e0-fd2b-4da5-9e6c-0d54a65a9779"
temas: []
---

# Criando e Removendo namespaces

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Namespaces](f423-m07-namespaces.md)

← [Namespaces no K8S](../m07-namespaces/f423-m07-a01-namespaces-no-k8s.md) · [Trabalhando com namespaces](../m07-namespaces/f423-m07-a03-trabalhando-com-namespaces.md) →

## Transcrição

**[00:00]** Então vamos agora na prática começar nossas brincadeiras aqui. Eu vou utilizar por enquanto esse mesmo deployment aqui só para a gente continuar na mesma linha. Beleza? Então ao invés de ter aquela 3R plays aqui, tem um HPA, aqui tem uma comparação completinha. Veja que eu não especifiquei namespace nem nada, então logo por default está tudo namespace default. Para me ver o namespace, cubo CTL, get namespaces. Ou get nns. que é dar na mesma, que é a nossa abreviação. Beleza? Veja, a gente tem esses carinhas aqui que são do próprio Kubernetes, que ele foi criando automaticamente, ok? Os que vejo que são do próprio Kubernetes, o que interessa pra gente é esse daqui, o default. Então, estão todos dentro dele.

**[00:50]** Eu quero ver, por exemplo, apenas os recursos de um namespace. Então, ctl, get, por exemplo, pods, pods, serve, seja o que for, menos ns. Opa. E aqui eu falo qual... ns que eu quero, ou seja, qual o namespace que eu quero ver. No caso, "-n". E aqui eu falo qual o namespace. Default, que é o que nós temos hoje. Aqui é "-n emendado". Beleza. Então veja que eu estou vendo aqui apenas o uso do default. Ok? Então veja que todas as nossas aplicações estão dentro deste mesmo namespace. E agora eu vou criar um novo namespace aqui. Então, kubectl create. Eu poderia criar um arquivo para a criação do namespace? Poderia. A gente pode ter uma especificação para a criação do namespace. Dá certo também.

**[01:41]** Mas eu posso simplesmente criar aqui, ó. ns ou namespace, tanto faz. E eu chamo ele de dev. Pronto. Nosso namespace criado. Quero ver os namespaces. Clicar em get ns ou namespace. Tá aqui o nosso dev. Ah, agora eu quero ver apenas as aplicações dele. Então vem aqui, ó. Pega o nosso dev. Veja que não tem nenhum recurso nele. Maravilha. Agora, como que eu crio... um deployment, um service ou qualquer coisa dentro dele. Uma das formas de fazer isso é você vir aqui, por exemplo, pega esse arquivo, pega o caminho relativo dele, cubo ctr, apply, menos f, passo o arquivo, como ele não tem nenhuma especificação de namespace explícita no arquivo, que seria o caminho correto, ideal, ele vai criar dentro do default.

**[02:31]** Mas eu posso, olha, eu quero que crie dentro do nome namespace dev. Pronto, veja que foi criado. Então, se der um kubectl get pods, eu vou ver do default. Mas se eu quero ver do nosso dev, "-n", dev, está aqui. O VR está criando com sucesso dentro deste namespace. Basta simplesmente aguardar aqui. Ele vai criar todos. Está criando ali. Ele tem um tempinho para os nossos pods para reading. Enfim, o que é interessante? Se eu quiser deletar este namespace e tudo o que está dentro dele. Eu vou criar um outro namespace só para demonstrar aqui. Então, kubectl. create ns, ou namespace, chamado testes, ou temp. Beleza? Vou fazer aquele mesmo apply, Só que agora vou passar aqui para o nosso temp.

**[03:19]** Clube CTL, get pods, lá do nosso namespace, temp. Está criando aqui. Se eu quiser remover todos os testes que eu fiz nesse namespace, Então, clube CTL, delete ns, ou namespace, nosso temp. Veja que eu deleto o temp, o namespace, e... tudo que está dentro dele. Está demorando um pouquinho porque está deletando todos os pods e recursos dentro deste namespace. É uma estratégia interessante para a gente conseguir testar alguma coisa ou outra. Às vezes você tem um cluster de homologação onde você tem mais liberdade para fazer esse tipo de operação, fazer um teste, subir uma aplicação de teste, verificar como ela se comporta em um ambiente de nuvem, por exemplo. Então você pode simplesmente criar um namespace, subir suas aplicações para lá e está tudo certo. Você consegue testar.

**[04:08]** Beleza? Enquanto deleta aqui, a gente pode ir para a nossa próxima aula, onde vamos ver mais recursos, mais formas de trabalhar com o Namespace, porém de forma mais declarativa.

---

← [Namespaces no K8S](../m07-namespaces/f423-m07-a01-namespaces-no-k8s.md) · [Trabalhando com namespaces](../m07-namespaces/f423-m07-a03-trabalhando-com-namespaces.md) →
