---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Fundamentos da arquitetura de software"
modulo: "Resiliência"
aula: 3
titulo: "Health check"
duracao: "06:18"
status: transcrita
conteudo_id: 7489
video_id: "87ff5652-e778-4f87-938b-40b8000ea0aa"
temas: []
---

# Health check

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Fundamentos da arquitetura de software](../f315-fundamentos-da-arquitetura-de-software.md) › [Resiliência](f315-m05-resiliencia.md)

← [Proteger e ser protegido](../m05-resiliencia/f315-m05-a02-proteger-e-ser-protegido.md) · [Rate limit](../m05-resiliencia/f315-m05-a04-rate-limit.md) →

## Transcrição revisada pela plataforma

Bom pessoal, no vídeo anterior falamos um pouco sobre proteger e ser protegido, certo? Como é que você pode simplesmente conseguir verificar se vai falar: “não manda requisição porque está complicado”?

Uma das formas de ter esse tipo de resposta é trabalhar com algo chamado de health check, que significa checagem de saúde, ou seja, você vai verificar a saúde da sua aplicação. Esse termo, acredito que é bem conhecido, presumo que você já ouviu falar ou já trabalha com regras de health check, mas mesmo assim é importante vermos aqui. Logo, o que acontece? Sem sinais vitais não é possível saber sobre a saúde de um sistema, portanto, se eu estou falando sobre proteger e ser protegido, para saber se eu posso mandar mais requisição ou se posso aceitar mais requisições, eu preciso saber como está minha saúde, pois, sem os meus sinais vitais não consigo fazer isso. Então, eu preciso de algum mecanismo que, de tempos em tempos, faça uma checagem e fale: “olha você não está bem, essa requisição que deveria responder em 500 milissegundos está demorando 5 segundos. Olha, você não está mais conseguindo acessar o banco de dados”. Assim, baseado nesse health check, eu posso falar se esse sistema está saudável o suficiente para receber a requisição. E uma vez que eu falo que ele não está saudável, eu, de alguma forma, terei que ter alguma estratégia e fazer algo diferente, por exemplo, ela não está saudável, retorna ao erro 500. Todo mundo que bater aqui, não vai perder tempo, já vai receber um 500 na tela, tendo que pensar em alguma forma criativa para lidar com esse erro. O ponto é que eu não posso deixar alguém chutar cachorro morto, essa é a verdade.

Um sistema que não está saudável possui uma chance de se recuperar caso o tráfego pare de ser direcionado a ele temporariamente. O que pode ter acontecido? Vamos imaginar o seguinte: eu tenho um sistema que teve um tráfego muito grande e em um desses tráfegos o que aconteceu? Na hora em que foi fazer uma consulta no banco de dados ele não estava muito legal, demorou muito para retornar essa consulta, as requisições acabaram travando, começou a encavalar um monte de requisições e então ele não conseguia mais lidar com todas elas. Então foi ficando lento, até que chegou um momento que já estava dando timeout, e ia chegando mais requisições, ele não conseguia mais lidar com isso. Agora vamos imaginar o seguinte: se quando ele tivesse começado a ficar muito lento e os outros sistemas parassem de mandar requisição, o que ia acontecer? Ele ia pegar todas aquelas requisições travadas, em algumas, provavelmente, poderia dar timeout e em outras, aos poucos, poderia começar a processar até ficar 100% de novo. E quando ficar 100% de novo, o que acontece? Ele deixa os outros começarem a mandar as requisições. Portanto, quando se tem os dados dos sinais vitais, você consegue verificar se aquele sistema está saudável ou não, se ele não estiver saudável, você consegue criar alguma estratégia para não mandar mais requisições. Depois vamos falar em uma dessas estratégias, mas o grande ponto é que você sabe que há a possibilidade, dependendo do sistema, que ele consiga se recuperar. Normalmente nós chamamos isso de self healing, ou seja, auto cura, vamos dizer assim. 

Portanto, precisamos ter um health check de qualidade. Muita gente, por padrão, trabalha com health check da seguinte forma: colocando um barra health e a cada 10 segundos manda um ping, acessa aquela URL e se aquela URL retornar, ele parte do princípio que o software está retornando com qualidade. O problema é que há uma diferença muito grande em eu acessar uma URL que retorna só um HTML, de eu retornar a uma URL que, eventualmente, pega a média do tempo das últimas requisições e faz uma consulta no banco. Então, toda vez que criar uma URL para verificar a saúde do seu sistema, essa saúde não pode ser medida apenas por um arquivo HTML, se tiver um Nginx na frente ele sempre vai retornar, é muito difícil um Nginx cair de forma geral. E o que acontece? O que você vai fazer? Criar de uma forma estratégica quais são os dados que, se acessados, eu vou retornar um 200, mas que ele consultou o banco, verificou isso, verificou aquilo e que realmente aquilo representa que o meu sistema esteja saudável. Esse é um ponto importante quando nós estamos falando de health check.

No próximo vídeo falaremos sobre rate limit.

## Transcrição

