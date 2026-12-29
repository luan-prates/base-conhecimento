---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Persistência de Dados e Volume"
aula: 13
titulo: "Exemplo - NFS Storage - Deploy com Volume"
duracao: "16:31"
status: transcrita
conteudo_id: 768
video_id: "295f55ce-5c76-4f0c-81d8-540a02e23a27"
temas: []
---

# Exemplo - NFS Storage - Deploy com Volume

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Persistência de Dados e Volume](dp06-m11-persistencia-de-dados-e-volume.md)

← [Exemplo - NFS Storage - Servidor NFS](../m11-persistencia-de-dados-e-volume/dp06-m11-a12-exemplo-nfs-storage-servidor-nfs.md) · [Exemplo - Provisionamento Dinâmico - Introdução](../m11-persistencia-de-dados-e-volume/dp06-m11-a14-exemplo-provisionamento-dinamico-introducao.md) →

## Conteúdo

Manifesto Inicial

```yaml
apiVersion: v1
kind: PersistentVolume
metadata:
  name: db-pv-nfs
spec:
  capacity:
    storage: 4Gi
  accessModes:
  - ReadWriteOnce
  persistentVolumeReclaimPolicy: Delete
  storageClassName: nfs-static-storage
  nfs:
    server: 146.190.216.81
    path: /mnt/nfs_shared
  mountOptions:
    - nfsvers=4.2
---
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: db-pvc
spec:
  accessModes:
  - ReadWriteOnce
  storageClassName: nfs-static-storage
  resources:
    requests:
      storage: 4Gi
---
apiVersion: apps/v1
kind: Deployment
metadata:
  name: postgre
spec:
  selector:
    matchLabels:
      app: postgre
  template:
    metadata:
      labels:
        app: postgre
    spec:
      containers:
        - name: postgre
          image: postgres:15.0
          ports:
          - containerPort: 5432
          env:
          - name: POSTGRES_DB
            value: "kubenews"
          - name: POSTGRES_USER
            value: "kubenews"
          - name: POSTGRES_PASSWORD
            value: "pq123"
          - name: PGDATA
            value: /var/lib/postgresql/data/pgdata
          volumeMounts:
          - name: db-vol
            mountPath: "/var/lib/postgresql/data"
            subPath: pgdata
      volumes:
        - name: db-vol
          persistentVolumeClaim:
            claimName: db-pvc
---
apiVersion: v1
kind: Service
metadata:
  name: postgre
spec:
  selector:
    app: postgre
  ports:
    - port: 5432
      targetPort: 5432
      nodePort: 30000
  type: LoadBalancer
```

SQL

```text
CREATE TABLE noticias (
    id SERIAL PRIMARY KEY,
    titulo VARCHAR(255) NOT NULL,
    descricao TEXT NOT NULL CHECK (char_length(descricao) <= 2000)
);
```

INSERT INTO noticias (titulo, descricao) VALUES
 ('Título da Notícia 1', 'Descrição da notícia 1. Aqui vai um texto mais longo representando a descrição da primeira notícia.'),
 ('Título da Notícia 2', 'Descrição da notícia 2. Este é um exemplo de texto que pode ser usado como descrição para a segunda notícia.'),
 ('Título da Notícia 3', 'Descrição da notícia 3. Descrições podem variar em tamanho, mas esta é apenas uma demonstração.'),
 ('Título da Notícia 4', 'Descrição da notícia 4. Cada notícia pode ter uma história única e detalhes relevantes.'),
 ('Título da Notícia 5', 'Descrição da notícia 5. Informações importantes e atualizações podem ser incluídas aqui.'),
 ('Título da Notícia 6', 'Descrição da notícia 6. Notícias variam desde eventos locais até acontecimentos globais importantes.'),
 ('Título da Notícia 7', 'Descrição da notícia 7. Este texto serve como um exemplo para a inserção de registros.'),
 ('Título da Notícia 8', 'Descrição da notícia 8. A descrição fornece detalhes e contexto sobre a notícia.'),
 ('Título da Notícia 9', 'Descrição da notícia 9. Notícias podem influenciar a opinião pública e informar a comunidade.'),
 ('Título da Notícia 10', 'Descrição da notícia 10. Este é o último exemplo de notícia para completar a inserção de 10 registros.');

