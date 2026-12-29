---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "DevOps na AWS"
modulo: "Laboratório HandsOn 01 - Terraform"
aula: 7
titulo: "SG web"
duracao: "14:07"
status: transcrita
conteudo_id: 414
video_id: "905eb95c-956b-4dc1-98cd-0799a40a4b98"
temas: []
---

# SG web

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [DevOps na AWS](../dp14-devops-na-aws.md) › [Laboratório HandsOn 01 - Terraform](dp14-m08-laboratorio-handson-01-terraform.md)

← [Route table](../m08-laboratorio-handson-01-terraform/dp14-m08-a06-route-table.md) · [Net acl web](../m08-laboratorio-handson-01-terraform/dp14-m08-a08-net-acl-web.md) →

## Transcrição

**[00:00]** Para começar a criar aqui os meus elementos de segurança, minhas network asseries e também meus security groups, eu poderia continuar aqui no meu arquivo VPC. Faz sentido, são elementos de rede também. Mas, esses elementos estão ligados mais à segurança. Então, para ficar melhor aqui a minha organização de código, eu vou criar aqui um outro arquivo tf que vai ser o security e aí eu vou criar o security tf e eu vou criar aqui os meus elementos de segurança os security groups e também as networks as séries certo vamos começar aqui pelo security group da minha aplicação web na da minha máquina que vai ser aplicação web então eu já vou ver aqui na documentação na cadeia cadê cadê cadê tá aqui e eu vou procurar certo Security Group certo meus grupos de segurança e tem aqui ó Security Group Security Group role e eu posso montar aqui os meus Security Groups aqui eu tenho duas formas diferentes de trabalhar com Security Group eu posso criar aqui o Security Group já colocar as regras dentro do meu bloco do Security Group ou eu posso criar um Security Group Rui e ir adicionando aqui e vinculando aos meus Security Groups.

**[01:32]** Eu vou primeiro trabalhar dessa forma aqui, tá? Com o Security Group e adicionar as regras direto no bloco. Mas em outros projetos a gente vai fazer da outra forma também para ver as duas formas funcionando, a gente vai mudando um pouquinho na hora de estruturar o projeto aqui no decorrer dos próximos laboratórios, mas aqui eu vou fazer dessa forma, então vou fazer aqui o mesmo esquema vou pegar esse código aqui inicial para eu ter como template e vou adicionar aqui no meu bloco de segurança aqui no caso eu vou colocar a vg underscore security group web vai ser aquilo da minha aplicação web e aqui no caso eu vou botar o nome é o mesmo aqui certo vou colocar aqui avg sg web certo e aqui eu vou colocar é regras de firewall para as EC2 para aplicação web deixar aqui a descrição do que que vai ser dessa forma aqui firewall dessa forma aqui beleza aí aqui eu vou colocar a aws avg vpc.id dessa forma

**[03:16]** aqui e agora eu vou adicionar as regras de ingress e de address ou seja de entrada e de saída, da mesma forma que eu fiz lá manualmente na interface web, tudo lá com o meu click ops aqui na AWS. Bom, primeira coisa que eu vou adicionar, eu vou adicionar aqui as regras que eu tenho aqui tabeladas, certo? A primeira regra vai ser o acesso HTTP. E aí eu vou liberar aqui a porta 80 para a porta 80. Posso botar aqui um from e o to. No caso aqui, eles sendo iguais, eu estou especificando uma porta só. Para o protocolo, eu vou colocar o TCP. E o CIDR block, eu posso colocar aqui o próprio CIDER block da minha VPC eu posso colocar aqui diretamente o CIDER block da VPC caso eu queira no caso aqui se eu fizer isso colocar direto o CIDER block da minha VPC o que que acontecer aqui? vai acontecer de apenas as máquinas que estiverem dentro da minha vpc vão ter acesso, eu não quero isso já que a aplicação web que vai estar rodando aqui eu estou fazendo o firewall da minha aplicação web eu preciso colocar aqui que todo mundo vai poder acessar qualquer pessoa vai poder acessar a porta 80 da minha da minha máquina porque vai ser a porta da aplicação web aqui no caso no CiderBlock 6

**[04:56]** vou colocar a mesma coisa então aqui no caso são CiderBlocks então tem que criar aqui o meu CIDR block aqui como uma lista aqui mesma coisa certo aqui já tem até uma colinha de pv6 vou colocar aqui dessa forma beleza então agora eu especifiquei que qualquer um pode acessar a porta 80 dessa máquina. Ok. Então, agora eu fiz essa regra de Ingress. Eu vou colocar aqui as outras regras também. Não é só uma. Eu tenho que colocar também o HTTPS. No caso, aqui a gente não vai ter o HTTPS. Mas a gente está montando para uma aplicação web.

**[05:44]** Então, eu vou colocar 443, aqui é TCP, certo? Coloco aqui. Aqui no caso, vou colocar também, além da HTTP e HTTPS, vou botar o SSH, que no caso vai ser a porta 22. Aqui no caso, eu também vou colocar todo mundo poderia só colocar o meu IP mas aqui no caso eu vou deixar dessa forma facilitar um pouquinho mas poderia colocar aqui só o meu IP não tem problema nenhum beleza? bom, coloquei aqui o HTTP HTTPS e o SSH pensando aqui, não falta mais nada deixa eu conferir aqui a minha tabela de portas que eu libero para essa máquina HTTPS e o SSH. Pensando aqui, não falta mais nada. Deixa eu conferir aqui a minha tabela de portas que eu libero para essa máquina.

