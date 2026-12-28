---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Armazenamento e nuvem"
aula: 7
titulo: "Fazer upload para nuvem da google com o laravel"
duracao: "08:31"
status: transcrita
conteudo_id: 9009
video_id: "6e0e92b5-d15b-4a3e-a705-d3dfc88c26d0"
temas: []
---

# Fazer upload para nuvem da google com o laravel

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Armazenamento e nuvem](f338-m30-armazenamento-e-nuvem.md)

← [Criar bucket e criar conta de servico na google cloud plataform](../m30-armazenamento-e-nuvem/f338-m30-a06-criar-bucket-e-criar-conta-de-servico-na-google.md) · [Armazenar arquivos de testes localmente](../m30-armazenamento-e-nuvem/f338-m30-a08-armazenar-arquivos-de-testes-localmente.md) →

## Transcrição

**[00:00]** Agora entra a parte mais técnica mesmo, sobre o nosso upload de arquivos para nuvem. Agora nós vamos fazer a instalação de algum package para fazer esse upload, porque a gente precisa recriar a roda, tudo isso já existe pronto. Então nós temos esse nosso package aqui, eu utilizei em vários projetos, porém no Laravel 9 ele dá alguns probleminhas, pelo menos por enquanto, no momento que eu quero ver esse vídeo ele dá problemas ainda. Talvez quando você tenta utilizar já não dê problemas mais. Ele basicamente é um wrapper que trabalha em cima desse outro package aqui. Ele é bem simples de utilizar, muito bem documentado, ele é muito bom, muito bom mesmo. Porém como eu disse, no Laravel 9, infelizmente, por enquanto ainda está dando alguns bugzinhos. Então o que a gente vai fazer? Eu vou utilizar esse cara aqui. Apache, Satay, Laravel Cloud, exatamente esse package aqui.

**[00:49]** Ele é bem simples de utilizar. Primeira coisa, a gente vai fazer a instalação. Deixa eu apagar aqui. Vou vir aqui no nosso terminal, dar um CTRL J, abrigar o nosso bash. Clicar em novo bash. Aqui primeiramente eu sugiro que você, deixa eu fechar aqui, pode um composer update. Fazendo o composer update, atualizando o nosso package aqui. Beleza. E agora a gente vai fazer a instalação deste package aqui. Fazendo a instalação bonitinho.

**[01:34]** Foi bem rápido. Já finalizou ali. Perfeito. Foi rápido. Então agora o que a gente vai fazer? A gente pode seguir exatamente o que ele está mandando aqui. A gente vai criar lá dentro de filesystems uma nova configuração para o Google Cloud Service. Vou copiar isso daqui. Vou copiar aqui para não ter erro. Vou vir aqui dentro de config. Filesystems. Aqui a gente vai adicionar dentro de disks uma nova configuração para o Google Cloud Service. Beleza. Aqui a gente pode passar algumas configurações. Por exemplo, eu vou passar qual é o nome do arquivo, onde está o pf do arquivo que tem as credenciais de acesso. Lembra que na aula passada a gente baixou um arquivo aqui para o nosso projeto.

**[02:20]** Tem todas as credenciais de um usuário, uma conta de serviço lá da Google. Então eu vou passar onde está o pf desse arquivo. Vou passar o nosso Project ID, que é bem importante. E eu vou passar outras informações também. Então o que eu vou fazer? Eu vou criar essas variáveis de ambiente lá no nosso arquivo .env.example. Não no .env diretamente, no .env.example. Obviamente a gente não coloca informações sensíveis nesse arquivo. Então eu venho com o nosso .env.example. Vou criar aqui. Nossa entrada, nosso Google Cloud Key. E file, o que mais que eu preciso aqui? Com o ctrl-b fica mais fácil. Esse outro key file aqui, se a gente olhar aqui o nosso arquivo que a gente criou lá. Veja que ele tem várias informações. Vou mostrar aqui. Dentro de Storage, Cloud, Google Cloud Service.

**[03:08]** E eu poderia pegar esse type e jogar ele aqui dentro. Ou seja, type e passar essa informação aqui. Eu podia pegar o nosso Project ID, nosso Private Key ID, nosso Private Key, Client Mail, Client ID. E passa todos esses valores aqui. Sem ter que criar um arquivo como a gente tem. Um arquivo JSON com todas essas informações. Cria uma opção. Obviamente nunca coloca informações sensíveis nesse arquivo de comparação porque vai subir para o GitHub. Aqui a gente passa o nosso Project ID. Vou deixar apenas a entrada aqui de referência. O que mais que a gente precisa ter aqui é informação importante. O bucket. Com esse eu vejo que eu errei. Tem mais alguma coisa que é importante aqui. O restante é tudo tranquilo. Se eu estivesse trabalhando de ponte público, eu passaria aqui o URL.