## Transcrição

**[00:00]** Bom, show de bola. Então, o nosso servidor NFS está configurado. Eu já tenho aqui o meu cluster Kubernetes configurado também. Aqui, kubectl get nodes. Agora, a gente vai configurar o manifesto para utilizar o volume lá do servidor NFS. Eu vou usar como base aqui o mesmo manifesto que a gente utilizou no exemplo anterior. Só que a gente vai transformar esse cara para utilizar o NFS. E para fazer isso aqui, eu vou criar o PVC, o Presidente Volume e o PV, que é o Presidente Volume. Tudo isso eu vou fazer manualmente. O Presidente Volume eu vou criar manualmente e a solicitação, que é o claim, vai ser feita aqui também.

**[00:46]** Agora, como é que eu posso organizar isso? Eu poderia colocar o persistent volume aqui junto com o deployment, mas o persistent volume não necessariamente faz parte do projeto, porque ele é um volume alocado estaticamente que pode ser utilizado por qualquer projeto, por qualquer aplicação. Quem faz parte do projeto de execução aqui da minha aplicação é o Presidente Volume Client, que é a solicitação de uso de um volume. Então não importa para o Presidente Volume Client qual é o tipo de volume, qual vai ser o volume utilizado, desde que ele atenda os requisitos que eu vou colocar no persistent volume claim. Então aqui, para ficar organizado melhor, eu vou fazer o seguinte, eu vou criar aqui o pv, que vai ser o persistent volume, separado do meu projeto.

**[01:38]** Lá eu só vou colocar o persistent volume claim. Certo? Então eu vou vir aqui e vou criar agora o meu persistente volume o persistente volume vai ter todos os acessos ali do meu servidor nfs certo no caso aqui eu vou criar o api version certo e agora eu vou colocar aqui o kind? Que vai ser o persistente volume, certo? Aqui eu vou colocar o metadata, eu vou definir aqui o nome, que vai ser dbpv-nfs, certo? e aqui eu vou botar a especificação vou botar aqui o spec e aí eu vou definir a capacidade não capacity certo eu vou colocar aqui como o histórico de 4 gigas poderia colocar mais aqui, sem problema, mas 4 GB está bom aqui para o nosso uso.

**[02:46]** Vou definir aqui o Access Mode, certo? E como se trata aqui de um banco de dados, eu vou colocar aqui como Read Write 11, certo? Vou colocar aqui como Read Write 11. Poderia ser Read Write Many, no caso de ser um NFS? Poderia, mas vou colocar aqui read write 11. Depois eu vou definir aqui o persistente volume reclaim policy. E aí eu vou colocar como delete mesmo, certo? Poderia colocar aqui retain, mas vou colocar como delete mesmo. Persistente volume, faz certo que dá certo.

**[03:36]** E aqui eu vou colocar um storage class name, certo? Eu vou chamar aqui de nfs static storage como foi criado aqui é um servidor nfs criado estaticamente eu vou colocar esse nome aqui certo e aí agora vem as configurações do servidor NFS, para eu poder acessar o meu volume externamente. Aqui eu vou colocar o server, vou colocar aqui o endereço do meu servidor, que no caso eu vou ver aqui em droplets, e vou ver qual é o endereço, endereço IP, deixa eu ver aqui, live.

**[04:23]** Aqui no caso eu vou pegar o endereço do NFS deixa eu ver aqui, live aqui no caso eu vou pegar aqui o endereço do nfs vou colocar aqui e eu vou colocar aqui também o path, qual é o diretório que eu vou acessar, que no caso vai ser mnt barra nfs underscore shared vai ser esse diretório aqui e também vou passar aqui o mount options, né? Que são as outras opções de montagem referentes a essa configuração aqui e eu vou colocar nfs verse igual a 4.2, dessa forma aqui beleza então criado agora o presidente volume né eu vou é aplicar esse cara e criar o meu pvc o meu presidente volume claim então vamos lá vamos agora para o terminal aqui o que que aconteceu aqui a perversão is not set a putz não botei aqui o apê e vou no caso é ver um certo vem aqui aplico vamos ver o que que vai acontecer aqui que aconteceu a accessmode ué a accessmodes vixi tô doido certo agora vamos lá beleza aqui no ctr get pv agora sim então aqui o que que eu corrigi Eu botei aqui o v1 no API version que eu não tinha colocado.

