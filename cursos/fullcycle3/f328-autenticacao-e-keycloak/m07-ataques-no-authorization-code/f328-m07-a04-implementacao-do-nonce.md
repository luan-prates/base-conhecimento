---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Autenticação e Keycloak"
modulo: "Ataques no authorization code"
aula: 4
titulo: "Implementacao do nonce"
duracao: "12:31"
status: transcrita
conteudo_id: 10978
video_id: "8f6680e4-f975-4d5e-9c0d-3c9045ece4c8"
temas: []
---

# Implementacao do nonce

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Autenticação e Keycloak](../f328-autenticacao-e-keycloak.md) › [Ataques no authorization code](f328-m07-ataques-no-authorization-code.md)

← [Replay attack e nonce](../m07-ataques-no-authorization-code/f328-m07-a03-replay-attack-e-nonce.md) · [CSRF Attack](../m07-ataques-no-authorization-code/f328-m07-a05-csrf-attack.md) →

## Transcrição

**[00:00]** Saudas, beleza? Continuamos essa saga aqui no KeyCloak. Nós vamos implementar agora a proteção do nonce, o number, number use once, para que a gente livre a nossa aplicação aqui do replay ataque. Então, na última aula, a gente entendeu a questão teórica que vamos para a prática, vamos ser bem diretos aqui. Uma coisa que eu não posso esquecer, inclusive, eu estou usando aquele código de duas aulas atrás, eu vou deixar ele aqui por enquanto, porque a gente consegue ver, de fato, o ataque que não vai prosperar. Então, a gente vai criar aqui o valor do nosso nonce, vou utilizar o modo de criptografia aqui do Node, pode ser um random byte 16, porém, eu quero fazer aqui um base64, que ele vai gerar um hash aleatório para mim.

**[01:04]** O código aleatório do nonce pode ser o código que você quiser, desde que tenha uma chance minúscula ou nenhuma de gerar um código igual, porque aí você está minimizando os riscos desse ataque. A gente tem risco de gerar um nonce igual, então, você tem uma chance de acontecer um ataque. Beleza, então agora eu chamo o meu rec session nonce, armazenando o nonce, ele vai falar aqui que não existe isso na sessão, a gente utiliza aquele expect error aqui. Aí eu vou salvar a sessão para poder persistir isso que foi feito.

**[01:50]** Aqui para a minha sessão bonitinha, beleza. Agora, eu vou passar esse nonce nos meus parâmetros. Então, eu já estou passando ele aqui, show de bola. Só isso aqui já vai permitir que a gente veja a primeira parte, que é ver esse nonce no meio do payload do nosso token. Aí, a gente teria que fazer a troca. Por enquanto, eu vou deixar esse callback aqui, depois a gente faz o teste fazendo o replay. Então, volta ali o estado original, acho que eu não mudei outras coisas aqui não. Vamos ver aqui se o meu nodemon não crashou.

**[02:40]** Está tudo bonitinho ali. Então, agora, vamos fazer a autenticação novamente. Já está autenticado lá no QCloak, se eu fizer um barra login aqui, ele vai falar que a redirect URI está inválida. Eu tenho que mudar aqui de volta, meu redirect URI aqui para callback. Vou fazer a validação lá. Está diferente. Então, barra login, beleza. Então, vamos dar uma olhada aqui nos tokens. Onde termina o meu access token? Termina aqui, abrindo jwt.io.

**[03:27]** Aqui o nosso nonce, que é o base64 que foi gerado. Pegando também o refresh token. Essa tela aqui é ruim, o do Firefox é bem melhor. Cadê? Não quero abrir isso aqui. Acho que estou fazendo um console log disso aqui. Está mais fácil. Vou pegar o refresh token. Vou passar ele para cá. O nonce está aqui também. E, por último, o id token.

**[04:15]** Vamos colocar aqui também. Está aqui o nonce. Então, todos os três tokens estão com esse nonce e eles precisam ser validados agora. Voltando aqui para o nosso callback, o que a gente vai ter que fazer aqui? A gente vai ter que decodificar esses tokens e fazer um callback. A gente vai ter que decodificar esses tokens e fazer essa validação. Então, vamos fazer aqui o seguinte. Eu já estou fazendo a decodificação do access token. Então, vou mudar isso aqui para payload access token. Vou duplicar aqui.

**[05:02]** Eu tenho o refresh token e o id token também. Então, nós temos refresh token e id token. Agora vem um if. Ele vai conseguir fazer para mim. Se o nonce do nosso access token for diferente da sessão, eu vou colocar um ou. Se os outros também forem diferentes, a gente vai lançar um erro.

