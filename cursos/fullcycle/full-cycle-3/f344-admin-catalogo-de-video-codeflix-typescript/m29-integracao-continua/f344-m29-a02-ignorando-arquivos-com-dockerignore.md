---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - Typescript (Back-end)"
modulo: "Integração Contínua"
aula: 2
titulo: "Ignorando arquivos com .dockerignore"
duracao: "07:53"
status: transcrita
conteudo_id: 12220
video_id: "1679860c-8e2a-4e9d-9f4e-b49dde2ae5b6"
temas: []
---

# Ignorando arquivos com .dockerignore

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - Typescript (Back-end)](../f344-admin-catalogo-de-video-codeflix-typescript.md) › [Integração Contínua](f344-m29-integracao-continua.md)

← [Como faremos a integração contínua](../m29-integracao-continua/f344-m29-a01-como-faremos-a-integracao-continua.md) · [Como vamos usar o multistage build para otimizar a produção da imagem](../m29-integracao-continua/f344-m29-a03-como-vamos-usar-o-multistage-build-para-otimizar.md) →

## Transcrição

**[00:00]** Faltas, beleza? Continuamos a saga que o nosso CodeFlip está assumindo, o catálogo. Como o nosso primeiro objetivo é criar uma imagem de produção, eu não vou iniciar criando esse Dockerfile, eu vou iniciar criando um arquivo que muitas vezes ele é menosprezado, acho que a palavra correta seria essa, ele é menosprezado porque se você não ignorar as coisas que não deveriam ser copiadas para dentro da imagem, uma, que você acaba atrapalhando as estratégias de cache das layers porque você acha que você está fazendo o cache, um dos lugares que você acaba fazendo o cache é com a instrução copy lá dentro do Dockerfile, mas aí se você tem arquivos que você não está ignorando e você menospreza esse arquivo, ele está sendo copiado e sempre o cache não está acontecendo e você está demorando para poder gerar essa imagem.

**[00:59]** Então, nós temos o arquivo dockerignore, que é a primeira coisa que você deve fazer antes de fazer um Dockerfile, pega ali e idealiza os arquivos que não deveriam estar dentro da imagem, idealiza tudo, claro que você depois vai melhorando, vai descobrindo até outros arquivos que não estão dentro, mas a definição dele vai ser primordial para que a gente tenha de fato um cache funcionando. Então, vamos aqui para o vscode, essa tarefa é bem fácil, então a gente vai definir aqui na raiz um dockerignore, ele é a mesma coisa do bitignore, a gente vai colocando aqui passos e arquivos que a gente não quer que qualquer copy que estiver dentro do Dockerfile, ele vai ignorar, inclusive ele ignora até no docker de dev também, ele vai acabar fazendo isso.

**[01:51]** Então, vamos colocar assim, se eu estiver fazendo um copy de um Dockerfile, a primeira coisa é devcontainer, devcontainer não tem necessidade nenhuma de eu ter dentro da imagem, então vou colocar sempre uma barra para ficar claro ali que é uma pasta, a pasta .git também é copiada, e lá no github action, quando a gente fazer o checkout do repositório ali para ir trabalhando com as etapas, ele faz o checkout lá e você tem a pastinha .git, então essa aqui é uma pasta que é selada, você não coloca ela e o seu cache não está acontecendo. Tem a pasta .github que é onde vão estar as nossas actions também não tem necessidade nenhuma, aí aqui dentro da pasta .docker, .docker db data, .docker filebit data também, tudo que estiver ignorando aqui é o princípio que não precisaria estar. A gente pode colocar essa pasta, essa aqui também?

**[03:10]** Pode né, porque a gente está montando aqui a imagem do Node, então vou colocar .lk, .docker, .reptmq, eu não posso ignorar tudo, porque tem o start aqui né, ou a gente poderia colocar um prod ou alguma coisa assim. Beleza, eu poderia colocar também o .docker, olha só o número de arquivos que a gente já colocou aqui né, arquivos e pastas. Beleza, então aqui fechamos com essa pasta. A pasta coverage, a não ser que a gente rode lá no CI com a cobertura dos testes, ela não vai ser gerada, mas ela pode ser adicionada principalmente porque a gente pode testar, gerar a imagem de produção aqui na máquina, e aí você tem ela ali, ela está sendo copiada desnecessariamente, tem um tanto de arquivos lá, beleza. A pasta dist essencial, ela deve ser gerada ali no processo da imagem. A pasta de envis também, eu quero ignorar, porque a estratégia de definição desses envis aqui vai ser sempre no ambiente que você tiver, você pode ter lá no Kubernetes, tem lá os configmaps, os secrets que geram envis, dentro do GitHub eu consigo colocar as variáveis configuradas lá, como env variables né, enfim.

**[05:01]** Eu tenho um SQLite aqui na raiz também, eu acho que às vezes a gente pode gerar, então eu posso colocar assim, qualquer coisa que tiver um SQLite também, e eu quero qualquer coisa que tenha um Docker Compose YAML ou YHM, né, porque essas duas formas estão definidas. E faltou aqui uma pastinha que eu não posso negligenciar ela de jeito nenhum, que é a NodeMods. Tudo tem que ser gerado lá dentro, não posso copiar nada, mas pastas como a NodeMods e a Coverage, a gente está colocando mais por questão de segurança na hora de rodar na nossa própria máquina. A gente vai começar a rodar isso na próxima aula, aí ele vai ficar copiando essa NodeMods aqui, e a gente vai ter uma NodeMods que não foi gerada pelo npm install, que está dentro da imagem.

**[06:04]** Então, isso é muito ruim. Deixa eu ver se tem mais alguma coisa. A gente tem ali os arquivinhos, API HTTP também poderia ser ignorado. Aí tem o tsconfig. Posso ignorar outros arquivos aqui, eu não vou preocupar como markdown poderia ignorar também, por exemplo, qualquer coisa que for .md, tudo isso aqui ajuda a reduzir um pouquinho da imagem, apesar que isso aqui não vai reduzir muita coisa, mas você tem que considerar o seguinte, porque quando a gente tiver um copy lá, mesmo que não tenha nenhuma modificação no projeto, você modificou apenas o markdown, então ele quebra a estratégia de cache, então você deve ignorar absolutamente tudo.

**[07:08]** Então, vamos colocar também o api.http aqui, esses arquivinhos de create RSA, generate token.js, as imagens também eu vou ignorar, enfim, a gente vai adicionando todas essas partinhas. Excelente, está definido aqui então, a gente tem 19 arquivos sendo ignorados, e a gente vai ver os benefícios disso ao longo das aulas. Show de bola pessoal, então vamos evoluindo aqui na nossa saga, é isso aí, e até a próxima.

---

← [Como faremos a integração contínua](../m29-integracao-continua/f344-m29-a01-como-faremos-a-integracao-continua.md) · [Como vamos usar o multistage build para otimizar a produção da imagem](../m29-integracao-continua/f344-m29-a03-como-vamos-usar-o-multistage-build-para-otimizar.md) →