**[06:05]** E aqui o access modes. O S aqui no final. Faz parte, galera. Acontece. Às vezes escrever aqui errado. Não tem problema. Kubectl get pv. Vamos ver aqui. Olha lá. Ele foi criado. E você percebe que o status dele está como available. Por quê? Porque ele não tá sendo utilizado eu não tô utilizando ele nesse momento para utilizar ele que que eu vou ter que fazer eu vou ter que criar o presidente volume clã e mapear ele no meu pode então agora eu vou vir aqui, vou botar junto com o meu deployment o persistent volume claim. Então, eu venho aqui e vou novamente API version, aí aqui faz certo, bota o v1 certo? Coloco aqui o kind como persistent volume claim, certo?

**[07:07]** Aqui a definição. Metadata, eu coloco aqui o name como db, vou botar aqui db pvc, certo? Vou colocar aqui o spec e na especificação, aqui no meu spec, eu preciso colocar todos os requisitos que eu preciso para o volume. Porque o persistent volume claim é a solicitação de uso de um volume. Lembrando que tem que bater com o volume que eu tenho disponível. Então eu vou colocar aqui, primeira coisa, o access modes. Modes, não é molde. Então eu vou colocar aqui, primeira coisa, o access modes, eu vou colocar aqui como read, deixa eu até pegar aqui, igualzinho no pv. Vou pegar esse carinha aqui e vou colocar read, write, once, aqui exatamente como eu preciso.

**[08:04]** O storage class name nem vou pegar aqui também pra copiar da mesma forma vou botar aqui não para não ter nenhum erro de digitação colocar aqui história de classe nem me o nfc estética história só para garantir que eu estou digitando certo ok e agora eu vou fazer aqui os meus resource requests, certo? Eu vou botar aqui como resource requests. Eu vou definir como storage de 4 GB. Então aqui eu coloquei um perfil exatamente igual ao persistent volume que eu acabei de criar então se eu vir aqui agora e aplicar esse cara ele tem que funcionar eu vou fazer o seguinte antes da gente continuar aqui eu vou comentar tá todo o meu depoio e o meu serviço deixou comentar esse carinha aqui, certo? Ele não está querendo comentar?

**[09:07]** Não tem problema. Eu deixo ele aqui. Deixa eu pegar ele aqui e comentar tudo. Meu atalho aqui não está funcionando para ele comentar, mas não tem problema. Eu vou fazer o seguinte. Eu vou tirar ele aqui, certo? E vou executar aqui. O kubectl apply-f deployment. Aplico aqui. Beleza? kubectl get pvc. Olha lá. Então, aqui, ele fez o bound. Olha lá. Eu consegui linkar o meu pv com o p o PVC, com a minha solicitação de uso. Se eu vir aqui, kubectl get pv, aqui, ele está como bound. Então, agora, eles estão vinculados.

**[09:55]** O precedente volume que eu criei está vinculado com o precedente volume claim que eu acabei de criar. Então, agora, eu posso vir aqui, dar aqui no control z e mudar aqui o meu deployment certo alteração que eu vou fazer aqui é muito simples eu vou simplesmente alterar aqui a definição do volume que eu vou utilizar aqui no meu pod pô Fabrício mas você não vai mudar aqui o volume mount também não porque eu vou utilizar o mesmo nome de volume, vou utilizar o mesmo diretório, vai ser a mesma estrutura, que é o mesmo deploy e só vou mudar aqui o tipo de volume que eu vou utilizar. Ao invés de utilizar o host path aqui direto, o que eu vou fazer? Eu vou utilizar um persistente volume claim, certo?

**[10:45]** Eu vou vir aqui e vou botar persistente volume claim dessa forma aqui e aí eu coloco o claim name como db traço pvc certo? dessa forma aqui ok? e agora eu posso aplicar e esse cara vai funcionar. Eu venho aqui, vou no Apply, ele vai fazer alteração, olha lá, não alterei o PVC, ele vai criar, eu, POD, e começou a criar. Então, você percebe que se eu trabalhar sempre com o persistent volume claim, mapeando os meus volumes nos diretórios do meu container, eu tenho uma abstração exata do que eu estou utilizando como volume.

