---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps no Azure"
modulo: "Azure SQL Database"
aula: 2
titulo: "Criando na Prática"
duracao: "14:06"
status: transcrita
conteudo_id: 1182
video_id: "04a518fd-4df5-467e-8a68-3d55965f8433"
temas: []
---

# Criando na Prática

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps no Azure](../dp17-devops-no-azure.md) › [Azure SQL Database](dp17-m07-azure-sql-database.md)

← [Introdução](../m07-azure-sql-database/dp17-m07-a01-introducao.md) · [Juntando AKS, ACR e SQL Database](../m07-azure-sql-database/dp17-m07-a03-juntando-aks-acr-e-sql-database.md) →

## Conteúdo

##### Flexible Server

[https://learn.microsoft.com/en-us/azure/postgresql/flexible-server/concepts-compare-single-server-flexible-server](https://learn.microsoft.com/en-us/azure/postgresql/flexible-server/concepts-compare-single-server-flexible-server)

## Transcrição

**[00:00]** Para começar a criar aqui o banco de dados com o Azure, o primeiro passo com o Terraform é fazer a instalação do Terraform, ter a sua conta no Azure, Azure CLI, e nós vamos utilizar aqui o provider do Azure. Já falei isso aqui nos outros capítulos, mas é importante sempre revisar. Eu vou partir aqui do princípio que você já tem todos esses pré-requisitos configurados. Mas antes da gente ir para a documentação do Terraform, para o registry e direto para o Azure Provider, é importante aqui falar um pouquinho sobre um ponto do SQL Server, na verdade do Azure Database Service. na verdade, do Azure Database Service. Então, um ponto importante aqui é que, não só aqui sobre o... Aqui, no caso, está a documentação do Postgre, mas o Azure tem agora dois modelos de servers.

**[00:56]** Ele tem o Flexible Server e tem também o Single Server. O Flexible server é uma nova geração de serviço de server gerenciado. Então, você consegue trabalhar com esses dois modelos, mas a recomendação do Azure é que você trabalhe com o flexible no lugar do single. Isso para novos projetos. Se você já utiliza o Single, utiliza o Single. Mas aqui tem uma tabela de comparação do Flexible para o Single. Inclusive, ele dá mais suporte aqui a outras versões. E você vai ter recomendação para utilizar o Flexible.

**[01:44]** Eu vou deixar essa documentação aí disponível para você acessar, mas utiliza o Flexible sempre que você for começar um novo projeto. Fechado? Então, aqui no caso, eu tenho um diretório vazio. Vou abrir aqui o meu VS Code e para criar aqui o meu database, eu vou ter alguns passos aqui de criação. Então, primeira coisa, vou criar aqui o meu arquivo main.tf, como sempre, e vou lá para o meu registro direto aqui para o provider do Azure. Vou utilizar aquele bloco inicial aqui como eu sempre faço ok vou colocar aqui beleza vou botar aqui ó features certo definir aqui o subscription ID colocar aqui o var subscription ou melhor a Z subscription ID declarar esse bloco aqui também certo tirar ele aqui beleza e aí já vou deixar aqui pronto para começar a criar o projeto em si. O primeiro passo é criar o Resource Group, o grupo de recursos onde eu vou colocar o meu database.

**[03:11]** Então, já vem aqui na documentação, vou procurar aqui o Resource Group. Cadê aqui? Resource Group. Ok. Beleza. eu coloco aqui no caso aqui de OP underscore e se grupo vou definir aqui também a região Opa vou tá aqui primeiro nome né Claro beleza colocar aqui a localização tão bem certo o ist o s certo e aqui em seguida eu já vou adicionar o banco de dados Ok então para adicionar o banco de dados primeiro eu vou definir o meu serve e vai ser ali o seu servidor onde eu vou rodar aí o meu banco de dados então eu vou procurar aqui o flex bom serve é certo vamos procurar aqui e aí aqui ó você vê que eu tenho o mais que ele Flexible Server eu tenho postgri Flexible Server e por aí vai então a boa prática que eu comece utilizando o Flexible Server então você pode criar mais que ele e postgri então aqui eu vou botar o postgri flexible server que no caso eu vou trabalhar com o postgri e aí aqui eu tenho o exemplo inicial certo certo aqui ó cadê cadê cadê cadê cadê aqui ó flexible server e aí eu vou copiar

**[04:58]** esse carinha aqui e vou colar aqui para gente começar primeira coisa colocar aqui o nome e aí eu vou botar de OP underscore server vou definir aqui o meu PG server e aí eu vou botar aqui os caracteres aleatórios aleatórios porque esse nome tem que ser único, então eu estou fazendo dessa forma. Depois, vou colocar aqui o meu resource group, ok? Defini a versão aqui do meu post-gri, no caso eu vou botar aqui a versão 14. No caso aqui, eu não vou trabalhar com subnet nesse momento, calma, a gente vai ver isso daqui a pouquinho.

**[05:45]** Por que eu não vou fazer isso? Porque eu vou definir aqui o meu acesso como público. Eu vou acessar ele externamente aqui da minha rede do Azure. Então, eu vou colocar aqui ele com acesso público. Eu tenho que definir aqui também o login e a senha de administrador. No caso, eu vou deixar esse aqui como padrão. Posso definir aqui a zona que eu vou trabalhar. No caso aqui, eu vou tirar, que aí eu vou deixar ele definir. Eu vou definir aqui também o gel redundante backup enable eu vou desabilitar esse cara na verdade para ele não ter redundância no backup que aí eu consigo economizar vou botar aqui ó o backup certo e aí eu vou definir que o tempo de retenção vai ser de 7 dias ok e aqui em seguida eu vou definir o SKU qual vai ser o perfil computacional da máquina que eu vou utilizar no caso eu vou utilizar aqui o DP o GP standard D2DS underscore v4 certo a um underscore aqui também certo dessa forma e bom deixa eu conferir aqui isso aqui eu não preciso certo esse aqui também eu não preciso então é isso bom é isso aqui beleza essa é a configuração inicial definido o server eu preciso definir o

**[07:30]** database a criação do banco dentro do meu server e certo E aí mesma coisa vou pegar aqui no caso database certo E aí eu vou colocar ele aqui beleza bota aqui também é de OP database certo E aí agora eu vou definir aqui o nome do meu database aqui no caso tem que ser o único certo eu vou definir qual é o server ID eu vou colocar aqui certo vou botar aqui a comparação de dados a ordena a ordenação e a comparação de dados que é o location vou deixar aqui o default como o TF8 o conjunto de caracteres e aqui no caso né eu não preciso colocar aqui é o prevention não preciso colocar aqui o lifecycle para ele prevenir o destroy. Certo?

**[08:51]** Beleza. Coloco aqui dessa forma. E aí, o que eu vou fazer agora? Definir aqui o database, eu tenho que definir o firewall. Quem pode acessar as regras de segurança para acessar o database. E aí, para isso, eu venho aqui, ó, eu tenho o server firewall rule, certo? E aí, beleza, vou vir aqui, vou agora copiar aqui esse carinha, cadê aqui, ó, o firewall rule, e colocar ele aqui certo E aí o nome eu vou botar a la o opa a la o eu vou permitir aqui tudo vou botar aqui o meu server cadê tá aqui a beleza, e aí eu vou definir agora o meu IP aqui de start como 0.0.0.0 e aqui eu vou botar 255.255. acesso por qualquer IP não faça isso em produção não ideal que você coloca aqui é o IP que vai ter acesso é o range de IP que vai ter acesso para você garantir a segurança acabou aqui acabou é simplesmente isso defina aqui ó o meu server definir o database e definir aqui o firewall agora eu venho aqui cadê meu terminal aqui executo terraform fmt Opa terraform init, para ele inicializar.

**[10:45]** Aqui. Cadê? Beleza. E o Terraform apply para ele criar para mim. Ele vai verificar aí o meu projeto. Beleza. Dou um yes. Aí eu vejo aqui o que ele vai criar. Ele vai criar o meu server. Vai criar aqui o meu... Ou melhor, vai criar aqui o que ele vai criar, ó. Ele vai criar o meu server, vai criar aqui o meu... Ou melhor, vai criar aqui o server, vai criar aqui a minha regra de firewall, vai criar aqui o meu resource group. Ué, cadê aqui o meu database? Ah, tá aqui, ó. Database aqui também, ó. Database, aqui o server, database, aqui a minha regra de firewall e aqui o resource group tinha pulado aí beleza agora eu dou um yes e vai criar aqui para mim deixa ele terminar esse processo demora database aí também demora quase a mesma coisa que o kubernetes então eu vou cortar aqui o vídeo vou voltar quando ele terminar show de bola então aqui ó ele terminou de criar o database e agora vamos só conferir aqui no painel do Azure inclusive ele tá aqui que que houve bom deixa eu dar um refresh aqui mas deixa eu atualizar aqui ver se tá tudo certo beleza então aqui ó que que eu vou fazer eu vou entrar aqui em ressource groups aqui no caso tem que filtrar todos né por causa da minha assinatura beleza tá aqui ó a lá tudo certo eu tenho aqui o server criado e eu posso conectar ao meu banco de dados ao meu database eu posso escolher aqui o database e ele já me dá ó todos os parâmetros para o conectar

**[12:26]** e aí eu posso ver aqui ó eu tenho no caso aqui o de Bíblia é um cliente de banco de dados e aí eu vou colocar aqui, certo? Já coloco aqui, coloco aqui também o meu user, aqui definido também, ó, o nome do meu usuário, coloco aqui também a senha, né, deixa eu pegar a senha aqui, é claro que a senha eu coloquei aqui dessa forma, mas o ideal é colocar, passando parâmetro e tudo mais, né, aqui no caso é só um teste, então eu vou colocar aqui, certo? E aí a gente consegue testar a conexão.

**[13:28]** Vamos ver se vai funcionar. Olha lá. Funcionou. Então, eu consigo conectar aqui com o banco de dados. Então, você vê que é relativamente simples você criar aqui o seu banco de dados utilizando o Azure SQL.L agora vamos fazer o seguinte no próximo vídeo ele vai ser mais extenso que que eu vou fazer aqui eu vou mostrar para você como integrar o banco de dados com o AKS e o SR para conseguir subir uma aplicação consumindo o banco de dados

---

← [Introdução](../m07-azure-sql-database/dp17-m07-a01-introducao.md) · [Juntando AKS, ACR e SQL Database](../m07-azure-sql-database/dp17-m07-a03-juntando-aks-acr-e-sql-database.md) →
