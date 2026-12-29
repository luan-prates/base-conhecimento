---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Configuração"
aula: 9
titulo: "Secrets - Criação"
duracao: "09:02"
status: transcrita
conteudo_id: 683
video_id: "3224e6b9-53da-4c18-860e-89c7955e4669"
temas: []
---

# Secrets - Criação

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Configuração](dp06-m06-gerenciamento-de-configuracao.md)

← [Secrets - Introdução](../m06-gerenciamento-de-configuracao/dp06-m06-a08-secrets-introducao.md) · [Secrets - Definindo por referência](../m06-gerenciamento-de-configuracao/dp06-m06-a10-secrets-definindo-por-referencia.md) →

## Transcrição

**[00:00]** Bom vamos lá vamos criar então aqui o nosso secret se eu pegar aqui e listar o secret os secrets que eu tenho eu executo aqui o kubectl get secrets certo e ele vai retornar aqui os secrets que eu tenho nesse momento no caso aqui não tenho nenhum certo então vamos criar aqui primeiro da forma imperativa como eu fiz lá com o config map é muito parecido inclusive tá para criar aqui eu vou utilizar o kubectl create secret é diferente ali do config map eu preciso botar o tipo que eu vou criar aqui no de secret no caso eu vou criar o tipo genérico então eu coloco aqui o generic e eu vou especificar o nome do Secret vou botar aqui app Secret e aí o resto fica muito parecido com o config map eu coloco aqui ó app from literal certo e aí eu vou colocar aqui justamente o nome da chave na vou colocar aqui a chave como app name certo e coloco aqui o valor vamos botar aqui é minha aplicação 2.0 vamos dizer assim e aí eu posso colocando aqui também from literal e aí eu coloco aqui também deixa eu pegar aqui o nome app version e aí coloca aqui no caso 5.0 e por aí vai eu também posso especificar

**[01:49]** o from file e colocar aqui o arquivo .config também se eu executar ele vai lá e cria para mim o meu secret se eu executar kubectl get secret, ele vai listar aqui o secret para mim, inclusive ele bota aqui, o tipo é o tipo opaco, e aqui eu tenho três informações e aí eu não consigo visualizar diretamente aqui a informação, se eu vir aqui, kubectl describe secret, e colocar aqui o app secret, olha secret, ele não mostra diretamente para mim aqui as informações. Você vê que ele é parecido com o config map, só que ele não mostra aqui a informação diretamente.

**[02:36]** Mas dá para pegar, tá? Eu consigo, por exemplo, executando aqui o kubectl get secret, menos o yaml, ele retorna aqui para mim o conteúdo encriptado em base 64. Se eu pegar esse carinha, botar aqui eco, deixa eu botar aqui o valor, e botar aqui um base64-d, eu consigo ver aqui a informação. Então ele não é ali 100% seguro, mas ele já dá uma escondida aqui no valor, certo? Integrado com outras ferramentas de gerenciamento de segredos utilizando o KMS que é o kubernetes manager secret eu consigo fazer essa integração e utilizar aqui numa boa beleza então é assim que eu faço aqui para criar o meu secret de forma imperativa utilizando linha de comando agora vamos criar de forma declarativa aqui o nosso Secret diferente da forma imperativa que eu coloco lá o from literal o valor lá e ele faz para mim o processo de transformar em base 64 quando eu trabalho de forma declarativa ele não faz isso então antes de eu colocar o valor direto no meu manifesto eu preciso transformar ele em base 64 então eu vou fazer o seguinte eu vou criar aqui primeiro o meu arquivo eu vou botar aqui como secret.yml certo e a gente vai criar aqui o nosso manifesto de uma forma bem

**[04:21]** parecida aqui com config map eu vou botar aqui o API version vou colocar aqui o v1 vou definir aqui o kind como Secret certo vou definir aqui o meta data como com o name né passando aqui o nome aí eu vou colocar app Secret certo e aqui eu vou definir também o tipo, né? Que eu tenho que definir o tipo do meu secret, diferente do config map, que vai ser o opaco, certo? E aqui também vai ter o data ao invés do spec, né? Ao invés de colocar aqui o spec, eu vou botar aqui oATA e eu vou botar a chave e o valor. Quando eu coloco aqui a minha chave, eu tenho que colocar o valor, mas diferente do que eu fiz antes, eu não vou colocar o valor aqui direto, porque eu tenho que botar aqui em base 64.

**[05:20]** Então toda vez que eu vou colocar um valor aqui de forma declarativa eu tenho que vir aqui antes e utilizar aqui o eco colocando aqui também o menos n para ele não considerar a pular linha né o avanço de linha e eu coloco o valor aqui que eu quero utilizar no caso eu vou copiar daqui tá do config map sobre aqui um notepad que eu não vou botar o config map não no caso eu vou copiar daqui tá do config map sobre aqui um notepad que eu não vou botar o config map não no caso eu vou colocar aqui como Secret dessa forma aqui e aí o que que eu vou fazer eu vou pegar aqui esse cara botar aqui um eco vou colar aqui a minha o meu valor, dessa forma. E agora eu boto aqui um pipe e boto base 64.

**[06:10]** E aí o que ele vai fazer? Ele vai me dar aqui o valor que eu devo colocar. E aí eu coloco aqui no secret. Certo? Então toda vez que eu vou trabalhar de forma declarativa com o Secret, eu vou fazer dessa forma aqui. Eu nem recomendo muito você utilizar a forma declarativa, porque a Secret é um dado sensível. Então você vai colocar diretamente ali via linha de comando, ou vai colocar numa pipeline para criar, ou vai utilizar um gerenciador de Secrets. Um gerenciador de chaves, que pode ser o Vault, pode ser dos Cloud Providers e por aí vai. Então eu vou pegar aqui, vou utilizar aqui o mesmo comando, o echo, vou colocar aqui o valor, e aqui no caso eu vou botar 4.0 executa ele vai criar aqui para mim também eu vou colocar aqui certo dessa forma e aqui o Fabrício Veronese a mesma coisa vou pegar aqui a aqui no caso tem que tirar o config certo aqui também certo e aí eu vou botar aqui o eco dessa mesma forma Fabrício Veronese executo a lag criou aqui pra mim também eu vou pegar aqui beleza e aí agora eu posso criar secret kub Cube CTL, Apply, menos F, Secret, aplico aqui.

**[07:49]** Ah, no caso aqui, eu já tenho a Secret criada, eu tenho que deletar. Cube CTL, Delete Secret, bota aqui App Secret, beleza. Aí eu executo agora o Apply, ele criou aqui para mim certo então eu tenho essas duas formas de criar a minha secret a Fabrício mas você mostrou só a forma simples opaca e tal cara relaxa a gente vai ver as outras formas também conforme foi evoluindo aqui no kubernetes quando chegar o momento de utilizar aquelas secret você vai aprender aqui junto comigo. Mas como você vai declarar para configurar a sua aplicação, você vai fazer dessa forma, via linha de comando ou via manifesto. Novamente, recomendo que você utilize integrado com algum elemento de gerenciamento de chaves, um vault ou um serviço de cloud provider.

**[08:42]** Agora que a gente configurou aqui, nós temos ele aqui criado, o kubectl get secret, nós vamos pegar essas configurações que nós definimos na secret e vamos colocar para rodar integrado com a nossa aplicação aqui definindo no manifesto.

---

← [Secrets - Introdução](../m06-gerenciamento-de-configuracao/dp06-m06-a08-secrets-introducao.md) · [Secrets - Definindo por referência](../m06-gerenciamento-de-configuracao/dp06-m06-a10-secrets-definindo-por-referencia.md) →
