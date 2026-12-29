---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "Expondo a sua aplicação com Ingress Controller"
aula: 4
titulo: "Ingress"
duracao: "18:53"
status: transcrita
conteudo_id: 160
video_id: "4edec8fe-2891-4985-94c1-9914c9745bdc"
temas: []
---

# Ingress

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [Expondo a sua aplicação com Ingress Controller](dp15-m21-expondo-a-sua-aplicacao-com-ingress.md)

← [Configurando host localmente](../m21-expondo-a-sua-aplicacao-com-ingress/dp15-m21-a03-configurando-host-localmente.md) · [Introduçao](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a01-introducao.md) →

## Transcrição

**[00:00]** Bom, agora eu vou começar a criar os meus objetos de Ingress para que o Ingress Controller possa gerenciar essas rotas baseadas nas regras dos Ingress. Eu tenho aqui dois deployments que eu vou utilizar como exemplo, que eu já usei lá atrás, que é o Nginx Color, o Green e o Blue. Eu vou fornecer esses arquivos lá na plataforma para a gente não se preocupar muito nesse nessa criação aqui porque vocês já fizeram isso várias vezes e eu acho que não precisa revisar vamos focar aqui no inglês eu vou pegar esses dois aqui e vou aplicar o bctr apply f Apply, F, botar aqui e criar os objetos.

**[00:48]** Beleza. Aqui no caso já está como cluster IP, mas deixa eu mudar aqui para load balance. Só para a gente ver aqui o que os dois estão gerando. Só para conferir se está rodando certinho ok, agora vem aqui o kubectl getall E aí eu tenho aqui ó o meu green service deixa eu abrir aqui o Chrome e a green service e agora eu também tenho o meu Blue e ainda não carregou 133 tá certo que que houve com o Blue tá rodando tá rodando aqui deixa eu dar uma olhada appblue appblue ah tava ainda inicializando. Então eu tenho aqui o Green e o Blue também.

**[02:09]** Certo? Então eles aqui estão utilizando o Load Balancer. Que como eu falei, custa dinheiro. Então não é legal ter uma porrada de Service Load Balancer. Vamos pegar eles agora, criar os Ingress para eles. serve ser o de balance vamos pegar eles agora criar os ingress para eles e acessar utilizando o ingress controller através do meu nome lá no meu domínio certo vamos lá eu vou criar aqui primeiro o meu arquivo eu vou criar aqui primeiro o ingress simples vou mostrar aqui várias formas de fazer esse ingress simples ele só vai ter uma rota ele vai ser default qualquer host que eu colocar aqui ele vai apontar para o mesmo serviço então ele não vai fazer essa distinção vai ser só o default eu vou criar aqui api-version networking.k8s.io barra v1 beta 1 kind ingress, metadata name, eu coloco ingress simples e dou aqui o meu spec. O meu spec vai ter o meu backend, que vai ter o service name, no caso aqui vai ser o blue service,

**[03:56]** e também vai ter o service port, que vai ser o 80. Beleza? Agora eu vou aplicar aqui, kubectl get ingress olha lá, ele está colocando, qualquer host ele vai jogar para esse cara kubectl describe ingress ingress simples o inglês simples e ela é a mesma coisa mas detalhado só que bota roxo qualquer roxo qualquer pep ele vai direcionar para esse serviço aqui então vamos fazer esse teste fechar esse cara aqui, vou botar aula cubedev.com.br olha lá, está apontando para o blue surface que foi o que eu coloquei se eu colocar lá os subdomínios também, o blue vai apontar também e se eu colocar aqui o green ele aponta também para o blue porque eu coloquei ele como o default, sempre que ele for fazer uma requisição, não importa o domínio, vai jogar pra esse cara. É bom colocar um

**[05:37]** default porque sei lá, caso você não tenha colocado essa regra específica que Que digitaram. Aí você coloca lá uma página de erro. Uma página de domínio inexistente. Alguma coisa assim. Que vai funcionar de boa. Mas você também pode não colocar esse default. Esse simples. E vai dar erro. Vai dar 404. Como a gente viu quando não tinha regra nenhuma de ingress. Bom, beleza, vou deletar esse cara para ele não conflitar aqui com os outros. Vou colocar aqui, delete. Agora eu vou começar a fazer algo mais complexo. Vou criar até aqui outro arquivo, e criar agora baseado em ingress, baseado em path. eu boto networking.k8s.io barra v1 beta1 kind vai ser o ingress opa metadata name opa ingress a supef a meta data name opa o inglês a superf eu vou colocar aqui o spec e agora eu mudo um pouquinho porque eu vou botar aqui as minhas rules e as rules eu vou colocar primeiro aqui o host que vai ser

**[07:28]** aula.kubedev.com.br que no caso aqui é o meu host é o meu domínio e eu vou colocar http e vou colocar aqui os paths no caso vou criar dois paths vou criar aqui o meu path no caso back-end vou aceitar aqui a orientação, back-end, service name, vou colocar o meu o pf o serviço porte no caso 80 porque eu tô apontando para esse serviço aqui ó porta 80 do blue eu vou copiar aqui é a mesma coisa e vou colocar o green então tô criando aqui o path blue ctr apply f ingress path apliquei criou lá vamos ver kubectl get ingress

