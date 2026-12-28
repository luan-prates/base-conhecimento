---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Encoder de Vídeo com Go Lang - Codeflix"
modulo: "Upload Manager"
aula: 6
titulo: "Testando upload"
duracao: "10:54"
status: transcrita
conteudo_id: 6222
video_id: "24e8e069-add6-476d-86be-d296e95d8ae4"
temas: []
---

# Testando upload

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Encoder de Vídeo com Go Lang - Codeflix](../f333-encoder-de-video-com-go-lang-codeflix.md) › [Upload Manager](f333-m07-upload-manager.md)

← [Implementando worker de upload](../m07-upload-manager/f333-m07-a05-implementando-worker-de-upload.md) · [Finalizando implementação do jobservice](../m08-job-management/f333-m08-a01-finalizando-implementacao-do-jobservice.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora chegou a hora da verdade. A gente vai verificar se realmente essa parada toda funciona. Então eu vou criar um arquivinho de teste. Não necessariamente a gente vai ter que rodar esses testes toda hora. O bom é que o Gol cacheia muita coisa, então dá pra gente brincar. Como você já deve ter visto aqui, tá? Aqui tem um arquivo convite, tá? E a gente vai querer subir o resultado dos nossos uploads nesse bucket mesmo, tá? Eu deixei aberta essa aba aqui pra você que queira entender um pouquinho melhor sobre Chainless no Go. Gobyexample.com.chainless Legal? Então, seguinte, meu povo, vamos lá. Eu vou chegar agora aqui no meu Upload Manager e eu vou criar um arquivinho chamado de Upload Manager underline test. Legal?

**[01:03]** Vou colocar aqui service test e eu vou copiar basicamente tudo que a gente fez até agora aqui do outro teste e eu vou jogar aqui. A gente vai ter diferenças aqui, obviamente, tá? Então a gente tem o init aqui, o prepare a gente não precisa porque tá no mesmo pacote, a gente vai usar da mesma forma, tá? E aqui eu vou chamar de service upload, legal? Então basicamente a gente baixa tudo isso, roda, a gente não vai querer dar um finish, obviamente, porque senão ele vai apagar os arquivos e não vai ter como a gente fazer o upload. E a partir daqui, o que eu quero fazer é rodar esse processo todo. E pra isso, aqui no upload manager, a gente tem o nosso new video upload.

**[01:51]** Então eu vou colocar o seguinte, ó, video upload 2.0 igual a new video upload. Legal? E no video upload, eu tenho a parada aqui chamado de Output Bucket, legal? Que é igual a esse Code Education Test. É para cá que ele vai colocar a saída dos nossos arquivos de upload. E eu vou colocar Video Upload.Video Path. E é para onde o nosso vídeo está para ele fazer o processo de upload, tá? O que a gente pode fazer inclusive tá pessoal a gente poderia deixar que criar um uma pasta onde tem todos os arquivos e daí a gente só faz o teste de upload nessa vibe que a gente está eu vou fazer fazer o processo de download depois de upload mas a gente poderia deixar uma pasta fixa com o arquivo para a gente fazer todo esse teste.

**[02:53]** O VideoPath, nesse nosso caso, ele vai ser os.gavit.env, o localStoragePath, barra, e aqui que vem a coisa, é no próprio vídeo.id, Porque ele fica dentro dessa pasta. Legal? A gente cria uma pasta chamada vídeo com o id da parada pra gente conseguir trabalhar. Lembra? Espero que sim, né? Então, agora que a gente tem isso aqui, tá? A gente finalmente, a gente consegue rodar algo interessante, que é o nosso vídeo upload ponto process upload nesse process upload ele vai falar quantos quantas threads a gente quer colocar aqui 50 e qual que é o done upload ou seja um canal que eu preciso de string para a gente saber se essa parada terminou então vou criar aqui um dan upload dois pontos igual a make a tcheco eu falo formato de string legal e eu vou passar ele aqui ó dando upload e obviamente tá pessoal que esse cara aqui ele só vai terminar de rodar no final das contas quando o dano upload estiver pronto, tá?

**[04:10]** Então esse cara aqui eu posso até rodar ele eventualmente com uma GoFunction e eu posso falar o seguinte, ó eu posso colocar assim, o result dois pontos igual a dano upload aqui então o que que acontece e o result que eu quero é require ponto equal result upload completo, legal? por que que eu digo isso? porque quando a gente consegue terminar aqui ó, e deu tudo certo, a gente vai ter o dano upload com esse valor. Se o dano upload estiver com outro valor aqui, é porque a gente teve erro, e daí o erro não vale, né?

**[04:55]** A gente teve um problema aí no upload, tá? Pessoal, uma coisa que é importante eu deixar claro, nem sempre é fácil a gente testar coisas que não dependem só da gente, por exemplo, esse teste pode falhar porque o Google sai do ar, tem um problema de conexão tá? Então por isso que é importante a gente testar, usar esses testes em momentos específicos e não em todo momento quando você está digitando e criando o seu programa, porque isso, tá? Vai além de um controle que a sua aplicação pode ter. Legal? Um ponto que é importante que você pode fazer eventualmente é trabalhar com o Mox e tudo mais, mas nesse caso seria extremamente complexo, eu acho que não vale a pena a gente gastar energia aqui.

**[05:41]** Então quando a gente fizer isso, ele vai iniciar o processo, vai fazer o download aqui pra gente de toda a parada e se o dano upload quando essa parada rolar, terminar for igual a upload completed, né? A gente deu tudo certo. Se não der upload completed, vou resultar em outra coisa, aí a gente tá com algum problema. Então eu vou aqui no meu terminal. Uma coisa que eu dou uma dica pra vocês, sempre rode um clean no Go, no test cache, porque às vezes o Go ele bota tudo no cache os seus testes e daí se rodou, acertou alguma vez né? Ah, já era. Tô limpando aqui somente pra garantir que a gente não vai ter esse problema. E agora eu vou rodar. Go test, ponto. E vou rodar e vamos ver se a gente acerta de cara esse upload.

**[06:35]** Aqui pra gente. E falhou o nosso upload. Falhou. Por que que falhou? Vamos olhar aqui. É... Falhou. Por que que falhou? Vamos olhar aqui. Então, olha só. Estava esperando upload completed. Estava esperando uploaded completed. Tem algum errinho besta aqui. Upload completed. Ah. É upload completed. Estava até errado na hora que estava colocado aqui. Beleza, vamos rodar novamente para ver se essa parada funciona agora. Go test. Opa, passou os nossos tests.

**[07:24]** Então o que significa, meu povo? Significa Que o nosso upload funcionou E foi tão rápido dessa forma Porque eu tô trabalhando com uma concorrência De 50, se eu tivesse trabalhando Com menos ia demorar mais E etc, e etc E esse é o importante Eu rodei algumas vezes aí Durante esse processo da gravação Com edição, tudo. Então deve ter mais pastas, inclusive, lá no GCP. Vamos apagar todas essas pastas e subir novamente, somente pra você ver que a parada tá rolando. Eu vou chegar aqui no GCP, deixa eu dar uma atualizada aqui no bucket, que tinha criado um monte, que eu rodei várias vezes. Deixa eu fazer o seguinte. Somente pra gente garantir que tá tudo em ordem, né? Vou deixar apenas o arquivo.

**[08:10]** Vou excluir todos os objetos. Maravilha. Eu vou também chegar aqui e vou dar um rm-rf barra tmp asterisco, pra ficar limpinho essa minha pasta. E agora, vamos ver se essa parada funciona novamente. Eu vou dar um clean aqui também pra mim. E agora eu vou dar um go test. E vamos rodar. Vamos lá, o repositório já rodou, essa parte é simples, né? E prontinho, funcionou. Agora eu vou aqui em cima, vou atualizar o meu bucket e tá aqui, ó. 3393 e etc.

**[08:56]** E estão os arquivos aqui que a gente estava querendo. Somente pra gente ver quantos arquivos essa parada tinha, eu vou fazer o seguinte, eu vou mandar apagar, vou dar um excluir, tem 285 arquivos, um videozinho pequenininho. Agora, um ponto importante que eu vou fazer agora aqui, é eu vou chegar aqui e vou dar uma olhada no meu tmp, ls-lh barra tmp e lembra? 3393 foi exatamente aquela pasta que ele subiu ali pra gente, aqui a gente tem que ter a quantidade dos nossos arquivos beleza? então mais uma parte foi embora galera, depois se a gente quisesse, a gente até podia rodar aquele nosso finish, né?

**[09:48]** Pra ele matar esses arquivos aqui, tá? Mas é aquela história. Depois eu vou tirar esse teste daqui pra ele não ficar misturado com os nossos testes, que testa tudo e tudo mais, tá? Principalmente porque não é o nosso intuito nesse momento fazer esse tipo de teste, eu só queria garantir que essa parada tava funcionando tá funcionando, ele tá fazendo rapidinho, tá com 50 processos, e depois quando a gente for fazer aqueles testes mais manuais, a gente vai ver log por log dessa parada rolando beleza? De qualquer forma tá? Tamo nessa meu povo, tamo nessa já foi mais uma parte aí embora, a parte do upload manager. Perceba que tudo que a gente fez agora, a gente nem chegou perto ainda dos jobs, que é o que vai fazer todo o ciclo da parada funcionar, e aí em cima disso a gente vai ter RabbitMQ, a gente tem bastante coisa ainda pela frente, mas a gente já caminhou bem bacana aqui com a parte de vídeos.

**[10:45]** Beleza? Um grande abraço e até o nosso próximo capítulo.

---

← [Implementando worker de upload](../m07-upload-manager/f333-m07-a05-implementando-worker-de-upload.md) · [Finalizando implementação do jobservice](../m08-job-management/f333-m08-a01-finalizando-implementacao-do-jobservice.md) →
