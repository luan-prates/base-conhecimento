---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para produção"
modulo: "Sistema de build do Docker"
aula: 9
titulo: "Inspecionando manifestos de imagens"
duracao: "06:41"
status: transcrita
conteudo_id: 16424
video_id: "34bc60cd-25c3-4fd5-9733-385068091838"
temas: []
---

# Inspecionando manifestos de imagens

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para produção](../f405-docker-para-producao.md) › [Sistema de build do Docker](f405-m03-sistema-de-build-do-docker.md)

← [Tutorial - Suporte ao Windows Container](../m03-sistema-de-build-do-docker/f405-m03-a08-tutorial-suporte-ao-windows-container.md) · [Criando manifesto multi-plataforma personalizados](../m03-sistema-de-build-do-docker/f405-m03-a10-criando-manifesto-multi-plataforma-personalizados.md) →

## Transcrição

**[00:00]** Nesta aula nós vamos ver uma ferramenta que está dentro do BuildX que vai permitir que nós gerenciemos as plataformas disponíveis para uma imagem. E esse comando pode tanto nos ajudar com a visualização do que está presente dentro da imagem, como criar imagens até multiOS. Na verdade esse multiOS nós vamos ver na aula seguinte, mas vamos pensar numa situação que eu tenho uma imagem que ela vai ser distribuída para multiplataforma, mas também terá multi sistemas operacionais. Vamos pegar aqui o exemplo de uma imagem que é muito famosa, que tem sido muito utilizada pela comunidade do Java, que é o Eclipse Temorim, que vem ali o Java, tem várias versões e etc. Então aqui, nós podemos ver na parte de Tags, por exemplo, dentro de Latest, nós temos o Windows a MDMA4 e Linux a MDMA4 na mesma Imagem. Não há um taggeamento separando Linux e Windows. Podemos pegar também não só a latest como outras. Essa 24.0.1.9 aqui. Também está multiOS.

**[01:20]** É claro que o Docker Hub facilita muito essa visualização. Outros registros não são dessa forma. Vou até pegar aqui o registro da Microsoft. Nós podemos digitar aqui em cima. Na verdade o .dotnet eu já tinha digitado. Tem aqui o runtime do .dotnet. Nós vamos ver essas versões 9.0 que são voltadas para Linux. Mas se eu digitar aqui em cima win, aí eu tenho o nanoServer que nós já vimos que é uma versão que vai gerar um container Windows. Mas nós conseguimos ter informações mais completa sobre os manifestos da imagem. É essa a questão. Nós já entendemos ali que toda imagem tem um manifesto, mas também tem um índice apontando para todos os manifestos que essa imagem tem, fazendo com que a gente conheça todas as plataformas disponíveis, todas as configurações e layers de cada versão da imagem.

**[02:33]** Então, nós temos o comando docker build-x-imagine-tools. Inclusive, acho que o meu Docker Desktop não está ativo aqui no momento. Vou abri-lo aqui. Pronto. Nós vamos ter duas opções. Nós podemos criar uma imagem baseada em outras, que vai ser o que a gente vai fazer na próxima aula, ou fazer apenas uma inspeção. Vamos fazer aqui um inspect nesse eclipse temorim. Ele vai mostrar um YAML com todos os manifestos disponíveis. Então, ele mostra ali o nome, o miditype. Nós vimos isso de forma local, fazendo ali o docker save, acessando o manifesto da imagem e aquele arquivo que estava dentro de blobs Shadow e 5.6 com manifesto. Mas aqui ele está mostrando o formato de EML, que fica até mais fácil para poder ver. Então, eu tenho aqui o suporte ali no xamd64.

**[03:50]** Aí aqueles unknowns que são a attestation, aí linux-arm mais o outro attestation, aí outra versão em linux com outra plataforma mais o attestation, outro linux mais o attestation, aí tem no final aqui o windows, no caso do windows eu não sei se tem o attestation dele, mas enfim. Isso aqui é muito importante quando nós estamos fazendo a construção das imagens. Queremos publicar em produção, queremos fazer alguma verificação específica, esse comando aqui no Image Tools do BuildX vai nos ajudar bastante. Podemos até pegar um outro...

**[04:39]** Outra imagem, pegando aqui o caso da própria Microsoft, com o .NET dela. Nós vamos ver que tem apenas suporte para Linux. É multiplataforma, mas é apenas Linux. Agora, pegando o caso de um nano-server, ele vai mostrar para Windows. Aí é só tirar aqui o Docker Pool. No caso do nanocev, ele é um single manifest. Então, ele não tem aqui exatamente a arquitetura e o sistema operacional. Se a gente for em detalhes do manifest, vai acabar mostrando. Então, tem essa diferença. Quando o manifest tem uma lista, ele mostra exatamente dessa forma. Vai ter manifest dessa forma aqui no comando ou lá dentro daquele arquivo.

**[05:37]** Uma outra imagem também que ela é multiplataforma e multiOS é o hello world que nós fazemos ali o primeiro teste com o docker. Olha o tanto de coisas que tem dentro dessa imagem. Então em manifestos ela tem Linux MDM64, ARM, aí tem attestations, vai ter também o Windows. Quando você vai rodar ali no seu ambiente, o Docker vai pegar exatamente para o ambiente correto. Tem o Windows AMD 64 aqui. Então esse comando nos ajuda bastante porque muitas vezes você não está publicando no Docker Hub, porque hoje nós temos registries de tudo quanto é tipo. A Microsoft tem, a Amazon tem, a Google tem, o GitHub tem.

**[06:28]** Muitas vezes essas informações como elas estão descritas aqui não ficam claras em outros registros e você quer ter certeza do que está acontecendo. Então, esse comando aqui ajuda demais.

---

← [Tutorial - Suporte ao Windows Container](../m03-sistema-de-build-do-docker/f405-m03-a08-tutorial-suporte-ao-windows-container.md) · [Criando manifesto multi-plataforma personalizados](../m03-sistema-de-build-do-docker/f405-m03-a10-criando-manifesto-multi-plataforma-personalizados.md) →