**[03:55]** Não precisa mais nada a não ser isso. No nosso caso aqui, apenas isso. Criamos o nosso Google Cloud Service. Criamos nossas entradas no arquivo .env.example. Agora eu vou colocar essas informações. Só para versionar mesmo. O nosso .env. Vou colocar essas informações aqui. E agora eu vou colocar informações reais. Onde está o nosso arquivo? Esse arquivo aqui, eu poderia passar a .var já que eu trabalho com Docker. www.p onde essa aplicação está rodando. dentro de storage. app. Cloud. GoogleCloudService.json Poderia passar SPFU, mas eu vou passar apenas Cloud.

**[04:43]** Deixa eu passar o PF relativo. Aí eu vou mostrar o que é a dinâmica que eu sempre utilizo. Aqui, eu posso simplesmente... O que eu vou fazer? Utilizo o helper. Storage. PF. Esse Storage.PF já vai ter justamente esse PF. Que é justamente .var.www. Que já vai apontar para dentro de Storage. E aqui eu simplesmente concatendo com o nosso .env. Ou eu posso passar o .env lá dentro também. Está na mesma. Não tem como concatar nada. Faça o que? Sem outras palavras. Simplesmente passei um Storage.PF. E aqui dentro eu estou passando o arquivo.

**[05:28]** Eu deixo um barra. Cloud.GoogleCloudService. Beleza? Qual que é o nosso Project ID? Abrei com o nosso Project ID. Você pode ver aqui no teu Project. Por isso que eu sempre recomendo você vir aqui. Que aí você copie esse ID. Porque ele pode ser diferente do nome do projeto. Coloca o nosso Project ID. E qual que é o nome do nosso Bucket? Qual que é o intervalo que a gente criou aqui? Nosso intervalo, você pode ver aqui em Cloud Storage. É esse daqui. Sai com o microadmin Storage. Perfeito. Então as informações estão aqui. A gente já passou a informação do nosso... Onde estão todas as credenciais. Para ter acesso ao nosso serviço. Para acessar o serviço da Google. E é isso.

**[06:13]** A partir de agora a gente já pode utilizar. E o que a gente pode fazer aqui? Não só pode, mas para finalizar. Eu vou vir aqui no nosso .env. E por default. O FileSense está utilizando local. Eu vou falar, não vai utilizar local mais. Vou utilizar agora o Google CloudService. Que é justamente para pegar essas informações daqui. Então a partir de agora a gente já está fazendo o upload para nuvem. E já para encerrar. Depois a gente vai mudar algumas coisinhas. Lembra aquele arquivo de teste que a gente criou? Que faz o upload de arquivos para verificar se está funcionando ou não. Então a gente já tem uma dinâmica para fazer o teste. Para validar se aqui está funcionando. Então o que é que eu vou fazer? Vou no link de testes. Nós temos o nosso testfeature. Nosso app. Temos o nosso FileStorageTest.

**[06:59]** Vou dar um CTRL ALT F. Vou só comentar esse cara aqui. Para não deletar o arquivo. Porque eu quero ver o arquivo lá na nuvem. Para verificar se realmente fez o upload. Obviamente se não fez o upload ele vai gerar um erro aqui para mim. CTRL ALT F. Rodou os testes. Está rodando. Veja que demorou um pouco mais porque agora fez o upload de nuvem. Vou atualizar aqui o nosso bucket. Vamos ver se tem o nosso arquivo. Aqui vídeos. Veja que já funcionou. Aqui está o nosso arquivo temporário. Perfeito. Então o nosso upload funcionou com sucesso. Deixa eu voltar aqui no nosso teste. Vou dar um CTRL Z. Vou fazer de novo. Só que agora ele vai deletar esse arquivo. Vou deletar esse aqui manualmente. Pode ver que ele vai até deletar esse diretório vídeos aqui.

**[07:47]** Ele vai deletar esse diretório vídeos. E quando você deleta um diretório tem que confirmar. Colocar delete. É para você não deletar sem querer um diretório. Vou dar de novo. Ele vai criar o diretório vídeos. Fazer o upload do arquivo e depois deleta. Exatamente como o nosso teste está programado aqui. Veja que demorou um pouco mais porque agora faz conexão com nuvem. Vou atualizar isso aqui para ver. Vai ter que dar o nosso diretório vídeos. Mas não vai ter nenhum arquivo lá dentro porque ele deletou o arquivo depois dos testes. Ele deletou inclusive aqui o nosso diretório. Enfim, funcionou. A gente viu que o nosso processo de upload está funcionando perfeito. E é exatamente isso que a gente precisa. Então é isso aí. E bora para a nossa próxima aula.

---

← [Criar bucket e criar conta de servico na google cloud plataform](../m30-armazenamento-e-nuvem/f338-m30-a06-criar-bucket-e-criar-conta-de-servico-na-google.md) · [Armazenar arquivos de testes localmente](../m30-armazenamento-e-nuvem/f338-m30-a08-armazenar-arquivos-de-testes-localmente.md) →