**[00:00]** Bom, pessoal, no nosso vídeo anterior a gente falou um pouco sobre proteger e ser protegido, certo? Como que é uma forma que você pode simplesmente conseguir verificar se você vai falar assim ó, meu amigo, nem manda requisição porque a coisa aqui tá feia. Uma das formas de você ter esse tipo de resposta é trabalhar com algo que é chamado de health check, tá? Ou seja, checagem de saúde, tá? Ou seja, você vai verificar a saúde da sua aplicação. Esse termo, eu acredito que ele é bem conhecido, eu acredito que eventualmente você já ouviu falar ou já trabalha aí com regras de health check, mas é importante a gente ver aqui, tá?

**[00:47]** Então o que que acontece? Sem sinais vitais não é possível saber a saúde de um sistema. Então, se eu tô falando pra vocês de proteger e ser protegido, né? Saber se eu tenho, se eu posso mandar mais requisição ou saber se eu posso aceitar mais requisições, eu preciso saber como que tá a minha saúde, legal? E sem os meus sinais vitais eu não consigo saber essa minha saúde. Então eu preciso de algum mecanismo que de tempos em tempos faça uma checagem e fale, olha, Wesley, você não tá bem, cara. Você, essa requisição que você deveria responder em 500 milissegundos, você tá demorando 5 segundos.

**[01:35]** Olha, você nem tá mais conseguindo acessar o banco de dados. Então, baseado nesse health check, eu posso falar se esse sistema tá saudável o suficiente pra receber requisição. E uma vez que eu falo que ele não está saudável, eu de alguma forma, eu vou ter que ter alguma estratégia de fazer algo diferente. Por exemplo, não tá saudável, retorna erro 500. Todo mundo que bater aqui nem vai perder tempo. Já vai receber um 500 na tela na hora e daí vai ter que pensar de alguma forma criativa pra lidar com aquele erro 500. O ponto é que eu não posso deixar alguém chutar cachorro morto. Essa que é a verdade. Legal? Então, o que acontece? Um sistema que não tá saudável, ele possui uma chance de se recuperar caso o tráfego pare de ser direcionado a ele temporariamente.

**[02:33]** O que pode ter acontecido, galera? Vou imaginar o seguinte. Eu tenho um sistema que teve um tráfego muito grande. E um desses tráfegos, o que aconteceu? Na hora que ele foi fazer uma consulta no banco de dados, o banco de dados não estava muito legal, demorou muito pra retornar essa consulta, ele acabou travando muitas requisições e daí começou a encavalar um monte de requisição e daí ele não conseguia mais lidar com todas essas requisições. Ele foi ficando lento, foi ficando lento, até que chegou um momento que ele já estava dando time out e ia chegando mais requisição e ele não conseguia mais lidar com isso. Agora, vou imaginar o seguinte. E se quando esse cara tivesse começado a ficar muito lento dessa forma, os outros sistemas parassem de mandar requisição pra ele?

**[03:23]** O que ia acontecer? Ele ia pegar todas aquelas requisições travadas, em algumas provavelmente ele poderia dar time out e em outras, aos poucos, ele poderia começar a processar. Até ele ficar 100% de novo. E aí, quando ele ficar 100% de novo, o que acontece? Ele deixa os outros começarem a mandar requisição. Então, o que acontece? Quando você tem os dados do sinal vital, você consegue verificar se aquele sistema está saudável ou não, se ele não estiver saudável, você consegue criar alguma estratégia pra não mandar mais requisição pra ele, depois a gente vai falar em uma dessas estratégias, mas o grande ponto é que você sabe que há a possibilidade de, dependendo do sistema, esse camarada conseguir se recuperar.

**[04:16]** Isso aí, normalmente, a gente chama de self-healing, ou seja, cura, autocura, vamos dizer assim. Então, o que acontece? A gente precisa ter um health check de qualidade. Como assim, Wesley? Muita gente, por padrão, trabalha com health check da seguinte forma. O cara coloca um barra health e a cada 10 segundos manda um ping, acessa aquela URL e se aquela URL retornar, ele parte do princípio que o software está retornando com qualidade. O problema é que há uma diferença muito grande de eu acessar uma URL que retorna só um HTML, de eu retornar uma URL que eventualmente pega a média do tempo das últimas requisições, faz uma consulta no banco.

**[05:18]** Então, o que acontece, galera? Toda vez que você criar uma URL pra verificar a saúde do seu sistema, essa saúde não pode ser medida apenas por um arquivo HTML. Se tiver um index na frente, ele sempre vai retornar. É muito difícil um index cair, de forma geral. Então, o que acontece, o que você vai fazer? Criar, de uma forma estratégica, quais são os dados que, se acessados, eu vou retornar ali um 200, mas que ele consultou o banco, ele verificou isso, ele verificou aquilo, e que realmente aquilo representa que o meu sistema esteja saudável. Então, esse aí é um ponto importante quando nós estamos falando aí de Health Check.

**[06:06]** Bacana? No próximo vídeo, a gente vai falar sobre esse cara importante também, que é o famoso de Rate Limiting. Legal? Então, vamos lá.

---

← [Proteger e ser protegido](../m05-resiliencia/f315-m05-a02-proteger-e-ser-protegido.md) · [Rate limit](../m05-resiliencia/f315-m05-a04-rate-limit.md) →
