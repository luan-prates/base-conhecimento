---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Kong"
aula: 7
titulo: "Kong no Kubernets"
duracao: "15:17"
status: transcrita
conteudo_id: 16233
video_id: "5c743ae2-e902-44fb-8bb6-9c85fc4667bc"
temas: []
---

# Kong no Kubernets

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Kong](f408-m02-kong.md)

← [Versionamento de configurações](../m02-kong/f408-m02-a06-versionamento-de-configuracoes.md) · [Kong Manager](../m02-kong/f408-m02-a08-kong-manager.md) →

## Transcrição

**[00:00]** Fala pessoal, tudo bem? Seja muito bem-vindo a nossa aula prática aqui, onde a gente vai estar fazendo a instalação do do Kong API Gateway em um cluster Kubernetes. Obviamente eu vou estar optando aqui para fazer a instalação no ambiente local para estar facilitando os nossos testes. Então hoje a gente vai estar configurando ele no ambiente leve e local, a gente vai estar utilizando a ferramenta chamada candy ou seja cuba nits em de docker que basicamente ele vai estar utilizando é containers né que ele gerenciados pelo docker ou pode uma que é o meu caso aqui como eu continuo utilizando ele no ambiente linux o e também vão tá utilizando realmente é uma ferramenta que permite e facilita a nossa instalação e atualização de aplicações dentro do Kubernetes.

**[00:49]** O Helm funciona como um gerenciador de pacotes dentro do Kubernetes, semelhante ao APT, DNF, por exemplo, o próprio NPM fugiu da mente, que apesar de ser um gerenciador de dependência, mas ele também permite fazer essas instalações. No caso, a gente vai estar aqui usando ele para estar fazendo a instalação do Kong com configurações já pré-definidas de forma mais simples e utiliz, e até mesmo um pouco mais seguras para a gente estar utilizando. Então, primeiro passo aqui, eu vou dar um CD saindo desse diretório, e vamos estar criando um novo, falando que é a aula implementação com o gui no cubanis está entrando nesse diretório o primeiro passo que a gente precisa fazer é criar um cluster através do kind então eu vou estar criando aqui um arquivo chamado kind-config.yaml eu já tenho aqui um arquivo pronto então só vou copiá-lo e colá-lo então basicamente aqui a gente define a versão da API que vai ser utilizada a role do control plane e qual que serão as portas mapeadas no caso aqui eu vou estar expondo

**[02:29]** na 8088 mas poderia ser melhor, vamos continuar na 8000 era na 8000 que a gente estava exportando. Vou estar salvando esse arquivo. E agora a gente precisa estar rodando o comando de criação do cluster. Então, no caso, vai ser o kind create cluster. O nome eu vou definir como cong demo. config kindconfig.emo então ele vai começar a rodar fazer a criação e todo o setup ali do nosso ambiente e vai estar estartando ali o nosso control plane ele está finalizando finalizou a gente pode estar mudando o contexto aqui do cluster que a gente vai estar utilizando, então eu posso fazer um um sudo kubectl cluster info context kind cond demo cluster info context-kind-cong-demo então agora a gente vai estar rodando, então o control plane vai estar rodando nessa porta deixa eu até...

**[03:59]** aqui a gente consegue estar visualizando o status, então no caso aqui ele vai dar um forbidden, porque é um usuário anônimo, então a gente não tem acesso, mas aqui o nosso serviço já vai estar rodando. Então era só para demonstrar que estava ok o nosso serviço. Dada isso, a gente precisa agora fazer a instalação do Kong via Helm. a gente precisa agora fazer a instalação do Kong via Helm. Então a gente vai executar o comando helm repoed kong rtps aircharts kong hq, onde ele vai estar buscando toda a configuração do com aqui como eu já tinha feito previamente, preparado a aula já vai dar aqui que existe a gente vai fazer um realm update pra estar atualizando ali as configurações então atualizou o nosso chart e agora na sequência a gente vai ter que fazer um comandinho aqui bem grande, que vai ter que fazer um comandinho aqui bem grande que vai ser o realme install cong do repositório cong barra cong namespace vai ser do cong que a gente criou set inverse controller é inverse controller ponto install cids false vou colocar uma barra invertida aqui pra quebrar a linha menos menos set proxy type

**[05:40]** igual node port menos menos vou colocar cada um em cada linha para ficar mais fácil, igual a 30 mil menos menos 7 o time pode corte não repetindo na verdade é a com enabled igual a true se a gente colocar igual a false a gente não vai ter mais acesso ao portal de administração do nosso API gateway então vou dar mais um barra set admin .type igual a node port barra invertida menos 7 admin .http enabled goto barra invertida menos 7 admin .http e e e e e e vamos é o manager.http

