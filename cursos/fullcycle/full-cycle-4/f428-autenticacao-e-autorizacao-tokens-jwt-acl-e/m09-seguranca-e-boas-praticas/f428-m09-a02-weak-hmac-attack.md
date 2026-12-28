---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "Segurança e boas práticas"
aula: 2
titulo: "Weak HMAC Attack"
duracao: "05:28"
status: transcrita
conteudo_id: 15806
video_id: "89d226a6-6900-41a7-bf93-b813fca62f0d"
temas: []
---

# Weak HMAC Attack

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [Segurança e boas práticas](f428-m09-seguranca-e-boas-praticas.md)

← [Sobre este capitulo](../m09-seguranca-e-boas-praticas/f428-m09-a01-sobre-este-capitulo.md) · [RS256 as HS256 Attack](../m09-seguranca-e-boas-praticas/f428-m09-a03-rs256-as-hs256-attack.md) →

## Transcrição

**[00:00]** Vamos falar sobre o IKHMEC ATTACK, ou ataque usando uma chave secreta fraca. Esse ataque se dá quando usamos o HS256, ou seja, aquela chave secreta que nós usamos lá no começo do curso, ela que é capaz de gerarmos novos tokens e também de verificar se um token foi gerado por aquela chave secreta. Quando uma chave secreta é fácil de adivinhar ou muito pequena, então ela abre brecha para que um brutal force possa romper com essa segurança. Ou seja, nós podemos rodar um algoritmo tendo um exemplo de token até que a gente consiga adivinhar essa chave secreta. E uma vez adivinhada, pronto, toda a segurança foi quebrada. Para fazer isso, posso usar qualquer linguagem de programação qualquer, basta que você tenha uma sequência de caracteres, uma forma que você vai combinando para poder gerar uma chave secreta e um token de exemplo e você vai tentando ver se aquela chave secreta valida aquele token. Se validou, você quebrou a segurança. Mas existe um comando chamado de hashcash, que pode ser instalado no Linux, Mac ou Windows, que torna essa nossa tarefa mais fácil.

**[01:11]** Então, o primeiro ponto é você ter um JWT de exemplo. Vamos supor que você queira invadir um determinado sistema, você pode pegar um JWT ao você fazer um login, mas aí você quer, obviamente, gerar um outro JWT para poder invadir como administrador ou fazer outras coisas. Então, você vai guardar esse token num arquivo qualquer, chamado qualquer coisa, que eu coloquei como JWT hash.txt, e um universo de palavras, de letras, que esse hashcat vai combinar. Então, esse "-a0-m16500", vai fazer com que a gente use...

**[01:57]** Essa opção aqui é para usar justamente o HMEC SHA-256, e o "-0", para ele poder usar toda a combinação possível aqui dentro desse arquivo. Então, ele vai ficar tentando e aí, dependendo do seu word list, ele pode gastar muito tempo ou não. Então, o ponto é justamente criar uma chave secreta muito forte que algum dia alguém pode adivinhar sim, mas vai demorar tanto tempo e vai custar tanto dinheiro para poder ficar fazendo essa execução, que não vai ser incentivado a fazer isso. A questão de segurança muitas vezes é você desincentivar aquele golpe a acontecer. Então, uma sugestão é usarmos algum comando que gere alguma coisa bem aleatória.

**[02:46]** Não tente usar alguma coisa básica, porque isso torna mais fácil a adivinhação. A questão é que o SHA-256 utiliza um algoritmo de 256 bits, ou 32 bytes. Então, é recomendado que, imagina que a gente está assinando um token JWT a gente está fazendo a assinatura do header e do payload com essa chave secreta se eu passo uma chave secreta muito pequena como é um algoritmo de 256 bits ele vai preencher ali o restante se você não tem uma chave secreta pelo menos de 32 bytes.

**[03:31]** Então ele preenche com zero e os atacantes sabem, eles estudam isso. Então se você cria uma chave pelo menos de 32 bytes, ela se torna muito segura e muito, muito difícil de ser adivinhada. O comando openSSL range-base64-64 vai gerar uma chave com 512 bits. Vamos pegar aqui de exemplo. Olha o tamanho dela aqui, ela vai ser um base64. Vai ser isso tudo aqui e ela é muito aleatória, vai combinar caracteres especiais, vai ter o igual letras maiúsculas e minúsculas isso aqui é muito difícil de ser adivinhado, né?

**[04:18]** quanto difícil? você pode passar às vezes anos para tentar fazer essa adivinhação. E, claro, se eu estou em algum sistema que utiliza o HS256, eu posso simplesmente trocar essa chave de vez em quando. Enfim, então vai ser totalmente inviável. Agora, muitos sistemas vão estar vulneráveis porque, no caso nosso, aqui nós criamos uma variável de ambiente, essa variável de ambiente está como secret aqui, muitas vezes os desenvolvedores acabam copiando um valor talvez não tão simples como esse, mas um pouquinho mais difícil, mesmo assim, se eu tiver um secret, 1, 2, 3, 4, 5, 6, 7, aqui, se torna bem fácil, né? Então, você tem uma base de secrets que são muito utilizados por aí que provavelmente você está usando no seu modo de desenvolvimento então isso acaba, às vezes, tendo o não devido cuidado se coloca em produção ali algo fraco, imaginando que, ah, não vai ter acesso então não vaza, né? Então a gente está mostrando aqui que é muito possível disso acontecer

---

← [Sobre este capitulo](../m09-seguranca-e-boas-praticas/f428-m09-a01-sobre-este-capitulo.md) · [RS256 as HS256 Attack](../m09-seguranca-e-boas-praticas/f428-m09-a03-rs256-as-hs256-attack.md) →
