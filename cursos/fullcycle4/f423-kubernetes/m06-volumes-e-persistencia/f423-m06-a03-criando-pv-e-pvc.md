---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Kubernetes"
modulo: "Volumes e persistência"
aula: 3
titulo: "Criando PV e PVC"
duracao: "04:17"
status: transcrita
conteudo_id: 17828
video_id: "03546f7b-a6ea-4241-a621-8629203e5b2e"
temas: []
---

# Criando PV e PVC

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Kubernetes](../f423-kubernetes.md) › [Volumes e persistência](f423-m06-volumes-e-persistencia.md)

← [PV com EmptyDir](../m06-volumes-e-persistencia/f423-m06-a02-pv-com-emptydir.md) · [Usando PVC na prática](../m06-volumes-e-persistencia/f423-m06-a04-usando-pvc-na-pratica.md) →

## Transcrição

**[00:00]** Então, agora a gente trabalha com persistência real de dados dentro dos nossos pods, volumes reais. Então, eu vou criar aqui, ó, um PV, chamar de PV, de PersistentVolume, e aí, beleza? API version 1, o tipo aqui, agora, é um PersistentVolume, beleza? Metadata. Posso chamar de PersistentVolume 1, posso chamar de PersistentVolume Example, chamar, por exemplo, em produção você colocar Prodigy, por exemplo, o nome que você quiser. E aqui a gente define o nosso spec. Aqui no spec eu vou passar a capacidade de armazenamento, ou seja, qual o tamanho do disco que eu vou armazenar. No caso, 1GB. 1GB está ok.

**[00:50]** O modo aqui, olha, eu vou deixar ele leitura e escrita apenas, read and write, aqui. Beleza? E o host path eu vou simplesmente passar qual que é o caminho. Veja que ele já sugere aqui e está ótimo. Então ele vai montar os arquivos que eu deixei com letra maiúscula ali. Você vai montar dentro de /mnt, de mount, deira. Maravilha. Vamos criar esse arquivo aqui pra ver se ficou certinho. Vou pegar o caminho relativo aqui. Deixa eu sair dentro desse pod. Exit. kubectl apply -f. E pronto. Criou o nosso PersistentVolume. Então, se eu quiser um kubectl get pv, tá aqui.

**[01:41]** Tá disponível tudo bonitinho aqui, o tempo foi criado e tá aqui eu já posso armazenar arquivos nele. O próximo passo é a gente criar o nosso PVC, então vou criar aqui o PVC-103, por exemplo, só pra gente seguir nossa ideia aqui de novo PVC. .yaml aí, ó, beleza. API version 1, tipo aqui vai ser do tipo PersistentVolumeClaim, o metadata, Eu vou chamar ele de pvc-example. Pode ser. Beleza. O accessModes. Read and write. Beleza.

**[02:31]** Resources. Requests. Aqui eu vou colocar. Você não precisa colocar o tamanho total. Você tem que colocar sempre menor do que o tamanho que você deixou seu PVC, seu PV. Então, ou seja, a gente deixou esse cara aqui com 1GB. Esse aqui tem que ser menor ou igual. Beleza. Então, esse cara aqui já está pronto. Não precisa fazer mais nenhuma configuração disso. Ponto importante aqui, só pra ficar bem claro. Esse daqui é o disco. É o disco em si, que a gente criou lá de 1GB. E esse aqui é o acesso ao disco. Por isso que eu falei que o storage aqui tem que ser menor ou igual ao nosso disco. Beleza? Vamos copiar esse cara aqui, vamos criar ele pra ver se ficou certinho. Se eu fizer assim, ele já vai criar todos os arquivos, ou poderia especificar o arquivo, tanto faz.

**[03:22]** Os outros estão unchanged, porque eu não mudei nada neles. E tá aqui esse cara com status Created. Beleza? É esse cara aqui que ele reconfigurou por conta das nossas novas configurações. E OK. Então, kubectl get pv. Está aqui o nosso PersistentVolume e o nosso PVC. Está aqui pending. Daqui a pouco ele vai estar prontinho. Só vai dar um tempinho. Ele vai estar OK. E a gente vai conseguir utilizar esse carinha. Ou seja, a gente vai criar um novo deployment ali, ou pod. E nós vamos conseguir... montar arquivos persistentes. De forma que eu posso deletar meus pods. E esses arquivos continuarão persistidos. Aí eu poderia armazenar banco de dados. Eu poderia armazenar, por exemplo, um Redis da vida. Memcached.

**[04:11]** Ou arquivos mesmo. Enfim. Aí depende muito do tipo de aplicação.

---

← [PV com EmptyDir](../m06-volumes-e-persistencia/f423-m06-a02-pv-com-emptydir.md) · [Usando PVC na prática](../m06-volumes-e-persistencia/f423-m06-a04-usando-pvc-na-pratica.md) →
