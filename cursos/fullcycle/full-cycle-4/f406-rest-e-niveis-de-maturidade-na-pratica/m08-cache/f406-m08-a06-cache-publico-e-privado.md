---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Cache"
aula: 6
titulo: "Cache público e privado"
duracao: "10:41"
status: transcrita
conteudo_id: 14866
video_id: "984ce81c-9e23-431f-b1b1-374d972f1c5f"
temas: []
---

# Cache público e privado

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Cache](f406-m08-cache.md)

← [Criando configuração do Nginx como proxy reverso e proxy cache](../m08-cache/f406-m08-a05-criando-configuracao-do-nginx-como-proxy-reverso.md) · [Conditional cache - Last Modified](../m08-cache/f406-m08-a07-conditional-cache-last-modified.md) →

## Transcrição

**[00:00]** Pau das Beleza, continua nossa saga aqui no nosso curso de REST. Agora nós vamos começar a trabalhar com as diretivas ali do Cache Control e as duas mais básicas, Foro, Max, Age, que definem ali o tempo que o cache tem que ficar armazenado, que nós já vimos. É a questão se o cache tem que ser privado ou público. Mas a gente tem que tomar cuidado ao usar esses dois, porque eles mudam a forma como vai ser armazenado, tanto nos servidores intermediários, se for um servidor ela já dá um panorama, claro que aqui ela não vai explicar muitas coisas, mas serve como referência muitas vezes pra lembrar como que funcionam algumas coisas, então ela dá um panorama geral do cache control e eu acho que essa tabela aqui que é muito legal porque ela define quais diretivas podem ser passadas numa requisição, que você pode passar o Cache Control também numa request, a gente vai ver isso durante o capítulo, e também o que pode ser passado na resposta com o Cache Control também.

**[01:17]** Então nós vamos ver esses dois camaradinhas aqui que eles são usados exclusivamente na resposta. aqui que eles são usados exclusivamente na resposta, tá? Beleza. Vamos fazer aqui agora uma chamada, vou aproveitar aquele browse que a gente tá usando aí durante as nossas chamadas, ao invés de fazer a chamada de categorias para a porta 4000, ou melhor pra 3000, vou fazer pra 4000, né? Beleza. Então, eu tenho aqui a minha categoria. Essa resposta veio lá do Nginx. Inclusive aqui o server... Na verdade, o server vai continuar sendo... Ele vai continuar mostrando a QuarkXPress, mas o Nginx, 1.19.10.

**[02:04]** E aí, se eu fizer as chamadas em sequência, a gente vai ver que tem o mesmo comportamento. Então, o que a gente fez com o Nginx ali não mudou nada em relação ao que o browser vai fazer com a programação que está de criar um cache durante os 20 segundos. Mas, quando a gente define um cache control sem passar o private ou public, ela vai ser public. E isso tem a seguinte consequência em relação ao cache. Como eu não passei em nenhuma outra coisa ali também então quando o cache é público ele vai ser armazenado aqui no meu Nginx e também no browser lembra do que a gente fez na aula anterior aqui no Nginx conf, de determinar em qual lugar que ele armazenaria o cache, eu vou usar aqui o próprio docker desktop para poder mostrar isso mais facilmente, mas eu poderia entrar no container do nginx para poder, via os comandos do docker, que eu consigo pegar aqui ele, dar mais um zoom aqui, eu vou em files, que aí vai bem mais fácil, tem o var, cache, Nginx. E aqui eu tenho algumas pastas que já são padrões do próprio Nginx,

**[03:47]** mas essa 3 aqui, que foi a pasta que criou aquele cache ali da categoria. Então tem um cache aqui muito pequeno, né? Inclusive, nós temos um cache do tamanho de 1 giga, e que se ele ficar inativo por 60 minutos, ele vai ser descartado. Então nós vimos ali que há o cache sendo armazenado no Indynex, e também sendo armazenado no browser, mas vão ter situações que a gente não vai poder, nem se a gente querer, não vai poder armazenar esse cache ali, porque senão vai ser uma grande falha de segurança além de expor informações privadas. Um caso bem simples disso seria pegar as próprias informações do usuário.

