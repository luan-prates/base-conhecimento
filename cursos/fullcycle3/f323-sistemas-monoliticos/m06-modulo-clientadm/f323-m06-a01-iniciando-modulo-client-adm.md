---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Módulo ClientAdm"
aula: 1
titulo: "Iniciando módulo Client-Adm"
duracao: "05:41"
status: transcrita
conteudo_id: 8628
video_id: "1c2f6c63-e07d-4e4c-b9f2-4e14414d8fff"
temas: []
---

# Iniciando módulo Client-Adm

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Módulo ClientAdm](f323-m06-modulo-clientadm.md)

← [Finalizando StoreCagalogFacade](../m05-store-catalog/f323-m05-a15-finalizando-storecagalogfacade.md) · [Implementando caso de uso AddClient](../m06-modulo-clientadm/f323-m06-a02-implementando-caso-de-uso-addclient.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Neste nosso capítulo a gente vai fazer mais um módulo aqui no nosso sisteminha, para que a gente possa cumprir todos aqueles pontos que a gente já falou para a gente conseguir fazer um pedido na nossa loja virtual, mas que ao mesmo tempo esses módulos eles sejam bem independentes. Agora a gente vai fazer um módulo extremamente simples, mas ele é necessário que a parte do nosso, a administração de clientes, tá? Então o que eu vou fazer? Eu vou criar aqui para mim um client ADM, logo de cara no nosso client ADM eu já vou criar uma pastinha de domain, dentro dessa minha pastinha de domain eu já vou colocar um client.entity.ts, legal? E nessa minha pastinha aqui, toda bonitinha, a gente vai fazer já as nossas definições. Como eu já, a gente já está esperto nesse ponto e cada vez mais está ficando mais simples, eu vou chamar um cara que chama de client props, nesse client props eu vou ter o ID do cara, mas esse ID aqui é um ID de verdade, o nosso velho object, tá? Eu vou ter um name, eu vou ter um email e eu vou ter o address do cara aqui também para mim, legal? Esse é um ponto eu vou deixar esse ID aqui como opcional, né? Se eu quiser criar um client que já exista com esse ID, eu estou feliz e contente. E agora o que eu vou fazer? Eu vou criar a minha classe, export default

**[01:41]** class client extends o meu base entity, legal? E ele implementa o nosso aggregate root aqui para gente, legal? E agora galera, como você pode saber, perceber, o que eu estou fazendo aqui no final das contas é simplesmente criando algo extremamente simples para a gente trabalhar. Então olha só que interessante, eu vou criar um private name, criar uma string, um private email e um private address, o nosso construtor recebe o nosso props e aqui a gente faz essa nossa chamada. E finalmente, o que eu vou fazer? Eu vou criar os nossos métodos que nesse caso eu vou colocar apenas getters aqui, tá? Então vou colocar um get name, vou colocar um get email e vou colocar o nosso get address, tá? Eu não preciso, eu não quero nem dar set. Eu não sei se vocês estão percebendo, galera, mas o que eu estou fazendo aqui nesse momento, eu estou criando a minha entidade com o mínimo que eu preciso para botar a nossa lojinha funcionar, porque eu não me canso de falar aqui, galera. Tudo isso que a gente está fazendo é para mostrar módulos se comunicando em sistemas monolíticos, tá?

**[03:03]** Essa parte de domain driven design, explicando diferenças de domínio rico, domínio anêmico, todas essas coisas a gente já viu, então eu estou tentando fazer da forma mais simples, mais multigrosso possível para a gente conseguir trabalhar nesse nosso ponto aqui. Nossa entidade, ela já está montada aqui nesse momento. Então nesse caso, o nosso próximo passo aqui para gente vai ser o que? O nosso use case, tá? Então eu vou criar uma pasta aqui chamada de use case e eu vou criar já aqui, olha como é que a gente está adiantado já hoje, eu vou criar uma outra pasta chamada de Add Client aqui para mim, legal? E nesse nosso Add Client eu vou criar aqui para mim o quê? O nosso add-client.usecase.gto.ts e esse meu cara aqui, basicamente, a gente vai ver o que a gente precisa no nosso GTO, ou seja, os dados de entrada e os dados de saída aqui para mim. Então nesse caso eu vou colocar um export interface add-client-input-gto e esse cara, ele vai ter um name, vai ter e-mail e vai ter uma address, tá? Eu posso passar, caso eu queira, um id?

**[04:26]** Eu vou colocar que eu posso, mas opcionalmente aqui para mim. E no meu export, eu vou colocar export interface add-client-output-gto que ele vai ter que retornar para mim o id, o name, o e-mail, o address, um created at e um updated at, tá? Eu quero isso. Então toda vez que eu criar um novo cliente, eu tenho que ter isso aqui de resposta aqui para mim e o meu interface vai começar com letra aqui para mim. E por último, tá? Para esse vídeo não ficar gigante, o que nós vamos fazer? Nós vamos dar um add-client.usecase.spec.ts para criar o nosso arquivo de teste e eu também vou dar um add-client.usecase.ts que vai ser o nosso arquivo realmente do use case. Legal? Esse nosso teste aqui de forma geral, ele vai ter que ser algo extremamente simples, tá? Por quê? Porque a gente só vai verificar se a gente consegue adicionar um novo cliente. Então a gente vai continuar isso aí no nosso próximo vídeo e vamos nessa!

---

← [Finalizando StoreCagalogFacade](../m05-store-catalog/f323-m05-a15-finalizando-storecagalogfacade.md) · [Implementando caso de uso AddClient](../m06-modulo-clientadm/f323-m06-a02-implementando-caso-de-uso-addclient.md) →
