---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Autenticação e autorização: Tokens JWT, ACL e RBAC"
modulo: "JWT em clientes frontend"
aula: 13
titulo: "Cookie http only - logout no back-end e front-end"
duracao: "08:08"
status: transcrita
conteudo_id: 15743
video_id: "54bcdf9f-b2d6-4c8b-ae7b-15186fbf90a2"
temas: []
---

# Cookie http only - logout no back-end e front-end

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Autenticação e autorização: Tokens JWT, ACL e RBAC](../f428-autenticacao-e-autorizacao-tokens-jwt-acl-e.md) › [JWT em clientes frontend](f428-m06-jwt-em-clientes-frontend.md)

← [Cookie http only - proteção das rotas e refresh token no front-end](../m06-jwt-em-clientes-frontend/f428-m06-a12-cookie-http-only-protecao-das-rotas-e-refresh.md) · [Vantagens e desvantagens ao usar cookies](../m06-jwt-em-clientes-frontend/f428-m06-a14-vantagens-e-desvantagens-ao-usar-cookies.md) →

## Transcrição

**[00:00]** Para terminarmos essa parte do front-end, vamos para o logout. Agora eu posso ter um logout na minha API. Vamos criar aqui um novo endereço de alpharouter post, quando eu fizer um post para a barra logout. O que eu vou pedir aqui? Eu faço um res clear cookie, passando o access token e passando aqui o refresh token também. Aí nesse caso, eu não tenho nada para enviar aqui na minha API REST, eu posso colocar um 204 que não tem conteúdo nenhum, coloco um status code end dessa forma.

**[00:56]** Inclusive eu acho que a gente até já fez, deixa eu me certificar disso aqui, que nós já fizemos um clearCookie, me certificar disso aqui que nós já fizemos um clear cookie. Já, nós já fizemos um clear cookie. Então o que ele vai fazer é adicionar um set cookie na resposta, colocando access token igual a vazio, então o browser vai lá e faz a remoção. A gente não vai conseguir fazer a remoção no browser, esse é o ponto. Pelas políticas ali do cookie. front-end. Então aqui, essa parte, vou colocar ela junta, fica aqui o local storage. Então agora, para poder fazer o logout, eu acho que até já tem um logout pronto aqui.

**[02:07]** Eu faço o... Eu tenho que continuar passando o credentials include para falar para o browser aceitar as manipulações de cookie que vão vir do servidor. Então, faço a minha chamada e depois eu faço o clear, que vai zerar os meus dois tempos de expiração do token. Então aqui seria http igual a new client cook http only que eu não preciso a gente colocar os tempos aí eu faço http para o logout e eu posso pegar aquelas duas informações que eu já tinha falado a gente pode melhorar o nosso serviço ali para ele poder fazer esse armazenamento, estou colocando ele fora, para poder dar ênfase a isso que está acontecendo, e depois ele faz ali o router para o barra login.

**[03:13]** Então, removo tudo do local storage e removo tudo dos cookies também. Deixa eu ver se estou rodando tudo bonitinho aqui. Ótimo. Então, aqui eu continuo logado, excelente porque eu posso clicar na verdade no logout aqui. E eu esqueci de portar o meu serviço. Já que ele não está dando autocomplete, a gente pega e copia daqui. Pronto. Então, ele fez ali o logout, fez o redirecionamento. Vamos fazer o login novamente. Aí eu tenho os meus tokens aqui, tenho também o meu valor do local storage.

**[04:09]** Aí se eu clicar em logout sumiu ali, sumiu aqui também, deixa eu só verificar que está às vezes ele mostra o cookie ali porque está com tempo de vida, mas eu coloquei certinho então se eu tentar ir aqui para a barra protected porque ele está com tempo de vida, mas eu coloquei certinho. Então se eu tentar ir aqui para a barra Protected, ele vai para um logout ali e volta para o login. Vamos ver as chamadas que estão sendo feitas aqui.

**[04:55]** Ele está fazendo uma chamada usando o refresh token. Aqui seria interessante colocar uma restrição, apesar que do logout ele está fazendo a chamada. Ele não vai dar. Volto a completar. Logout, estou fazendo a chamada direto.

**[05:40]** Ele não deveria estar fazendo o refresh token, igual ele está fazendo aqui. Se eu clico aqui em logout, Aqui eu tenho meu serviço, só pode estar vindo daqui. Vamos fazer um teste aqui no source, router.ts, por enquanto não. Agora quando eu clicar em logout, vamos, aqui ele tem que entrar. E agora o name é login, ele tem que entrar aqui e fazer um next.

**[06:54]** Ele não deveria estar fazendo esse refresh. Aí quando clica ali, cliquei e ele está fazendo refresh. Então tem alguma coisa estranha aqui no logout. Estou fazendo a minha chamada. Ah, aqui né, eu não tinha visto. Se eu fizer assim ele vai fazer refresh. Então é eu que estava insistindo aqui no erro. Então agora eu faço o logout, beleza.

**[07:40]** Fiz aqui o logout, não tem mais... suspeitei que aquele fresh token estava aparecendo ali e aqui a gente termina o nosso arco. A gente vai falar ainda sobre as vantagens e desvantagens, mas a gente viu que para poder trabalhar com o cookie, gastou mais implementação, porque nós tivemos que mexer em ambos os lados. Tivemos que fazer algumas alterações do lado servidor.

---

← [Cookie http only - proteção das rotas e refresh token no front-end](../m06-jwt-em-clientes-frontend/f428-m06-a12-cookie-http-only-protecao-das-rotas-e-refresh.md) · [Vantagens e desvantagens ao usar cookies](../m06-jwt-em-clientes-frontend/f428-m06-a14-vantagens-e-desvantagens-ao-usar-cookies.md) →
