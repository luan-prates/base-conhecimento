---
tipo: aula
curso: "Programa Profissional de Elite"
disciplina: "Eventos"
modulo: "Maratona DevOps + IA - Segunda Edição (Novembro de 2025)"
aula: 6
titulo: "Dia 01 - Docker Hub"
duracao: "11:59"
status: transcrita
conteudo_id: 1358
video_id: "bf0745d5-1fab-4737-a720-9f3fd5723509"
temas: []
---

# Dia 01 - Docker Hub

[Programa Profissional de Elite](../../00-programa-profissional-de-elite.md) › [Eventos](../pe01-eventos.md) › [Maratona DevOps + IA - Segunda Edição (Novembro de 2025)](pe01-m02-maratona-devops-ia-segunda-edicao.md)

← [Dia 01 - Imagens Docker](../m02-maratona-devops-ia-segunda-edicao/pe01-m02-a05-dia-01-imagens-docker.md) · [Dia 01 - Introdução ao Kubernetes](../m02-maratona-devops-ia-segunda-edicao/pe01-m02-a07-dia-01-introducao-ao-kubernetes.md) →

## Transcrição

**[00:00]** Então, agora, eu tenho aqui a imagem da minha aplicação. Se eu vir aqui, doc image ls, eu tenho aqui a imagem criada da minha aplicação. desse carinha aqui, beleza? Agora, eu quero que vocês em casa executem essa minha aplicação, certo? Só que, o que acontece? Para vocês executarem essa minha aplicação em container, como eu fiz aqui, vocês precisam da imagem. E para vocês criarem essa imagem, vocês vão precisar do Dockerfile, não é verdade? Eu preciso mandar o meu projeto pra vocês, docker file, a parada toda, vocês executarem docker build pra construir a imagem e por aí vai. Cara, não é prático isso, não é eficiente. Puts, todo mundo tem que ficar construindo localmente a imagem? Não faz sentido. Cara, eu tenho o benefício do docker register lá, eu tenho um docker hub.

**[01:04]** para poder subir as minhas imagens e outras pessoas utilizarem, meu cliente utilizar, você utilizar, minha equipe utilizar e por aí vai. Então, o próximo passo para colocar a minha imagem de uma forma que outras pessoas utilizem é colocar no meu Docker Hub, que vai ser o meu repositório de imagens, ok? Então, Para fazer isso, a primeira coisa que você vai ter que fazer é ter um cadastro no Docker Hub. Você precisa vir aqui em hub.docker.com. Vou colocar aqui para você. E aí você vai fazer o cadastro. O cadastro no Docker Hub é gratuito. Você não paga para fazer aqui esse cadastro. Você vai entrar aqui em Sign In e vai fazer o seu cadastro.

**[01:56]** Ok? No meu caso aqui, eu já tenho uma conta no Docker Hub, então não vou fazer aqui de novo, mas você precisa fazer aí o seu cadastro. Não paga nada, não precisa de cartão de crédito, nada disso, tá? Então faz aí o cadastro de vocês, caso você ainda não tenha. Coloca seu e-mail, coloca seu nome e faz aqui o cadastro, tá? No meu caso, eu já tenho. Deixa então eu abrir aqui, hub.docker.com e aí Deixa eu autenticar aqui. Deixa eu ver aqui. Tá aqui. Esse aqui é o meu Docker Hub, certo? Você vai ver que, cara, eu tenho uma porrada de imagem aqui disponibilizada, tá? Tem aqui, ó, gerador de CPF, encontro stack, por aí vai, tá? Tem aqui uma porrada.

**[02:43]** Cada um desses caras aqui, cada um desses registros é um repositório, é um projeto diferente. E aí você pode ter vários projetos diferentes, desde que, no caso de vocês que não fizeram a conta paga, estão usando a conta gratuita, vocês precisam ter o repositório com visibilidade pública. Se você olhar aqui, O meu repositório é público. Você pode ter quantos repositórios públicos você quiser. Se você quiser ter repositório privado, aí você tem que assinar, se não me engano, a 6, 7 dólares, alguma coisa assim. Aqui em Billing, você consegue ver o valor. No meu caso, não vai aparecer. Por quê? Porque como eu faço parte do programa Docker Captain, é como se fosse o MVP só aqui da Docker A Docker, ele condecora criadores de conteúdo, influenciadores de tecnologia que fazem conteúdo sobre Docker eles condecoram com esse título de Docker Captain. E aí eu tenho acesso à conta da Docker aqui com repositórios privados, então não aparece aqui para mim. Mas vamos entrar aqui com uma aba anônima e aí a gente pode ver aqui o valor. Quer ver? Deixa eu ver aqui o valor. Cadê aqui o valor? Pricing, pricing, cadê? Deixa eu ver aqui.

**[04:10]** Docker, Hub, Price. Aqui. Se não me engano é 7 dólares, alguma coisa assim. Cadê? Price. Deixa eu ver aqui. Não, 11 dólares. 11 dólares, tá? Aumentou. Era 7 dólares, 9 dólares, aumentou aqui para 11. Então, por 11 dólares, você consegue criar os seus repositórios, tá? Vai a projetos privados, cara? Vale a pena. Então, assim, você pode criar aqui, pagar a versão... Ah, porque 9 é anual. pagando por mês é R$11. Mas você vai fazer aqui o seu cadastro. Mas, cara, isso aqui é opcional. Você pode colocar aí dessa forma aqui, tá? Sem problema nenhum. Pode colocar público aqui sem problema nenhum, beleza? Vai funcionar numa boa. E aí você vai criar aqui então a sua conta e a gente vai subir, beleza? Então vamos fazer isso, tá? Vamos fazer isso aqui agora. Só que tem um detalhe importante.

