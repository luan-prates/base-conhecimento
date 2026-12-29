---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "S3"
aula: 2
titulo: "O que é S3"
duracao: "04:23"
status: transcrita
conteudo_id: 988
video_id: "2c4b7450-0e18-4af2-b0ab-2f73edffcafc"
temas: []
---

# O que é S3

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [S3](dp14-m09-s3.md)

← [Introdução](../m09-s3/dp14-m09-a01-introducao.md) · [Categorias armazenamento valores](../m09-s3/dp14-m09-a03-categorias-armazenamento-valores.md) →

## Transcrição

**[00:00]** Afinal de contas, o que é o S3? O nome S3, na verdade, é uma sigla de Simple Storage Service, é o serviço de armazenamento de objetos da AWS. Mas, putz, o que seriam objetos, na verdade? Objetos são qualquer arquivos que você queira armazenar nesse storage. Então, o S3 é o serviço da AWS que você pode utilizar para armazenar documentos, PDF, TXT e por aí vai. Você pode armazenar arquivos de imagem, as suas fotos. Você pode armazenar arquivos de vídeo, de áudio. Inclusive o S3 é utilizado pela Netflix para armazenar os seus vídeos então já dá para você ter uma ideia da capacidade o com escalável e performático é o s3 cara a Netflix utiliza então qualquer objeto você pode armazenar num s3 e você vai utilizar o S3 toda vez que você quiser ter um serviço de centralização de armazenamento dos seus arquivos.

**[01:10]** Você pode utilizar para armazenar os seus arquivos diretamente, você entrar lá na AWS e salvar os seus arquivos, ou você pode utilizar o S3 integrado com as suas aplicações. Então, quando você quer desenvolver aplicações escaláveis que precisam ter várias réplicas, mas vão armazenar arquivos, vão persistir dados, faz muito sentido você utilizar o S3 para ser o seu componente de armazenamento de arquivos. Você pode utilizar com diversas linguagens de programação diferentes e é uma excelente opção na hora de armazenar arquivos. Você pode utilizar com diversas linguagens de programação diferentes e é uma excelente opção na hora de armazenar arquivos de forma escalável. Sempre que você criar uma S3, você vai definir essa S3 em alguma região da AWS.

**[02:00]** Então, toda vez que você for criar ali o seu armazenamento, você vai definir em qual região você vai trabalhar. Ah, Fabrício, mas se eu quiser trabalhar com múltiplas regiões, você consegue definir a replicação desses arquivos básica do uso do S3 para aplicar com as stacks de DevOps do DevOps Pro, mas é possível você fazer isso também, é uma ferramenta extremamente poderosa, você consegue definir eventos, dá para fazer muita coisa com S3, muita coisa com S3. E toda vez que eu quero criar um local para armazenar os meus arquivos, eu preciso criar uma bucket.

**[02:54]** Então, se eu quero criar um repositório para os meus arquivos, eu vou sempre criar uma bucket definindo ela em alguma região. É importante também o seguinte, o nome da sua bucket deve ser um nome único, ou seja, ninguém no mundo pode ter criado já uma bucket com esse nome. Então, normalmente a gente coloca ali a nossa sigla de pessoal, ou coloca ali o nome da empresa na frente, vinculado ao nome do projeto, o ambiente e por aí vai, para que você consiga criar ali o seu nome de forma única. Um outro recurso irado do S3 é que você consegue armazenar os seus arquivos de forma versionada. Então imagina que você está trabalhando com diversas pessoas em um projeto e precisa armazenar várias versões diferentes de um arquivo para você conseguir fazer rollback verificar e alterações e por aí vai você consegue fazer isso com o s3 então você consegue armazenar arquivos de forma versionada é distribuindo em várias regiões criando ali redundância você tem alta performance utilizando esse serviço.

**[04:08]** Bom, então agora que você já sabe o que é um S3, como funciona S3, vamos falar agora sobre os valores e como é cobrado o S3 no próximo vídeo.

---

← [Introdução](../m09-s3/dp14-m09-a01-introducao.md) · [Categorias armazenamento valores](../m09-s3/dp14-m09-a03-categorias-armazenamento-valores.md) →
