---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker para desenvolvimento"
modulo: "Dockerfile para desenvolvimento"
aula: 2
titulo: "Escolha da imagem FROM"
duracao: "04:34"
status: transcrita
conteudo_id: 14674
video_id: "60eb88cb-b415-4681-a7a3-3bb855d21a0b"
temas: []
---

# Escolha da imagem FROM

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker para desenvolvimento](../f403-docker-para-desenvolvimento.md) › [Dockerfile para desenvolvimento](f403-m03-dockerfile-para-desenvolvimento.md)

← [Escolha do nome de arquivo Dockerfile](../m03-dockerfile-para-desenvolvimento/f403-m03-a01-escolha-do-nome-de-arquivo-dockerfile.md) · [Pre-ferramentas da imagem](../m03-dockerfile-para-desenvolvimento/f403-m03-a03-pre-ferramentas-da-imagem.md) →

## Transcrição revisada pela plataforma

Quando vamos montar um Dockerfile para desenvolvimento, a primeira coisa que devemos pensar é qual imagem vamos utilizar. Já falamos que em desenvolvimento não nos preocupamos muito com o tamanho da imagem, mas ela deve ser rápida e segura. A escolha da imagem passa por dois pontos. A imagem deve ser o mais próximo possível do ambiente de produção ou a mesma, para evitar surpresas ao publicar e manter o software. A imagem deve ser compatível com o ambiente de execução, ou seja, ela precisa suportar as ferramentas e libs que a aplicação precisa para rodar. Não adianta nada pegar uma imagem baseada em Alpine Linux, que normalmente é bem pequena, se a aplicação precisa de libs que não são compatíveis com Alpine, por exemplo.

Normalmente, as imagens oficiais do Docker são as melhores opções, porque são mantidas pela comunidade, atualizadas constantemente e mais seguras. Por exemplo, se você precisa de uma imagem do Node, a imagem do Node que está no Docker Hub, a imagem oficial, é a melhor, é a melhor, porque é mantida pela própria OpenJS Foundation. Evite usar imagens que não são oficiais, porque isso aumenta o risco de segurança e de compatibilidade. Já foi feita uma pesquisa que mostrou que 60% das imagens do Docker Hub têm vulnerabilidades. Então, é bom ficar atento.

Escolher uma imagem pequena é bom, porque você começa com o mínimo de ferramentas e libs, e vai adicionando conforme for necessário. Isso torna o ambiente até mais limpo, organizado e seguro. Quanto menos coisas, menos problemas. Normalmente, as imagens menores são Alpine Linux, que termina em dois pontos alpine ou traço alpine, Debian Slim, que é uma derivação do Debian bem pequeno, termina em :slim ou - slim, Buzzbox, que termina com :buzzbox ou - buzzbox, é um Linux padrão, só tem os comandos mais básicos, Scratch, é aos mais básicos. Scratch é a imagem mais básica que tem, que você encontra no Docker Hub. É a imagem que você usa quando quer criar uma imagem do zero, ela não tem nada, é a imagem mais básica. Ou Distroless, são imagens que não tem shell, não tem nada, é só a linguagem de programação ou a aplicação que você quer rodar. É uma imagem muito segura. Você vai encontrar imagens desse tipo produzidas pela Google, pela Docker, Red Hat, Amazon e Microsoft. São imagens também muito seguras.

Enfim, para cada linguagem de programação você vai encontrar distribuições diferentes, então é bom pesquisar e ver qual é a melhor opção para você. Então, tente utilizar logo inicialmente imagens bem pequenas para o seu desenvolvimento.

Como nós vamos criar ou dockerizar um projeto Node, então no meu Dockerfile de dev eu vou usar uma imagem oficial do Node na versão 22.8.0 - slim, que é a última versão que eu tenho aqui no momento, mas poderia ser qualquer versão, isso não importa. Mas eu estou então derivando essa imagem de um Debian slim, que é uma imagem bem pequena. Se formos olhar aqui em tags, essa imagem tem aproximadamente 73 MB. Esse valor aqui é compressado, mas é uma imagem bem pequena. Ela já vem com gerenciador de pacote como apt, é derivado de Debian e outras coisas também que já são úteis. Ela é pequena, mas nem tanto assim. Uma imagem alpine até seria menor que essa, mas acaba que trabalhar com um derivado de um Debian vai acabar sendo mais simples. Olha só, o alpine é um pouquinho menor. Então já está definida aqui a nossa imagem, vamos continuando a construção desse Dockerfile para Debian.