**[05:54]** Agora eu tenho que ver aqui em relação... Está falando que é possivelmente nulo. Então, eu vou colocar aqui o assertion. Na verdade, nenhum dos dois... Se eu forçar a conversão disso aqui para string, ele vai... Ou melhor, para string não. Para n. Estou colocando o n aqui justamente para poder a gente ser direto aqui no nosso exemplo. Aí, para tirar esses errinhos aqui, ele não ficar chiando ali, vamos colocar o expect error.

**[06:45]** Então, aqui eu lanço uma resposta. A gente pode colocar um status... 4201, no authorized. A gente está tentando fazer aqui um acesso e não está condizente. O processo de autenticação não terminou. Na verdade, aqui o 403 seria not authorized ou forbidden. Poderia colocar um unauthenticated. E eu teria que retornar aqui para ele não terminar o processo. Então, olha só. Se o meu nonce não é válido, eu até gerei o token, mas ele ficou dentro do ambiente do meu back-end.

**[07:41]** O atacante não viu. O token pode ter sido até... O token, na verdade, ele vai ser gerado. Mas ele não vai ter acesso. E eu não terminei aqui o processo da sessão. Então, pronto. Nos livramos do ataque. A gente tem que ver se não quebrou a nossa autenticação convencional. Vamos ver se o nodemon não... Cachou, beleza. Agora, voltando para cá, vamos fazer um login novamente. Percebe-se que esses tokens aumentaram um pouquinho, porque quanto mais informações tiverem no payload, mais vai ser o hash, o base64 vai ser maior.

**[08:30]** Então, show de bola. Agora, o que a gente vai fazer? Vamos voltar para aquela situação que estava antes. Aqui, teste. E aqui vai ser teste também, porque a gente consegue usar o nosso replay-ataque. Vamos voltar para cá. Ao fazer o processo de login, está aqui o nosso endereço. Ele não terminou ali o processo, não trocou o token. Eu passo para cá. Mudo aqui para callback. E aqui para host docker internal. Beleza.

**[09:18]** Eu tenho outro terminal aqui aberto, que a gente usou na aula passada. Na aula retrasada, na verdade. Então, vou executar. Vamos ver o que vai acontecer. E olha só. Claro que aqui a gente está simulando as duas chamadas de uma vez aqui, mas eu teria uma chamada da vítima e a chamada do atacante. Mas nesse caso aqui, nenhuma delas eu consigo, porque esse processo que está fazendo aqui, quando ele bateu no callback, ele vai tentar, ele gerou aqui o token. Ele fez a geração do token.

**[10:08]** Mas o nonce não tem na sessão. Então, ele retornou o unauthenticated para os dois. O token foi gerado ali e foi perdido. Ninguém tem acesso a ele. Beleza. Então, esse é que é a proteção chamada de nonce. Então, isso aqui que é legal, pessoal. A gente está entendendo fundamentos nessas aulas. Você pode pegar libs e etc, que vão abstrair isso para você. Mas o que interessa é que a gente conheça esse formato. Você pode até usar a lib depois para a linguagem de programação que faz essa implementação. Ela já vai fazer essa checagem, vai gerar um nonce para você na hora de gerar o URL.

**[10:58]** Mas a gente tem que ter consciência que esse tipo de ataque existe. Se você, de fato, está querendo implementar um servidor de identidade, garantir segurança, a gente precisa estudar as vulnerabilidades dos processos. O que eu quero passar aqui no curso é justamente esse conhecimento. Que usar a lib... Beleza, você pega ali a documentação e usa. Mas o porquê que está acontecendo as coisas? Você vai sair desse curso conseguindo implementar esse authorization code, que é o que a gente está focado aqui ainda, na mão. Pode implementar. E não é difícil. A gente vê aqui que tem que gerar o URL de login e depois fazer a troca do code. Então, não precisaria de uma biblioteca, necessariamente. Esse apego que, às vezes, a gente pode sempre...

**[11:44]** Não, eu quero fazer aqui com a biblioteca. Às vezes, você pode ter uma lib que não está muito bem implementada. O authorization code não tem essa proteção. Porque a pessoa que implementou não sabe. Nem por mal. Ela não sabe, não está implementada ali. E você pega e agrega na sua aplicação crítica. Pode ser que, por seu nível de segurança, você não tenha esse risco de alguém fazer um ataque desse tipo. Pode nunca acontecer. Mas está ali a vulnerabilidade da lib que você colocou. Você verificou se a lib faz a implementação do nonce? Você só vai verificar se você saber que existe esse tipo de ataque. Maravilha, pessoal. Então, vamos seguir na nossa saga.

**[12:30]** É isso aí. E até a próxima.

---

← [Replay attack e nonce](../m07-ataques-no-authorization-code/f328-m07-a03-replay-attack-e-nonce.md) · [CSRF Attack](../m07-ataques-no-authorization-code/f328-m07-a05-csrf-attack.md) →