**[11:39]** Eu não sei, o POD aqui, manifesto olhando dessa forma, você nem sabe qual volume que você está utilizando. Isso é definido aqui no persistent volume claim, com o olhando dessa forma, você nem sabe qual o volume que você está utilizando. Isso é definido aqui no persistent volume claim, com o perfil de uso, e aí você vai saber exatamente no persistent volume. Então, dessa forma, você consegue ter um reaproveitamento melhor do seu manifesto, porque fica tudo abstraído aqui. Então, se eu vir aqui agora, kubectl get pod, provavelmente ele está rodando, já está rodando aqui, kubectl get service, ele está aqui independente para criar o IP, vamos esperar ele terminar. Show de bola aqui, ele terminou de provisionar o meu IP externo, agora eu posso vir aqui no meu Debiver, deixa eu abrir aqui o Debiver de novo e a gente consegue acessar lá o banco de dados, deixa eu pegar aqui, banco de dados, opa, deixa eu fechar aqui, deixa eu reabrir. Ah, tem que pegar aqui, editar conexão.

**[12:48]** No caso aqui eu vou botar o IP do nosso service. Vou testar aqui a conexão, vamos ver. Ok, um ok. Beleza. Aí eu rodo aqui, lá cadê aqui show de bola aí aqui a tabela vai estar vazia mas eu vou fazer o seguinte eu vou vir aqui cadê cadê cadê vou pegar aqui o meu script aqui e vou executar aqui a criação de novo do banco de dados e aqui também dos das informações dos registros vem aqui agora minha tabela. Deixa eu dar um refresh. Certo.

**[13:46]** Agora aqui, ó. Ver os dados. Vou visualizar as informações. Ó, show de bola. E se eu vir aqui agora. Kubectl. GetPod. Deletar aqui esse pod. Kubectl. DeletePod. Eu vou executar aqui a exclusão, beleza, vou criar, vou ver aqui ele criando o novo pod, olha lá, já criou, mas se eu vir aqui e der um refresh, atualizar aqui, ele não vai ter perdido as informações, ele não vai ter perdido as informações. Olha lá, está aqui. Opa, deixa eu ver aqui. Vamos lá, de novo. Está aqui a tabela. Ele consegue consultar de boa as informações, os dados do meu banco.

**[14:38]** Lembrando aqui o seguinte, galera. Esse cara aqui, o NFS, ele tem problemas sérios de performance por conta do acesso ser baseado em rede. Então, apesar de estar utilizando aqui como exemplo um banco de dados, eu não recomendo muito que você utilize como um banco de dados. Agora, você quer utilizar, por exemplo, para um WordPress da vida, para colocar os arquivos do wordpress sem problema nenhum, você quer utilizar para um serviço de s3 como o Minio no kubernetes, beleza não tem problema, você tem que levar em consideração o quanto de performance você precisa no acesso às informações em disco, porque isso pode impactar o que você está rodando certo mas aqui a gente conseguiu rodar é o nosso o nosso cluster aqui com o volume acessando o nfs e agora vamos só fazer um teste aqui pra gente verificar vamos fazer o seguinte vamos acessar aqui via ssh o nosso servidor nfs ver as informações vou copiar aqui vou botar aqui ssh root arroba certo aqui beleza botar aqui a minha senha ok vou vir aqui e dar um clia e dar um ls barra mnt nfs shared tá lá ó meu pgdata deixa eu botar aqui meu pgdata pgdata pgdata tá lá ó todas as informações. Então, conseguimos aí trabalhar com persistência no NFS conectando,

**[16:27]** o Kubernetes conectando a persistência do NFS.

---

← [Exemplo - NFS Storage - Servidor NFS](../m11-persistencia-de-dados-e-volume/dp06-m11-a12-exemplo-nfs-storage-servidor-nfs.md) · [Exemplo - Provisionamento Dinâmico - Introdução](../m11-persistencia-de-dados-e-volume/dp06-m11-a14-exemplo-provisionamento-dinamico-introducao.md) →