Então é isso, e até a próxima.

## Transcrição

**[00:00]** Salve Deus, beleza? Quando vamos montar um Dockerfile para desenvolvimento, a primeira coisa que devemos pensar é qual imagem vamos utilizar. Já falamos que em desenvolvimento não nos preocupamos muito com o tamanho da imagem, mas ela deve ser rápida e segura. A escolha da imagem passa por dois pontos. A imagem deve ser o mais próximo possível do ambiente de produção ou a mesma, para evitar surpresas ao publicar e manter o software. A imagem deve ser compatível com o ambiente de execução, ou seja, ela precisa suportar as ferramentas e libs que a aplicação precisa para rodar.

**[00:49]** Não adianta nada pegar uma imagem baseada em Alpine Linux, que normalmente é bem pequena, se a aplicação precisa de libs que não são compatíveis com Alpine, por exemplo. Normalmente, as imagens oficiais do Docker são as melhores opções, porque são mantidas pela comunidade, atualizadas constantemente e mais seguras. Por exemplo, se você precisa de uma imagem do Node, a imagem do Node que está no Docker Hub, a imagem oficial, é a melhor, É a melhor, porque é mantida pela própria OpenJS Foundation. Evite usar imagens que não são oficiais, porque isso aumenta o risco de segurança e de compatibilidade. Já foi feita uma pesquisa que mostrou que 60% das imagens do Docker Hub têm vulnerabilidades.

**[01:41]** Então, é bom ficar atento. Escolher uma imagem pequena é bom, porque você começa com o mínimo de ferramentas e libs, e vai adicionando conforme for necessário. Isso torna o ambiente até mais limpo, organizado e seguro. Quanto menos coisas, menos problemas. Normalmente, as imagens menores são Alpine Linux, que termina em dois pontos alpine ou traço alpine Debian Slim, que é uma derivação do Debian bem pequeno Termina em dois pontos slim ou traço slim Buzzbox, que termina com dois pontos buzzbox ou traço buzzbox É um Linux padrão, só tem os comandos mais básicos Scratch, é aos mais básicos. Scratch é a imagem mais básica que tem, que você encontra no Docker Hub.

**[02:36]** É a imagem que você usa quando quer criar uma imagem do zero, ela não tem nada, é a imagem mais básica. Ou Distroless, são imagens que não tem shell, não tem nada, é só a linguagem de programação ou a aplicação que você quer rodar. É uma imagem muito segura. Você vai encontrar imagens desse tipo produzidas pela Google, pela Docker, Red Hat, Amazon e Microsoft. São imagens também muito seguras. Enfim, cada linguagem de programação você vai encontrar distribuições diferentes, então é bom pesquisar e ver qual é a melhor opção para você. Então, tente utilizar logo de cara imagens bem pequenas para o seu desenvolvimento. Como nós vamos criar ou dockerizar um projeto Node, então no meu Dockerfile de dev eu vou usar uma imagem oficial do Node na versão 22.8.0 traço slim, que é a última versão que eu tenho aqui no momento, mas poderia ser qualquer versão, isso não importa.

**[03:40]** Mas eu estou então derivando essa imagem de um Debian slim, que é uma imagem bem pequena. Se formos olhar aqui em tags, essa imagem tem aproximadamente 73 MB. Esse valor aqui é compressado, mas é uma imagem bem pequena. Ela já vem com gerenciador de pacote como apt, é derivado de Debian e outras coisas também que já são úteis. Ela é pequena, mas nem tanto assim. Uma imagem alpine até seria mais pequena que essa, mas acaba que trabalhar com um derivado de um Debian vai acabar sendo mais simples. Olha só, o alpine é um pouquinho menor. Então já está definida aqui a nossa imagem, vamos continuando a construção desse Dockerfile para Debian.

**[04:31]** Então é isso aí e até a próxima.

---

← [Escolha do nome de arquivo Dockerfile](../m03-dockerfile-para-desenvolvimento/f403-m03-a01-escolha-do-nome-de-arquivo-dockerfile.md) · [Pre-ferramentas da imagem](../m03-dockerfile-para-desenvolvimento/f403-m03-a03-pre-ferramentas-da-imagem.md) →