**[09:15]** olha lá ele tá apontando ó agora com host eu tenho o meu rosto configurado se eu colocar aqui um describe.ctr describe ingress colocar aqui o ingress path beleza e levantar um pouco aí já me dá o detalhamento do meu host e do meu path também e apontando aqui quais são os quais são os windows controller que ele tá utilizando numa boa vamos dar uma olhada agora coloco aqui ó já tem aqui meu aula botar aqui barra blue e putz não achou porque isso porque quando eu coloco esse path e bate lá no service o meu enginex ele vai procurar a requisição com esse path aqui.

**[10:30]** Ele vai procurar lá, resolver a URL utilizando esse path, porque eu estou passando ele lá para o meu Indynex. Para resolver isso, eu tenho que colocar uma notation no meu Ingress, falando, olha, você vai utilizar esse path aqui, só que quando você for redirecionar ele o nginx lá do service pode resolver o endereço você vai mandar sem esse blue como se fosse o aula cubidev.com.br aí ele vai resolver corretamente então tem que ir lá no meu meu manifesto e adicionar aqui uma annotation do meu Nginx, que é o nginx .ingress .kubernet .io barra rewrite target no caso eu vou botar a barra aqui estamos falando ó dá um rewrite aqui no target botando essa barra aqui aplico e ele vai alterar e se eu rodar agora opa vou botar aqui meu barra blue a lá funcionou de boa se eu colocar aqui o green a mesma coisa então aqui eu consegui configurar com path funcionando numa boa.

**[12:08]** Então agora eu vou fazer a configuração utilizando o subdomínio para ele funcionar com essa forma aqui. O blue aqui no caso funciona porque ele está lá com o default, mas se eu colocar aqui green, ele também tá apontando lá pro meu blue também. Não tá funcionando, ele tá errado, porque ele não tá resolvendo corretamente. Eu vou colocar ele resolvendo corretamente dessa vez. Vou colocar aqui, ó, o meu ingress traço o host agora eu vou resolver eu vou completo e mesma coisa networking.k8s.io barra v1 beta 1 kind ingress metadata name e eu vou colocar aqui ingress ingress host vou colocar aqui o post opa roxo.com.br

**[15:09]** completa aqui, eu já boto back-end, eu não vou ter resolução por path, só realmente o meu host, esse porte vai ser 80 e agora eu também posso fazer aqui green pronto então agora eu tenho resolvendo ó pelo domínio apply f ingress host tá criado lá, ó kubectl get ingress tem aqui, ó, as duas formas de resolver colocar kubectl describe ingress ele mostra aqui ó os dois holes e para qual back-end ele tá indo você vê que ele monta uma árvore bonitinha aqui certinho é bem tranquilo de entender agora eu vou pegar esse cara e vou testar e a funcionou e aqui ó ponto aula mesma coisa você vê aqui. Aula.cube.dev. Barra.

**[16:05]** Blue. De boa também. Aula.cube.dev. Barra.green. Também funcionando. Então eu tenho aqui tudo. Resolvendo. Com o host. Ou com path. Aqui com um domínio só. Tudo isso. Configurado. Através. Do meu inglês. ou com path aqui com domínio só tudo isso configurado através do meu Ingress e lembrando que eu posso fazer isso utilizando tanto vários arquivos né como eu fiz aqui quanto eu também posso pegar e colocar tudo em um arquivo só eu normalmente aconselho a colocar em vários arquivos porque cada inglês vai ser para uma aplicação para um serviço que você tá criando ali junto com seu de pó e mente com seu réplica 7 com seu stateful 7 por aí vai ok então é assim que eu trabalho resolvendo nomes aqui com meu inglês controller a um ponto muito importante aqui ó lembra que tava aqui ou de balance eu vou fazer o seguinte eu vou agora no posto não como cluster IP colocar aqui e eu salvar blue e o deployment green aí não deixa eu colocar aqui como cluster ip, eu tenho que deletar, eu vou deletar depoimento novamente não vai me afetar e tá lá ó criando de novo o bctr get services

**[18:12]** e agora estão como coisa aí eu não tô gastando dinheiro com IP externo eles não estão utilizando o de balance mas se eu for aqui na minha aplicação continua funcionando porque agora quem tá externo é o ingress controller e ele chama aqui ó os serviços pelas regras do ingress e tá dentro do cluster não tem problema ele pode ser IP. Então é assim que eu trabalho com o Ingress Controller e as configurações utilizando o Ingress.

---

← [Configurando host localmente](../m21-expondo-a-sua-aplicacao-com-ingress/dp15-m21-a03-configurando-host-localmente.md) · [Introduçao](../m22-expondo-a-sua-aplicacao-com-ingress/dp15-m22-a01-introducao.md) →
