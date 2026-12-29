---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "S3"
aula: 3
titulo: "Categorias armazenamento valores"
duracao: "07:28"
status: transcrita
conteudo_id: 989
video_id: "40506dcf-3ff0-4f9b-b6b2-ba4c842010e6"
temas: []
---

# Categorias armazenamento valores

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [S3](dp14-m09-s3.md)

← [O que é S3](../m09-s3/dp14-m09-a02-o-que-e-s3.md) · [Link uteis](../m09-s3/dp14-m09-a04-link-uteis.md) →

## Transcrição

**[00:00]** Agora, vamos falar sobre os valores do S3. Mas antes, é importante você entender o seguinte, existem categorias diferentes de armazenamento no S3. Por que isso? Porque dependendo do que você vai utilizar, o objetivo desse armazenamento, você precisa ter comportamentos e disponibilidades diferentes. Então, com isso também vai ser impactado o valor. Mas como assim, Fabrício? O que você está querendo dizer com isso? Vamos imaginar um cenário. Você está trabalhando ali, criando o seu portal de notícias, seu WordPress, e você vai precisar de um serviço de armazenamento de arquivos para trabalhar com várias réplicas do seu WordPress. Esses arquivos que você vai utilizar no WordPress, as imagens, arquivo HTML, vídeo e por aí vai, eles precisam ter alta performance, uma latência muito baixa e uma disponibilidade muito rápida, imediata, porque esses arquivos vão ser consumidos pelo seu serviço constantemente e de forma imediata porque esses arquivos eles vão ser consumidos pelo seu serviço constantemente e de forma imediata então você precisa utilizar uma categoria de serviço pelo s3 que ser que tenha esse comportamento que normalmente é a estanda que é a principal ali e dessa forma você vai ter uma resposta um tempo de resposta baixo você vai ter uma disponibilidade praticamente imediata desses arquivos agora imagina que você vai utilizar essa bucket esse serviço do s3 para fazer backup fazer backup ali do banco de dados. Fazer backup dos seus logs.

**[01:46]** Ali com Elasticsearch, com lock e por aí vai. Você pode utilizar o S3 para isso. E essas informações, dependendo do tempo que se vai passando ali para esse backup, você não precisa ter uma disponibilidade imediata. Você não precisa desses dados de forma imediata, vai, você consegue esperar alguns minutos, algumas horas, até recuperar essa informação, e aí com isso, você consegue definir uma categoria que tenha esse comportamento, que é aqui, vendo na tela o Glacier, certo E aí, com isso, você vai ter um custo muito menor. E aí, você consegue adequar o seu uso conforme você tem a necessidade em relação ao negócio, a solução que você está desenvolvendo e implementando.

**[02:42]** Então, aqui na página do S3, eu tenho aqui as categorias de armazenamento. E aqui eu tenho diversos tipos de categorias diferentes. Eu tenho o Standard, eu tenho a S3 Intelligent Tire, eu tenho a S3 Express One Zone, onde eu vou ter ali só uma zona de disponibilidade. Então, se essa zona de disponibilidade então se essa zona de disponibilidade cair o teu serviço vai estar fora então é importante você ter atenção em relação a isso tem o Glace ali por aí vai o link dessas classes, dessas categorias de armazenamento vão estar aí embaixo para você consultar, e aqui ele fala exatamente qual é a característica de cada uma dessas classes dessas categorias, e aqui embaixo você tem uma tabelinha que te dá exatamente a característica e a comparação de cada uma delas certo? e você consegue ter inclusive inclusive, o tempo de resposta latência do primeiro byte, ou seja, quanto tempo leva para você começar a recuperar esse arquivo. Então, aqui, S3 Standard, você vai ter a resposta imediata.

**[04:02]** Aqui, quando a gente trabalha com Glacier, você leva minutos ou horas. Se eu botar aqui mais para o lado, você vê que eu tenho aqui o Glacier Deep Archive, que leva horas para você acessar. Inclusive, ele fala aqui, o Glacier Flexible, você vai utilizar para backup e armazenamento de arquivos, arquivamento de dados. Aqui no Glacier Deep Archive, você vai utilizar para arquivamento de dados que são raramente acessados. E aí você vai ter um custo muito baixo de armazenamento. Aqui eu tenho a disponibilidade dos meus arquivos. E aqui ele mostra as zonas de disponibilidade quantas zonas de disponibilidade você consegue definir para esse seu arquivo um ponto muito importante a classe de armazenamento ela é vinculada ao arquivo que você está armazenando na bucket, não é a bucket você pode ter uma bucket que tenha arquivo que você está armazenando na bucket, não é a bucket você pode ter uma bucket que tenha arquivos que utilizam a classe standard e deep archive Glacier deep archive é dentro da mesma bucket, que é vinculado ao arquivo, você consegue fazer regras ali para diretório e tudo mais mas é importante você entender que isso é vinculado ao arquivo.

**[05:28]** Então, é importante você dar uma olhada aqui nessa documentação. E aqui, na outra aba, que vai estar o link aí embaixo também, na plataforma, eu tenho a definição de preço. Então, aqui ele mostra, no standard, os primeiros 50 terabytes por mês vão ser 23 dólares por giga, o preço do armazenamento. Você tem também aqui a cobrança por transferência de dados, dependendo da sua categoria, isso muda. Então aqui, por exemplo, os primeiros 50 teras por mês são 23 dólares. Depois ele vai diminuindo aqui. Agora vamos dar uma olhada lá no Deep Archive. Se você olhar aqui, o armazenamento dele é de 0,00099 dólares por giga.

**[06:21]** Então você vê que tem muita diferença na categoria, na classe que você define. Então é importante você entender qual é o ciclo de vida do arquivo que você vai utilizar, qual vai ser a finalidade dele, se você pode ter uma recuperação mais prolongada para você utilizar a classe correta e conseguir economizar no seu projeto. Porque é muito legal utilizar a cloud, mas também com um planejamento correto, você consegue ter ali o máximo de resultado com o mínimo de investimento. Então, eu, se eu fosse você, eu pegaria aqui essas duas partes da documentação dá uma lida para você entender não precisa decorar porque você sempre vai ter ali o documento e isso aqui varia bastante, então não precisa decorar, mas entenda ali a finalidade dessas classes de armazenamento, dá uma comparada aqui nos preços para você entender qual é o mais adequado para o que você vai utilizar

---

← [O que é S3](../m09-s3/dp14-m09-a02-o-que-e-s3.md) · [Link uteis](../m09-s3/dp14-m09-a04-link-uteis.md) →
