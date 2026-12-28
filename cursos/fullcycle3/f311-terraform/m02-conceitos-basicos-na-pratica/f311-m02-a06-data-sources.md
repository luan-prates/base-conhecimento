---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Terraform"
modulo: "Conceitos básicos na prática"
aula: 6
titulo: "Data sources"
duracao: "07:07"
status: transcrita
conteudo_id: 7295
video_id: "2afe94ef-297d-4d98-9755-bf525878b197"
temas: []
---

# Data sources

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Terraform](../f311-terraform.md) › [Conceitos básicos na prática](f311-m02-conceitos-basicos-na-pratica.md)

← [Outputs](../m02-conceitos-basicos-na-pratica/f311-m02-a05-outputs.md) · [Repositório](../m03-criando-cluster-kubernetes/f311-m03-a01-repositorio.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora que a gente já falou sobre variáveis, falamos sobre output, falamos sobre resources, eu quero falar sobre mais um assunto super importante aqui, que é um camarada chamado de data sources. O que acontece? Muitas vezes o elemento que você está querendo pegar, a informação que você precisa para continuar aprovisionando toda a sua infra, por exemplo, já existe. Como que eu consigo pegar essa informação? Como que eu consigo consultar a infra que eu já tenho atualmente, para pegar essa informação para eu poder reutilizar? E é por conta disso que o Terraform tem algo que ele chama de data source. Basicamente todo o provider vai disponibilizar ou não um data source, e esse data source você pode utilizar para pegar a informação e utilizar da forma que você quiser. Então vamos ver essa parada aqui em funcionamento. Seguinte, se você olhar aqui, eu estou naquele nosso provider chamado local, e esse meu local, se você percebeu, eu tenho o resources, que é o local file, legal, que é o que a gente já fez até agora, mas nós temos também o data source, que é o local file. Qual que é a diferença do data source e local file para o resource? O resource é o camarada que vai nos ajudar a criar aquilo ali.

**[01:21]** O data source é o cara que lê essa informação. Show? Então vamos fazer um teste, vamos entender um pouco melhor como é que isso funciona, e depois eu quero dar alguns exemplos também com providers que sejam um pouco mais interessantes, vamos dizer assim, do que simplesmente o nosso local file aqui. Então o que acontece? Toda vez que você quiser trabalhar com um data source, você vai utilizar o seguinte, você vai utilizar, vai colocar aqui na frente um data, e no data você vai colocar qual que é o provider e o data source que você vai utilizar. Então nesse meu caso aqui, se você perceber, eu estou utilizando o local, que é o meu provider, e o file do nosso data source, legal? E se você olhar aqui a documentação, você vai ver aqui que eu posso especificar o nome do meu arquivo, para ele pegar essas informações, e uma vez que ele pega essas informações, ele vai retornar pra mim o valor do arquivo numa variável aqui, content, ou também como um content base64. Então vamos ver como é que isso aqui funciona. Eu vou chegar agora aqui, local file, daí eu tenho aqui file name, eu vou falar que o nome do meu file name é o meu exemplo.txt, legal? Então vamos colocar esse cara aqui, vamos rodar, vai mudar alguma coisa aqui pra mim? Vamos lá, vou dar um apply, opa, fiz alguma besteira, calma aí vamos voltar, qual que é o erro que ele me deu?

**[03:02]** Ah, eu tenho que colocar o nome do meu local file, né? Conteúdo exemplo, estou viajando, legal? Então vamos rodar o camarada aqui. Perceba que nesse momento aqui, ele rodou, a gente não mudou nada, e ele trouxe só o resultado, provavelmente ele leu, mas a gente não mandou imprimir nada, ok? Agora, olha só que interessante, eu vou pegar esse valor, eu vou colocar aqui num output novo que eu vou criar, que é chamado de datasource result aqui pra mim. E no datasource result, o que eu vou colocar aqui no final das contas? Eu vou colocar o value, e esse value aqui, eu vou simplesmente falar o seguinte, olha, ele até preencheu pra mim, né? Esse copilot só me ajuda, tá? Então eu vou colocar aqui, data, local file, conteúdo exemplo, ponto content, tá? Então vamos ver o que acontece agora nesse nosso caso.

**[04:11]** Olha só que interessante, ele trouxe aqui pra mim, datasource result, valor do output. Então se você perceber, esse meu datasource aqui, ele serve pra ler algo que já existe, tá? Então isso aí é algo importante. E se você olhar aqui no exported, ele tem aqui, base64, então eu vou colocar aqui, underline, base64 ainda aqui pra mim. Vamos ver o que acontece? Vou rodar aqui, e olha só que interessante, datasource result, ele trouxe o base64 baseado no valor do output aqui pra mim, tá? Então toda vez que você quiser pegar algo que já exista, você vai no datasource. Quando você quer realizar ações, você vai utilizar um resource, tá? A variável deixa o negócio muito mais flexível e o output exibe o que você está precisando, legal? Então isso aí é um dos pontos super importantes pra você começar a ter a base de como isso funciona. Em relação à parte do nosso datasource, aqui no nosso provider, vamos aqui num provider mais legal aqui, AWS. Eu vou chegar agora aqui, vou numa máquina EC2, você vai ver aqui que eu tenho resource e datasource. Se eu for aqui em datasource e selecionar aqui, por exemplo, EBS volume, ele vai falar o seguinte, olha só, eu quero pegar o AWS volume, eu quero pegar o cara mais recente, ele vai pegar o volume mais

**[05:54]** recente, porém filtrando onde o tipo do volume é esse, né? GP2, e filtrando o cara que tenha essa tag com o valor example. Então você consegue filtrar esses dados e eu consigo, por exemplo, ir na AWS, pegar o meu volume mais recente com essas informações, a partir desse volume eu posso utilizar a informação que eu quiser. Então isso aí, galera, faz muita diferença, porque eventualmente você vai precisar pegar dados que já existem. E pra você pegar esses dados, nada melhor do que trabalhar com datasource utilizando o nosso querido Terraform. Maravilha? Pessoal, essa foi uma base pra que você consiga ter conseguido se virar, entender um pouco a ideia principal que a gente tem do Terraform, esses principais conceitos. A partir de agora, a gente vai começar a fazer coisas mais práticas que não sejam necessariamente ficar criando um arquivo local no nosso computador.

**[06:58]** Vamos aí para o Macloud, vamos brincar e vamos ver o que a gente consegue fazer. Show de bola? Então, um grande abraço e até o nosso próximo vídeo.

---

← [Outputs](../m02-conceitos-basicos-na-pratica/f311-m02-a05-outputs.md) · [Repositório](../m03-criando-cluster-kubernetes/f311-m03-a01-repositorio.md) →