**[06:31]** Não, está certo. É isso aqui mesmo. Vamos agora fazer o seguinte. Eu vou colocar aqui as regras de egress, de saída. Lembrando, o que bater aqui na porta 80, na porta 443 e na porta 22, naturalmente ele vai sair, porque novamente o Security Group trabalha de forma stateful. O que entra vai sair, o que tem ingress vai sair também com egress. vão ter acessos que eu vou fazer da minha máquina até o mundo externo, né? Para o servidor de banco de dados, para a internet, enfim. Eu tenho que liberar essas portas, né? Naturalmente, o que sair vai voltar, porque ele trabalha de forma stateful. Então, aqui eu só vou botar as portas que eu preciso realmente liberar para a saída.

**[07:26]** vou botar as portas que eu preciso realmente liberar para sair eu não preciso colocar aqui as portas efêmeras porque ele trabalha de forma estético guardando ali o estado da entrada da saída vai voltar ou entrar enfim você entendeu né então aqui eu vou colocar a minha porta no caso aqui é a primeira coisa que eu vou botar a porta 80 né que vai ser a porta http já que eu vou ter que também atualizar pacote vou ter que executar ali o update install preciso ter essa saída no caso aqui o protocolo vou colocar tcp pô Fabrício que que tava aquele menos um aí se eu colocar menos um aqui vai aceitar qualquer protocolo mas não é isso que eu quero eu quero né o mais específico possível aqui no caso também vou chamar qualquer então botar aqui 000 e aqui também no ceder bloco beleza no site éER block do IPv6. Adicionar aqui a porta 80, vou botar aqui também A4, A443, mesmo esquema, A443, mesma coisa. Vou colocar aqui também a porta 53, aí 53 eu vou botar tanto o TCP quanto o DP, que é a porta do DNS, certo?

**[08:46]** Então eu vou colocar aqui 53, TCP e também o DP, certo? Então eu vou ter que colocar dois registros, como a gente fez lá atrás. E aqui eu vou adicionar também a porta vinte e dois, a porta SSH. Pô Fabrício, mas SSH, cê vai colocar aqui, ó, num como é que você vai colocar, já tá ali no lembra que eu vou utilizar essa máquina aqui, né? Vamos voltar aqui no diagrama, eu vou utilizar essa máquina aqui que vai tá pública também para poder fazer o acesso ali no MongoDB na minha máquina que vai estar com o MongoDB então preciso ter a saída para porta 22 porque eu vou utilizar a porta 22 para acessar via SSH aqui então preciso colocar aqui beleza legal então aqui também vou adicionar última porta que vai ser a 27017 pô Fabrício que porta é essa? é a porta do mongodb né se não me engano no vídeo lá do laboratório que eu fiz isso manualmente tinha até dado erro inicialmente depois eu adicionei lá e tal eu preciso colocar essa porta para acessar o banco de dados. Então, está aqui, 27017, aqui TCP, beleza, né?

**[10:09]** Eu vou vir aqui, terraformfmt, para formatar aqui, ok? E aí, beleza, já colocou aqui formatadinho. Pô, se você quiser saber mais quais são os parâmetros, o que eu posso colocar aqui no ingress, no egress, tudo isso tem aqui na documentação, onde você vê com muito mais detalhes todos os campos, certo? E então você consegue ver aqui o que você quer colocar exatamente. Os parâmetros de ingress, certo? Os parâmetros aqui de egress também inclusive eu poderia colocar descrição da mesma forma que eu coloquei aqui né na no ingress vou colocar acesso http, vamos botar aqui, http s, vamos botar aqui acesso dns, aqui o acesso mongodb beleza vamos formatar aqui novamente terraform fmt e agora terraform apply e vai verificar aqui e vai adicionar lá o meu security group a mais um elemento um yes e agora vamos

**[11:51]** dar uma olhada meu security group vamos ver aqui a lá cadê cadê cadê e ele já criou ele já criou opa deixa eu ver aqui o firewall aplicação web o que que eu resource, o que que diz aqui? A group description is invalid, characters not supported.

**[12:38]** Deixa eu ver aqui o que que eu coloquei aqui a descrição beleza não a pai e não aceitou Vamos ver se ele vai. Vamos ver. Agora ele cria. Ah lá, foi. Beleza. Cadê, cadê, cadê? Aqui, ó. A VGSG Web. No caso, eu botei o name, aceita tudo. Botei aqui, é, alautrs.

**[13:24]** Deixa eu ver aqui e a de arco nem aqui até que tá alto é aliás deixa eu botar aqui corretamente botar aqui dessa forma aqui vamos lá a pai e vamos ver aqui lá, apply, vamos ver aqui, beleza, ele está fazendo um refresh aqui, yes, ele vai lá e cria, beleza, agora sim, adicionou aqui corretamente, agora, depois que eu coloquei o security group, vou para a network, a série da minha subnet pública.

---

← [Route table](../m08-laboratorio-handson-01-terraform/dp14-m08-a06-route-table.md) · [Net acl web](../m08-laboratorio-handson-01-terraform/dp14-m08-a08-net-acl-web.md) →