**[04:37]** Então, o que eu vou fazer aqui? Eu já tenho uma rota, que eu vou chegar aqui em routes JWT alfa Antes porque a gente quisesse pegar as informações do próprio usuário Tá? Então Eu vou ter a partezinha do cores aqui Que a gente já sabe como é que funciona Aqui Eu vou importar com esse Cores Tá? E aqui eu tenho que importar com esse course, tá? E aqui eu tenho que importar aquela variávelzinha, então eu estou usando direto, não estou criando aqui uma variável. Isso aqui vai entrar depois. Mas vamos colocar aqui que eu vou, se eu encontrar o usuário, que obviamente eu vou sempre encontrar, vou nem colocar esse if, eu vou retornar essa resposta aqui, e aí o que eu poderia definir aqui, um res set cache control, aí eu vou colocar que ele é private e o max-age pode ser os próprios 20 segundos que a gente tá brincando com isso aqui para poder fazer as chamadas né tá então eu tenho aqui o cores nesse meio porque se eu não ativar em principalmente agora ele vai exigir o toque se eu não ativar isso aqui vai dar erro também, né? Tá, beleza.

**[06:05]** Vamos colocar primeiro esse endereço aqui, que aí fica fácil depois pra copiar. Então, na verdade tem que ser depois do token. Get me. me e depois sempre quando vocês quiserem copiar até eu mesmo aqui vai ser simples então passo aqui, show de bola vamos fazer acho que a chamada primeiro pra login o login tá funcionando e o me, tá aqui o cache control private né ok Chamada primeiro para login. O login está funcionando. E o ME. Está aqui o Cache Control Private. Ok.

**[06:56]** Então agora, eu já vou usar o token nesse login aqui. Eu já vou usar o token que ele me dá. Mas eu vou copiar essa chamada. Lá para o meu browser. deixa eu limpar tudo isso aqui, aí vou fazer um fat pro endereço, passando headers, deixa eu já fechar aqui pra não ficar difícil depois, aí eu tenho o authorization authorization que vai ser um bearer token então vamos pegar o token aqui pronto, né beleza aí vamos ver ele fez aqui o o options, né Principalmente agora porque tem uma requisição mais complexa E nós tivemos então o me sendo retornado E o cache control com private Então quando eu fizer várias chamadas em seguida Eu vou ter que fazer um call Então, quando eu fizer várias chamadas em seguida, ele está buscando do disco, né?

**[08:14]** Está buscando do disco. E quando eu olho para cá, para o cache, cuidado com as vezes usar o docker desktop para poder olhar isso, porque ele as vezes não atualiza, ele não faz aqui um reload das pastas, o mais aconselhável seria que a gente viesse aqui no terminal, fizesse um exec, nginx sh, fizesse um ls ali, em barra var cache nginx, a gente vai ver que só existe a pasta 3, então quando eu coloco private, cache nginx, a gente vai ver que só existe a pasta 3, né, então, quando eu coloco private, os servidores intermediários não vão fazer esse cache, a não ser que você faça um hack ali, hack não significa que é errado, né, faz alguma mudança, pra eles poderem fazer essa esse cache, às vezes é possível você fazer um cache, na verdade vou corrigir. Pode existir cenários que você faça esse cache privado ali, mas aí vai ter que fazer algumas configurações do servidor, você coloca criptografia, outras coisas assim.

**[09:18]** Inclusive o seu Nginx teria que saber como autenticar a aplicação. Aí já envolve um outro nível aqui, mas saiba que em cenários mais complexos isso é perfeitamente possível. Mas a questão é essa, nós temos esses dois modos. Público é justamente a situação ali de produtos, de categorias. Já as orders dos usuários, elas não poderiam ser cacheadas, ela tem que ser privada, uma order qualquer tem que ser privada. Então nós temos essas duas diferenças. Eu já quero deixar aqui uma configuração no course, que ela é importante, tá, que o browser pode começar a chiar depois ali.

**[10:14]** Nós temos esses headers aqui que estão sendo especificados, né, quais headers que podem ser passados, apesar que eu acho que no momento oportuno a gente pode fazer as configurações, mas acho que não precisa ser exatamente agora. A gente pode fazer isso aqui exatamente depois. Show de bola pessoal, é isso que eu queria mostrar para vocês, vamos seguir nossa saga, é isso aí e até a próxima.

---

← [Criando configuração do Nginx como proxy reverso e proxy cache](../m08-cache/f406-m08-a05-criando-configuracao-do-nginx-como-proxy-reverso.md) · [Conditional cache - Last Modified](../m08-cache/f406-m08-a07-conditional-cache-last-modified.md) →
