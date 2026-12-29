---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes 2.0 - Aplicações"
modulo: "Gerenciamento de Configuração"
aula: 3
titulo: "Variáveis de ambiente no Manifesto"
duracao: "14:55"
status: transcrita
conteudo_id: 677
video_id: "d18f1dfa-554a-40e0-a3a1-468a79be585f"
temas: []
---

# Variáveis de ambiente no Manifesto

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes 2.0 - Aplicações](../dp06-kubernetes-2-0-aplicacoes.md) › [Gerenciamento de Configuração](dp06-m06-gerenciamento-de-configuracao.md)

← [Rodando a aplicação localmente](../m06-gerenciamento-de-configuracao/dp06-m06-a02-rodando-a-aplicacao-localmente.md) · [ConfigMap - Introdução](../m06-gerenciamento-de-configuracao/dp06-m06-a04-configmap-introducao.md) →

## Conteúdo

### Twelve Factors Apps

[https://12factor.net/pt_br/](https://12factor.net/pt_br/)

## Transcrição

**[00:00]** Bom, a forma mais simples que eu tenho para definir as variáveis de ambiente de uma aplicação no Kubernetes é definindo direto no meu arquivo de manifesto, no meu arquivo emu. Então, vamos fazer isso aqui agora para você ver como é que funciona. Primeiro, o que eu vou ter que fazer? Eu vou ter que criar aqui o meu ambiente Kubernetes. Então, eu vou utilizar aqui o K3D cluster create criar aqui o meu cluster servers3 Agents3 e aqui eu vou botar o port bind para gente verificar. Pô Fabrício mas eu tô aqui com meu kind tô aqui com meu ambiente on-premises tem aqui um cluster na nuvem, não tem problema, qualquer cluster Kubernetes vai funcionar, tá?

**[00:49]** Eu vou utilizar aqui o K3D porque, cara, porque eu quero utilizar aqui o K3D, né? Vão ter outras aulas que eu vou utilizar outros ambientes e por aí vai, mas o importante é você ter o cluster Kubernetes, certo? importante é você ter o cluster kubernetes certo então vou botar aqui load balancer beleza e vou criar deixei terminar aqui de criar ea gente vai é criar o arquivo manifesto show de bola aqui ó já tá rodando não meu cluster kubernetes então se executar aqui kubectl get nodes tá lá rodando beleza então vamos criar agora o arquivo de manifesto eu vou abrir aqui o meu projeto no caso eu vou colocar aqui junto no projeto mas você pode colocar em qualquer lugar porque no caso aqui como eu tenho já o código e queria mostrar para você como rodar localmente eu já tô com código aqui mas não tem problema você não precisa ter o código não tá então eu vou criar aqui vou criar um outro diretório vai botar aqui num diretório separado certo vou estar aqui mkd k8s só para ficar separado beleza e vou abrir aqui o vs code melhor a gente não confundir aqui é precisando da aplicação só para mostrar que realmente não vai precisar.

**[02:08]** Então, eu vou criar aqui o meu arquivo, no caso o deployment.yaml. Pode ser também qualquer outro nome, não tem problema, pode botar aula, não tem problema nenhum. E a gente vai criar aqui o manifesto da forma como na forma tradicional se eu executar aqui com a estrutura tradicional vou botar aqui o api version certo botar aqui o apps no caso barra v1, vou botar aqui o kind deployment aqui deployment vou botar aqui o metadata igualzinho da mesma forma que a gente fez antes botando aqui o nome vou botar aqui app configuração certo?

**[03:01]** vou especificar aqui o meu deployment no caso aqui eu vou botar uma réplica só não faz muito sentido ficar botando várias o objetivo aqui não é escalar nada disso vou definir aqui o meu selector no caso aqui tem que identar né vou botar aqui o meu selector definindo aqui o meu match labels e aí eu coloco aqui o app como app configuração certo e agora eu vou definir aqui o as labels no caso aqui labels aí eu vou pegar aqui e vou colocar aqui igualzinho certo dessa forma defina aqui a especificação do meu do meu pódio certo e aqui eu preciso colocar primeiro na o o meta data ou melhor aqui o meta data é aqui na definição do meu do meu pós no caso aqui eu vou botar os containers certo a confundir aqui e aqui nos contêineres eu vou definir o nome do meu container que vai ser app configuração certo e aqui eu vou definir a imagem que eu vou botar kubedev.io barra app traço variável melhor variáveis variáveis ambiente no caso aqui de um seu abrir aqui deixa eu abrir

**[04:52]** aqui o meu doc hub se eu colocar aqui o hub.com tem aqui ó o app variáveis de ambiente certo então esse cara já está criado aqui a no caso tem fábio veronês mas no clube deve também tem aqui o ep variáveis de ambiente então você pode relaxar que esse carinha vai falar beleza então vou utilizar aqui as portas, vou definir a porta aqui, container port como 3000, que é a porta que eu uso lá na minha aplicação, certo? E aqui, por enquanto, eu vou deixar dessa forma. E agora eu vou definir aqui o service, certo?

**[05:41]** O service, eu vou fazer a mesma coisa. o service eu vou fazer a mesma coisa api version colocar aqui o v1 certo o kind vou deixar aqui como service beleza, mesma coisa Opa, colocar aqui o name como app configuração Certo? E aqui eu defino o spec E aí eu vou selecionar aqui o pod que eu vou utilizar, que eu vou expor Através do selector O opa botar aqui o selector essa forma colocando aqui a label corretamente beleza e aí eu vou definir o type node port porque que eu tô colocando o node port porque eu tô utilizando o Node Port? Porque eu estou utilizando o K3D.

**[06:45]** Se você estiver utilizando o ambiente de nuvem, você pode botar o de balança. Não tem problema nenhum. Você pode utilizar o Port Forward. Não tem problema nenhum. Você já viu como fazer aqui nas aulas essas abordagens. Então, não vou colocar aqui cada um diferente. Mas você consegue fazer dessa forma também. Certo? E aí eu vou colocar aqui a porta 80 aqui cada um diferente, mas você consegue fazer dessa forma também, certo? E aí eu vou colocar aqui a porta 80, o target port como 3000, certo? O name aqui como HTTP, beleza? Não precisaria nem colocar aqui o name. beleza não precisaria nem colocar aqui o name o protocolo como tcp também não precisaria mas eu vou botar no meu caso aqui como eu estou trabalhando com o node port eu fiz lá é o port bind da porta 30000 eu preciso colocar aqui se você tiver utilizando o load bal você tiver definido outro port bind Quando criou o seu ambiente Você pode fazer também Aqui é para o meu ambiente Ok?

**[07:54]** Então agora eu posso executar aqui Kubectl apply-f Não, no caso aqui é o deployment Beleza, executa E vai criar para mim Kubectectl get pods tá lá ó ele tá criando kubectl get service né e ele já criou aqui também se você reparar né aqui nesse momento né eu criei o deployment da forma que normalmente a gente faz, certo? Mas eu não coloquei nada aqui diferente. Não coloquei configuração nenhuma. Então, o que ele vai fazer agora? Ele vai pegar o valor padrão que está no arquivo lá do projeto.

**[08:42]** Que no caso é o que está lá no .env que vai junto com o projeto. Certo? Então se eu vir aqui, localhost 3000, o que ele vai fazer? Vamos ver, aqui no caso ele ainda não fez, ah não, eu tenho que botar 30000, porque foi o port bind bind que eu fiz. E aí o que vai aparecer aqui? Vai aparecer o default, que é a aplicação exemplo 1.0 desconhecido. Agora eu quero fazer diferente. Eu quero mudar esses parâmetros aqui de configuração definindo as variáveis de ambiente. Deixa eu só fechar aqui o VS Code do projeto, vou abrir aqui de novo e a gente vai ver se carinha funcionando. Deixa eu até abrir aqui a outra janela com outro browser, para a gente ver melhor. Localhost 30.000, certo? Então vamos lá. Deixa eu voltar aqui.

**[09:45]** Para adicionar a nossa configuração aqui, a nossa variável de ambiente, eu tenho aqui o env, onde eu defino essas variáveis. Lá no Docker Compose, a gente utiliza o environment. Se você lembra, na definição lá do Docker Compose, o parâmetro aqui que eu utilizo, o campo que eu utilizo é o Environment. Aqui no caso é o Envy. E tem uma diferença aqui também. Eu defino sempre o nome da variável de ambiente e o Value. Então eu sempre coloco nome e valor. Nome e valor aqui, eu tenho que definir isso no campo. Aqui no caso é uma lista também você vê que a diferente lá do doc é composto são tecnologias diferentes são ferramentas diferentes são formas diferentes de declarar mas a ideia é a mesma você definir variáveis de name, opa, maiúsculo, né? App name e vou colocar aqui minha aplicação Kubernetes, certo? E aí a gente vai copiar aqui a estrutura e fazer a mesma coisa aqui nos próximos.

**[11:04]** Certo? Só que no caso, colocando aqui os outros valores. No caso aqui eu vou botar o version, certo? Aqui eu vou colocar o autor, certo? E aqui eu vou definir a versão como 2.5. definir a versão como 2.5 e aqui eu vou botar Fabrício Veronese, dessa forma aqui. Dessa forma eu tô configurando as variáveis de ambiente da minha aplicação e aí eu posso vir aqui e executar aqui para ele alterar, kubectl get, ou melhor, apply-f deployment, executo, ele já configurou aqui, já fez aqui a configuração da aplicação, eu viro aqui, Rodar de novo.

**[12:05]** Aí deve estar alterando. Vamos ver aqui. Cube CTL. Get pods. Como eu alterei o manifesto. Ele vai fazer um novo deploy. Mas olha lá. Eu consigo garantir um downtime zero. Deixa eu atualizar aqui. Olha lá. Já está rodando. Posso atualizar aqui, já está rodando, posso atualizar aqui, vamos lá, aqui está com um cache, vamos ver, daqui a pouquinho ele vai atualizar, vamos lá, aqui no caso é minha aplicação Kubernetes, beleza, cad cadê vamos lá botar uma aba anônima ele pega melhor agora foi estava com cache lá no browser agora foi aqui ele já pegou a atualização foi pra mim aplicação cobernet 2.5 fabrício veronese vamos dar uma olhada aqui no nosso pod. Se eu executar aqui kubectl get pods, eu tenho o meu pod rodando. Eu vou fazer o seguinte, eu vou executar o kubectl exec para entrar em modo interativo lá no nosso pod. Para a gente ver aqui como é que ficou. Barra bin, para a gente ver aqui como é que ficou, barra bin, barra bash, certo?

**[13:29]** Olha lá, eu agora estou com o terminal do meu pod. Se eu executar aqui um env, eu consigo ver que as variáveis foram especificadas aqui no meu ambiente. Então, sempre que eu declaro aqui no meu arquivo de manifesto os environments, que é as variáveis de ambientes, utilizando aqui o campo env, eu consigo especificar aqui as minhas variáveis. Mas, putz, cara, fazer dessa forma também não é muito legal, porque, beleza, eu não preciso reconstruir aqui a minha imagem. Eu não preciso ficar alterando o tempo todo o arquivo dentro da minha aplicação. Mas, cara, esses dados estão sensíveis aqui ainda.

**[14:17]** Esses dados são fáceis de serem acessados. Então, putz, cara, não é uma boa prática fazer dessa forma. Você pode fazer? Pode, não tem problema nenhum. Mas não é o que eu recomendo para você fazer aí no seu dia a dia. Eu recomendo que você utilize os recursos do Kubernetes para armazenar essas informações em um outro lugar e acessar utilizando o arquivo de manifesto, declarando o acesso no arquivo de manifesto. Então agora a gente vai falar sobre config map e sobre secret.

---

← [Rodando a aplicação localmente](../m06-gerenciamento-de-configuracao/dp06-m06-a02-rodando-a-aplicacao-localmente.md) · [ConfigMap - Introdução](../m06-gerenciamento-de-configuracao/dp06-m06-a04-configmap-introducao.md) →