**[07:47]** node port 21.01 menos menos 7 env database como off, então a gente vai estar utilizando de modo dbs 7 ingress controller.enabled true vamos ver qual é o que ele deu um reconnaissance de option namespace então vamos ver no que a gente errou no nosso comando Ah tá, eu esqueci de Colocar como Helm, o comando install não existe Então é sudo helm install Então a gente aguarda a finalização Ele falou que o nosso Namespace não foi criado.

**[08:48]** Ah, tá. Eu esqueci de fazer um comandinho. Que é o sub... Sudo? Desculpa. Ctl create namespace comb. Agora sim ele tá criado e a gente pode rod jogar novamente o nosso é um então agora ele criou então ele até daqui um starter guide onde a gente pode estar acompanhando eu vou abrir aqui pra vocês darem uma visualizada então aquele a fala que você pode estar aplicando aqui o standard, o gateway class, a instalação do Kong que a gente fez, a criação do namespace e como que a gente pode estar fazendo o teste de conectividade.

**[09:35]** Então por hora a gente vai fechar esse cara e vamos estar voltando aqui para o nosso passo a passo é agora que a gente tem já o nem space fez instalação do cong se a gente fazer aqui o o seguinte comando o que o terminal para ficar, então ele está há praticamente um minuto rodando e como que a gente vai estar expondo esse arquivo a nossos backends então deixa eu fechar isso aqui sem querer a gente vai estar colocando aqui httbin.ym que será o nosso back-end da nossa API então também eu já tenho ele aqui preparado para facilitar a nossa vida então aqui ele segue a mesma estrutura quando a gente está falando dos manifestos do Kubernetes.

**[11:07]** Então ele vai estar expondo na porta 80, protocolo HTTP, a aplicação vai ser HTTP PIN, nosso serviço. E aqui nosso deployment. A gente vai ter aqui o número de réplicas, a nossa app, o template que a gente vai estar utilizando e qual que é a imagem de container então no caso a gente vai estar utilizando essa do KennedyHates vamos dar um save nesse cara agora a gente tem dois arquivos né, o httpbin e o kindconf que a gente aplicou e pra gente estar poder aplicando esse cara a gente vai tá fazendo um sudo cubicetal apply-fhtpin e ele vai falar que o nosso serviço foi criado e foi depoiado então se a gente vir aqui no catpod não mudou nada ainda a gente precisa criar mais um arquivo na verdade o terminal que é o sul do sul durante o ano é o cong ingress e é um que vai ser responsável de fazer toda a configuração de acesso do nosso gateway, no caso ali as nossas regras do próprio Kong.

**[12:32]** Então eu vou colar esse cara aqui. Então perceba que aqui nas annotations do manifesto a gente tem o strip path, que vai ser btrue, onde a gente vai ter qual que é o inverse class name que a gente precisa definir como cong e quais são as nossas regras, então no caso aqui http, o path, a gente vai ter um path http o serviço vai chamar http que foi o que a gente criou lá no nosso serviço eu vou até inclusive mudar esse path para som mente barra vamos salvar oi e aqui é novamente a gente precisa fazer um clube se querão a play menos f com o que Kong Opa, a gente não salvou Ah, eu nomeei ele errado Então não é King E sim Kong, Ingers e M Então vai ser sudo kubectl menos f opa, apply menos f cong ingress então ele criou a nossa configuração de ingress, acessa a nossa rede aqui do kubernetes e se a gente fazer agora um curl menos i pra gente ter mais informações, fazer http://localhost 2.8088

**[14:12]** barra json ah ta esqueci que a gente tinha mudado para prism 8000 38 mil e agora sim o nosso como está funcionando via o brindis estão 200 ok a nossa pele se a gente fazer um guete ele também vai estar retornando né guete esse caso aqui aqui não tem body, se a gente fazer novamente aqui via XML, ele vai devolver um XML e está funcionando conforme a gente viu nas outras aulas, com a diferença que você aprendeu como estar configurando ele utilizando Kubernetes.

**[14:59]** Show de bola? Eu espero que você tenha gostado dessa aula e que você tenha aprendido a fazer a configuração e instalação do Kong utilizando o Kubernetes. E que seja muito proveituoso na sua jornada de aprendizado. Um forte abraço e até a próxima aula.

---

← [Versionamento de configurações](../m02-kong/f408-m02-a06-versionamento-de-configuracoes.md) · [Kong Manager](../m02-kong/f408-m02-a08-kong-manager.md) →
