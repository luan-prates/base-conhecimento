---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Encoder de Vídeo com Go Lang - Codeflix"
modulo: "Serviço de vídeo"
aula: 2
titulo: "Criando service account"
duracao: "06:25"
status: transcrita
conteudo_id: 6212
video_id: "7d92a14f-b891-432f-8e08-80a5ba537621"
temas: []
---

# Criando service account

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Encoder de Vídeo com Go Lang - Codeflix](../f333-encoder-de-video-com-go-lang-codeflix.md) › [Serviço de vídeo](f333-m06-servico-de-video.md)

← [Introdução ao serviço de vídeo](../m06-servico-de-video/f333-m06-a01-introducao-ao-servico-de-video.md) · [Implementando download de vídeo](../m06-servico-de-video/f333-m06-a03-implementando-download-de-video.md) →

## Transcrição

**[00:00]** Bom pessoal, agora vamos iniciar e criar de uma vez por todas a nossa Service Account pra gente tirar isso da nossa frente e a gente começar a codificar e ter as permissões necessárias que a gente precisa pra acessar um determinado banco. Se você olhar aqui na minha tela, você vai perceber que eu estou aqui no GCP, mas eu estou numa opção chamada de IAM e administrador, tá? O IAM, né, ele é uma área específica aqui do GCP que serve pra você trabalhar com os mais diversos tipos de permissão, políticas e tudo mais, tá? Então se você olhar aqui, ó, você vai ter aqui IAM e administrador, tá? E contas de serviço ou service account, tá? Então se você olhar aqui, ó, você vai ter aqui IM e administrador, tá?

**[00:46]** E contas de serviço ou service account, tá? Normalmente eu utilizo meu GCP em inglês, eu não sei o porquê que ele tá aparecendo em português pra mim, tá? Todo meu Mac aqui ele roda em inglês, mas de qualquer forma, bora lá. Tá? Então aqui no seu GCP, o que que você vai fazer? Você vai criar, eu tenho algumas contas de serviço, então você vai fazer o seguinte, você vai criar uma nova conta de serviço, vamos lá, você vai dar o nome de uma conta, eu vou chamar essa conta de Encoder Exemplo, exemplo, tá? E aqui você vai perceber que ele vai estar criando aqui o ID da nossa conta de serviço, tá?

**[01:32]** E quando eu fizer isso, nesse processo aqui, vamos dar um criar, e agora ele vai pedir aqui um papel. Um papel é uma rose, que vai aparecer no inglês pra você. O papel é qual é a função, o que esse cara vai poder fazer ali dentro. E isso é opcional, mas pra gente não é. A gente definitivamente precisa trabalhar aqui. E no caso do nosso papel, a gente vai precisar buscar o Cloud Storage, tá vendo? Então, ó, editor do Cloud Build, nananana, mas a gente vai precisar de um outro camarada aqui, que é o Cloud Storage. Vamos ver se ele aparece aqui. Usuário do Cloud Datastore, Cloud Storage. Deixa eu colocar aqui. Aqui, administrador de ambiente de objetos do Storage, leitor, usuários, agente de serviço, o que eu vou fazer aqui, eu vou colocar administrador de ambiente de objetos do storage, tá? Então ele vai ter acesso a todo o nosso cloud storage, se você quiser, você pode adicionar algumas condições, dá pra fazer um monte de coisa aqui, mas no nosso caso vai ser essa paradinha aqui que você vai poder trabalhar, beleza?

**[02:48]** Então esse cara, ele tendo permissão aqui pro Cloud Storage, você não vai ter problema, eu vou dar aqui um continuar, e agora o que que vai acontecer, tá? Você pode, tá, dar permissões de acesso a essa conta de serviço e etc. A gente não vai mexer nisso. Mas o ponto principal aqui pra gente dessa conta de serviço é a chave. Essa chave que a gente vai ter que fazer o download na nossa máquina pra gente ter as permissões necessárias. Então quando você dá aqui um criar chave, ele vai baixar aqui no JSON, você dá um criar e ele vai aparecer aqui, ó, já pra você fazer o download, tá? Então essa que é a ideia aqui principal, tá?

**[03:34]** Simples assim. Eu já tenho uma chave dessa, tá, no meu computador. E eu vou copiar essa chave pro nosso projeto. Mas você aqui, deixa eu só dar uma olhada, se eu não tô fazendo nada, mas tá ok? Você tendo tudo isso, tá em ordem, deixa eu mostrar aqui pra vocês como é que é essa chave, tá? Vamos lá, deixa eu abrir aqui a minha IDE. Eu tenho, eu vou colar a minha chave aqui que eu já tenho downloadada ela vem com um nome meio bizarrinho tá mas eu renomeei esse nome chamado de bucket predation.json tá eu vou colar aqui e aqui é a minha chave então se você olhar aqui ó ele fala que é uma série se acalmou tipo projeto aí de a prova de id que tá e aqui é aqui é a chave de vento na que ele trabalha legal o cliente e mail também o que o meu encoder aqui o cliente é de url blá blá blá então é basicamente esse arquivo que você precisa tá tempo e colocar aqui pra você trabalhar.

**[04:48]** Eu tô padronizando com esse nome de bucket credencial, porque vai ter um momento que a gente vai ter que carregar nas variáveis de ambiente, qual é o arquivo e o caminho, tá, da credencial que você vai trabalhar. E por que eu digo isso? Porque a gente vai utilizar um pacote, tá? Pra Golang, do Google Cloud Storage, pra gente fazer download, upload de arquivos. E esse camarada, ele busca uma variável de ambiente. Então a gente vai ter que ter essa variável de ambiente setada. E essa variável, basicamente, ela pede o caminho do arquivo de credencial, que é o que a gente vai precisar fazer beleza então comece com essa parte aqui tá em relação à nossas as contas de serviço está aqui ó é um encoder que eu tenho que a conta que eu criei e esse é o exemplo que eu acabei de criar aqui pra você você clica aqui nesse meu encoder você vai ver encoder etc as chaves etc eu posso desabilitar conta se eu quiser eu posso editar que minha conta de serviço tá então basicamente é isso que a gente vai trabalhar beleza então agora que você já sacou isso e aproveita nesse momento entra entra aí na sua conta do Google Cloud Platform e faz o download aí da sua chave.

**[06:10]** Crie uma conta de serviço pra você seguir daqui pra frente, pra quando a gente sair fazendo download de um arquivo, você não ficar ali pra trás.

---

← [Introdução ao serviço de vídeo](../m06-servico-de-video/f333-m06-a01-introducao-ao-servico-de-video.md) · [Implementando download de vídeo](../m06-servico-de-video/f333-m06-a03-implementando-download-de-video.md) →
