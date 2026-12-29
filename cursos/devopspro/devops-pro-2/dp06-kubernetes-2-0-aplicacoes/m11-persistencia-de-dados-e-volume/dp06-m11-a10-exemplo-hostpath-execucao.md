---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Persistência de Dados e Volume"
aula: 10
titulo: "Exemplo - HostPath Execução"
duracao: "13:45"
status: transcrita
conteudo_id: 765
video_id: "e2836141-b826-45cb-a3c5-49ece1557797"
temas: []
---

# Exemplo - HostPath Execução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Persistência de Dados e Volume](dp06-m11-persistencia-de-dados-e-volume.md)

← [Exemplo - HostPath Introdução](../m11-persistencia-de-dados-e-volume/dp06-m11-a09-exemplo-hostpath-introducao.md) · [Exemplo - NFS Storage - Introdução](../m11-persistencia-de-dados-e-volume/dp06-m11-a11-exemplo-nfs-storage-introducao.md) →

## Conteúdo

```yaml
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

Script SQL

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

**[00:00]** Bom, então vamos lá. Vamos começar aqui a criar o nosso primeiro exemplo. Como eu disse, o HostPath trabalha com um ambiente mais local. Ele utiliza só os recursos do Cluster Kubernetes. Então aqui eu vou utilizar o K3D para fazer a criação do Cluster. Você poderia também utilizar o Kind sem problema nenhum. Só teria que mudar aqui alguns pontos. Mas eu recomendo que você siga aqui junto comigo se você tiver trabalhando com outro ambiente eu tenho certeza que você vai conseguir adaptar sem problemas também certo então vamos lá deixa eu compartilhar aqui cluster kubernetes eu vou utilizar aqui o que cai aqui né o k3d cluster create vou colocar aqui no caso vários nós aqui para simular esse ambiente eu recomendo que você faça também porque com um worker node só você não vai ter aqui a experiência completa. Então, eu vou vir aqui, cluster create, vou botar aqui servers, botando aqui 3, e eu vou botar aqui agents também 3, certo?

**[01:15]** Vou botar aqui o "-p", vou fazer um port-by. No caso, eu vou rodar aqui como exemplo o banco de dados PostGrid. rodar aqui como exemplo o banco de dados postgri então vou mapear aqui a porta 5 4 3 2 lá com a porta 30 mil certo e aqui no caso são dois pontos não faz certo dá certo 30 mil arroba load balance certo deixa eu ver aqui beleza e aí eu vou executar aqui a criação do meu cluster kubernetes vamos esperar ele terminar para a gente continuar tá aqui ó criado o meu cluster kubernetes eu viro aqui o kubectl get nodes tá aqui ó criado bonitinho três servers três agents ou control planes e worker nodes então agora vamos começar aqui a rodar o exemplo eu tenho aqui já o deployment criado do postgre certo sem utilizar volume esse código né esse manifesto ele vai estar embaixo na plataforma porque a gente já criou isso aqui algumas vezes não faz sentido a gente pegar do zero então tá aqui a base está embaixo a base para você utilizar no caso é que eu tô mapeando aqui o no de porte 30 mil utilizando aqui a porta 5 432 vai funcionar de boa aqui certo então ok vamos lá vamos fazer o seguinte então vamos executar aqui o cubitctl apply menos f deployment certo e aplicar

**[02:57]** esse cara ele vai criar aqui e agora o que que eu vou fazer aqui eu vou abrir o de Bíblia que é uma aplicação cliente de banco de dados eu não lembro se eu já falei aqui sobre o de Bíblia eu acho que a gente já utilizou aqui no curso mas de qualquer forma eu vou colocar o link aí de download para você fazer a instalação, certo? Ele funciona em Windows, Linux, Mac, sem problema nenhum. Você vai poder utilizar numa boa. Então, aqui, eu já tenho até configurado aqui o meu banco, mas eu vou abrir aqui na edição de conexão. Ou você pode vir aqui e adicionar uma conexão nova, certo? No caso aqui, eu vou editar.

**[03:43]** E vou só conferir aqui as informações localhost cubnews cubnews e aqui a senha exatamente como eu fiz aqui certo é esse pgdata é novidade mas a gente vai falar sobre ele daqui a pouquinho eu vou então aqui testar a conexão funcionou beleza deu ok e aqui eu vou abrir o cliente está aqui ó meu banco de dados cubnews tem aqui esquema tabela tá aqui tudo certo lógico não tem nenhuma tabela eu vou fazer agora o seguinte eu tenho aqui um script de criação de banco de dados que vai estar aí embaixo também não vou entrar em detalhes em relação ao script é só aqui a gente executar e a gente vai abrir aqui eu vou criar um novo script e vou colar aqui esse script eu vou selecionar aqui a criação de tabela executar criei beleza executar aqui, criei, ok. Então, está tudo funcionando aqui numa boa. Então, o que eu vou fazer aqui agora?

**[04:49]** Eu tenho aqui o banco de dados criado, mas esse banco de dados, ele está criado aqui no meu ambiente Kubernetes da maneira que não deve ser criada. Eu não mapeei volume, eu não estou persistindo ali corretamente as informações, utilizando ali o meu volume externo. Então, se eu perder esse container, porque o container é efêmero, eu vou perder tudo. Porque todas as informações estão sendo armazenadas no sistema de arquivos do container, e assim que o container morre, morre também o sistema de arquivos. Então, vamos rodar essa simulação agora. Eu vou executar aqui, kubectl get pod, eu tenho aqui o meu pod rodando, e eu vou executar ele aqui.

**[05:42]** kubectl. Delete pod. Deleto aqui. Executo. Ele deletou. Vamos ver aqui. Kubectl. Get pod. Está lá criando o meu container aqui. Provavelmente ele está rodando em outro worker node. Já está rodando aqui. Agora vamos ver o que que vai acontecer aqui vamos conferir aqui eu vou ver aqui na acessar a tabela tá lá ó vazio eu vou até fechar aqui não vou não salvar já perdi aqui as informações agora vamos ver como mapear aqui o volume, vamos criar o volume e mapear o diretório correto para a gente não perder mais as informações.

**[06:28]** Eu vou abrir de novo aqui o meu Vest Code, certo? E agora, a primeira coisa que eu vou ter que fazer é declarar o volume aqui no meu pod. Como eu estou utilizando o HostPath, o HostPath tem a criação estática, é manual, eu que vou definir ali o host path, então eu não vou criar ali storage class, não vou criar pvc, o persistent volume claim, o pv, nada disso, eu vou vir aqui, simplesmente, e vou declarar aqui os volumes, certo? Vem aqui, volumes, lembrando como eu tô declarando a nível de pode o volume o volume ele é declarado no pode eu tenho que botar aqui ó no mesmo nível que o container certo então eu venho aqui e agora eu vou declarar aqui o volume eu posso declarar vários volumes né dentro do pódio então aqui eu tenho que declarar no yaml como uma lista coloca aqui o nome que vai ser DB traço vol certo vou declarar aqui o tipo de volume que eu vou utilizar que vai ser o host path certo e aqui eu vou declarar qual vai ser o diretório na qual vai ser o path que eu vou utilizar ali como volume no meu worker node.

**[07:49]** No caso vai ser o barra K3D barra images, certo? E aqui eu vou declarar como um tipo diretório, directory, certo? Então, beleza, criei aqui a declaração do volume e agora eu vou mapear esse volume aqui no meu container. Lembrando, eu declaro o volume no pod e mapeio no container, ou nos containers, eu posso também mapear esse volume em diretórios de qualquer container que faça parte do meu pod. Inclusive, se eu tiver mais containers, eu posso mapear em todos, utilizando o padrão side cap, a troca de informação que a gente já falou aqui antes.

**[08:36]** Então, agora, eu vou botar aqui o volume mount, volume mounts, que eu posso montar também em vários diretórios, eu posso montar vários volumes como diretório no meu container. Boto aqui o name, que no caso vai ser o nome do volume que eu vou utilizar. Boto aqui, certo? E agora eu vou botar aqui o mountpf. Opa, mountpf. Eu vou fazer o que? Eu vou declarar esse diretório aqui, por quê? O pgData, essa variável de ambiente pgData, ela serve para definir qual diretório que você vai utilizar para persistir as informações do post-gri, certo? Ele tem lá o seu default, mas quando eu utilizo o volume, eu gosto de definir aqui um customizado.

**[09:28]** Então, eu vou pegar aqui e vou definir exatamente esse aqui. Na verdade, eu vou fazer isso aqui. Eu vou botar o data e aqui eu vou definir o sub-ipf, que vai ser o pgData. Vai ser aqui o pgData. Beleza? Vai ser aqui, ó. O pgData. Beleza? E aí, a gente agora tem aqui o volume criado. Nós temos aqui o volume mount, o volume. Certo? E vamos recriar esse cara, só que agora utilizando o volume. kubectl apply-f deployment. Ele vai recriar aqui volume kubectl apply menos f deployment ele vai recriar aqui kubectl get pod está aqui recriando agora vamos dar uma olhada aqui em um outro detalhe kubectl get pod menos o wide a gente vê aqui onde ele está sendo criado ele está sendo criado ele está sendo criado no container que está representando aqui uma máquina K3D K3S Default Agent 1 no caso eu vou copiar esse cara esse carinha vai ser importante vou colocar ele aqui no notepad, para a gente não perder o nome desse carinha, certo?

**[10:48]** e eu vou ver aqui agora clube ctr get pode tá aqui ó é sendo executado e agora se eu verificar aqui no de bíblia na deixa eu ver aqui Vamos lá, vou atualizar aqui Vamos tentar aqui, ó Tá aqui a tabela vazia, né? Sem tabela nenhuma Vamos abrir aqui o script E eu vou de novo pegar aqui o meu SQL Vou colocar aqui, selecionar E aqui eu vou selecionar e executar também beleza agora eu vou ter aqui a minha tabela deixa atualizar aqui beleza tá aqui notícias ok ele já foi aqui criado certo vou tirar aqui não vou salvar e agora eu vou fazer o seguinte Eu vou executar aqui a exclusão desse pod.

**[11:46]** kubectl delete pod. E aí eu vou vir aqui, certo? E vou executar aqui. Delete. Vamos ver o que vai acontecer. kubectl get pod. Está lá, já está sendo executado. Vamos ver onde é que ele tá sendo executado Menos, ó, o ID Agora ele tá no server 2 Beleza E se eu atualizar aqui O que vai acontecer? Vamos ver aqui Vamos atualizar Beleza, tá lá, ó Beleza, tá funcionando Agora, vamos fazer uma coisa aqui vamos fazer um teste é eu vou entrar dentro do meu container que tá sendo ali o worker Node que tem ali o meu meu volume mapeado na vou ver aqui cubctl é o melhor eu vou ver aqui ó docker container ls, vou verificar aqui, cadê?

**[12:48]** É esse carinha aqui, default agent 1. Então, eu vou fazer aqui o seguinte, eu vou vir aqui, docker exec-it, vou botar aqui o nome do container, e vou executar o barra bin barra sh eu vou usar o sh porque eu acho que não tem um bash, deixa eu confirmar aqui, não tem bash, é que é baseado no alpine essa imagem beleza tem aqui agora eu tenho diretório k3d se eu entrar aqui só dá um ls em K3D images executo tá lá o pgdata eu tenho diretório pgdata lá se eu vir aqui pgdata tem aqui o outro pgdata que eu criei o sub path e aqui ó eu tenho todas as informações do postgri então ele mapeou o volume para mim

---

← [Exemplo - HostPath Introdução](../m11-persistencia-de-dados-e-volume/dp06-m11-a09-exemplo-hostpath-introducao.md) · [Exemplo - NFS Storage - Introdução](../m11-persistencia-de-dados-e-volume/dp06-m11-a11-exemplo-nfs-storage-introducao.md) →