**[05:12]** Se você reparar, a minha imagem aqui, ela está aqui armazenada com o nome conversão de distância. Se eu tentar subir a minha imagem dessa forma aqui, que está conversão de distância, eu não vou conseguir. Essa imagem aqui, se eu tentar subir a imagem simplesmente conversão de distância, o Docker não vai entender para onde que ele vai enviar. Pô, imagem essa de quem é, para onde vai, ele não vai entender. Por quê? Porque para você trabalhar com repositórios docker e também de imagens em geral, você precisa ter um padrão de nomenclatura. Percebe que todos os meus repositórios têm. Aqui, Fabrício Veronês, gerador CPF. Fabrício Veronês, encontro stack labs. Fabrício Veronês, bootcamp, papapá.

**[06:06]** Perceberam isso? Por quê? Esse é o padrão de nomenclatura da imagem docker. Como é que funciona? O padrão de nomenclatura tem que seguir o seguinte formato. Ele tem que seguir aqui o formato baseado no namespace repositório e a tag. Fabrício, não entendi nada. O que é isso? O namespace aqui é o usuário da conta. No caso aqui, Fabrício Veronese. Digamos que, sei lá, o Júnior Fernandes criou ali a conta dele. Júnior Fernandes. Qual vai ser o namespace dele? Júnior Fernandes. Digamos que o Gustavo Gustavo Seabra, ele criou também a conta dele, mas putz, Gustavo Seabra já tinha lá alguém, já tinha um Gustavo Seabra lá, alguém já criou, putz, ele teve que criar um outro namespace, ele botou lá Gus Seabra. Qual vai ser o namespace dele? Gus Seabra. O Lucas Alves botou lá Luca, Lucão, sei lá, Lucão, botou lá, vai ser Lucão. Então é o usuário que você vai colocar. Então é importante você ter isso definido, certo? Então, Aqui, no meu caso, vai ser Fabrício Veronês. Agora, qual vai ser o meu repositório? Conversão de instância. Eu vou fazer até diferente aqui, eu vou botar Bootcamp Conversão de Instância, para a gente ter aqui um nome diferente, provavelmente,

**[07:47]** conversão de distância eu já tenho tá e aí a tag ela vai ser a versão da minha imagem então aí eu vou botar v1 v2 v3 toda vez que eu criar uma nova versão eu vou incrementar esse cara beleza então vamos fazer isso vamos criar com esse nome aqui então agora vamos lá eu vou ver aqui E vou fazer aqui essa nomeação. Eu poderia vir aqui e executar o docker build-t e parará, colocando aqui tudo, certo? Mas eu não vou fazer isso. Por quê? Porque eu já tenho essa imagem. Essa imagem já existe. Eu posso simplesmente adicionar esse nome na imagem. Pra isso eu uso o docker tag, certo?

**[08:40]** eu uso aqui o docker tag conversão distância aí bota fabrício veranês bootcamp conversão distância v1 executo e foi lá e adicionou se eu vir aqui agora docker image ls conversão distância e aí a pô mas o conversão distância ainda tá aqui tá tá aqui mas não tem problema porque aqui ó o image id é igual então aqui ó é a mesma imagem Só que ela está com os dois nomes, certo? E aí, agora, eu posso subir essa imagem. Mas, antes de a gente subir essa imagem, eu tenho que autentificar a minha conta da Docker, a minha conta aqui do Docker Hub, aqui no meu Docker local. Para isso, eu tenho o comando docker login.

**[09:29]** certo mas antes eu vou fazer o seguinte eu vou dar um logout aqui eu vou remover as credenciais que eu já tinha autenticado então vem aqui ó doc login executo a lá beleza ele vai abrir aqui o navegador eu vou fazer autenticação aqui ó tá aqui ele vai pedir aqui o meu código o código que eu vou colocar tá aqui coloca aqui continue beleza vou confirmar vai lá parabéns beleza Olha lá, autenticou. Login feito com sucesso. E aí, vamos lá. Dou um cria. E aí, agora eu posso subir a minha imagem. Para isso, eu vou utilizar o comando docker push. E aí, eu coloco aqui o nome da minha imagem. Cadê? Qual foi o nome? Deixa eu pegar aqui.

**[10:22]** vamos lá e aí vai subir a imagem para mim ela subiu beleza está subindo beleza se eu atualizar aqui e agora eu tenho aqui ó o bootcamp conversão distância aqui ó a minha imagem viu beleza e aí agora se eu vir aqui ó e a docker com um tênis run Ah, eu tenho já um codão, né? docker container ls. Cadê? Vou matar aqui esse carinha aqui. docker container rm menos f. Opa! docker container rm menos f. Deixa eu ver aqui. docker container rm menos f.

**[11:19]** Ah, foi. Então agora, docker container run menos d, menos p, oito mil, oito mil. Pego aqui a minha imagem. Cordei aqui e aí eu boto aqui, ó. localhost 8000 a conversão de distância certo se eu pegar aqui agora o mesmo comando vou colocar aí para vocês deixa eu ver aqui botei aqui o comando e aí se vocês rodarem aí vai

---

← [Dia 01 - Imagens Docker](../m02-maratona-devops-ia-segunda-edicao/pe01-m02-a05-dia-01-imagens-docker.md) · [Dia 01 - Introdução ao Kubernetes](../m02-maratona-devops-ia-segunda-edicao/pe01-m02-a07-dia-01-introducao-ao-kubernetes.md) →
