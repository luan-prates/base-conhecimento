---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Videos"
aula: 16
titulo: "Criando api rest de videos"
duracao: "09:43"
status: transcrita
conteudo_id: 11697
video_id: "4c79d635-7d47-4591-8de0-e27c8fc07ae7"
temas: []
---

# Criando api rest de videos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Videos](f339-m17-videos.md)

← [Criando teste e2e da api rest de videos](../m17-videos/f339-m17-a15-criando-teste-e2e-da-api-rest-de-videos.md) · [Teste e2e do graphql de videos](../m17-videos/f339-m17-a17-teste-e2e-do-graphql-de-videos.md) →

## Transcrição

**[00:00]** então agora a gente vai criar a nossa API WERT, vamos lá, nossa API de vídeo então a gente tem que vir aqui e criar a nossa rota, começa por aqui, tanto faz rota de API posso copiar de qualquer uma ou outra aqui, eu tenho essa outra bem encaminhada tem um controller chamado Video API Controller aqui para listar, esse aqui para exibir um single registro aí já vamos criar esse controller, posso copiar de algum outro que já existe aqui, tanto faz assim aqui pegar aqui de... bem simples na realidade a API WERT que uma vez que a lógica está implementada, ela basicamente pega o use case que é a orquestra de tudo ali que tem que ser testado e devolver os dados dele aqui eu importo o nosso vídeo beleza, importado tudo bonitinho e agora a gente trabalha aqui nesse nosso controller, onde tiver aqui categorias a gente coloca vídeos, onde tiver categoria a gente coloca vídeo e... deixa eu ver se tem um outro...

**[01:32]** tecla... coloca vídeo beleza, aqui o vídeo ficou errado vídeo resource a gente ainda não criou, vamos criar esse vídeo resource aqui dentro de resources, poderia utilizar os comandos, mas aqui a gente já tem essa dinâmica pronta então fica mais fácil veja que eu não fiz alguns desenhos de código aqui vídeo resource, já vai parar de dar erro, veja que o nosso vídeo resource existe e aqui a gente retorna os dados no padrão que eu quero, então, deixa eu ver se eu pego alguma coisa para facilitar para a gente eu passo esses ints, esse creator até aqui eu passo assim e vamos ver o que nós retornos vou ver como é que dá o outro, aqui, mais um dis, beleza retorna o objeto, então faço um ints e a informação toque no create at, que é create at, beleza, e aqui eu faço o resource exatamente como eu quero retornar muito bom, está criado aqui, beleza, aqui no resource eu poderia retornar aquelas outras informações

**[03:15]** se tivesse também, por exemplo, pegar o nosso output video editor a gente tem essas outras informações aqui, eventualmente eu posso passar elas então aqui aqui eu só vou deixar assim, vou programar esse retorno perfeito bom, então a gente já criou o nosso resource de retorno, tudo certinho, e vamos fazer esse teste aqui então falhou ali, por que que falhou?

**[04:27]** está errada essa estrutura que recebeu para mim, então a gente pode usar um dump desse retorno só para ver o que está errado aqui e veja que é basicamente nessa estrutura que está errado aqui, só tem individualmente esse teste aqui o que lista todos os vídeos, olha, começa nele, beleza beleza, vamos ver o que a gente tem aqui obviamente podia pegar o postman, mas fazendo por teste fica mais fácil também faz o dump, podia fazer um dd também vou dar um dd aqui definido, published, então está definido esse valor de published que é justamente o nosso resource publish, publish, vou pegar o nosso editor de saída publish, está certo, tem aqui o publish por ora, deixa eu comentar aqui só para ver

**[06:07]** volta aqui o nosso teste, volta de novo se tem algum outro erro, para atender o final da estrutura relato dando erro lá no vídeo repositor nesse publish porque nem sempre esse publish vai existir o erro está aqui na realidade, a gente acabou de pegar um outro erro aqui no repositório mesmo tendo o teste individual para esse carinha aqui, ainda pegou um problema nunca foi aqui, porque aqui é basicamente o editor de saída então o editor de saída vai mandar alguma coisa, seja um true ou falso já no formato que eu preciso, então o grande ponto está aqui deixa eu ver aqui nossos dados publish, olha só, aqui não tem o publish então o que a gente pode fazer?

**[07:17]** olhar aqui o nosso vídeo, esse publish publish, publish, ele é um valor default falso então eu vou fazer assim, quando não me passar esse publish, eu vou mostrar que é falso então posso até tirar esse cara aqui assim, se me passa esse cara deixa eu boar aqui então se tem esse cara, retorna ele, se não tiver, retorna um falso deixa eu ver se isso aqui vai dar certo vou colocar o nosso teste aqui publish de novo, vamos ver se agora tem algum exception ainda parece que está dando a mesma exception lá no nosso vídeo repositor mesmo utilizando um save que ainda deu isso está aqui de novo agora sim, já está retornando certinho maravilha, posso remover aqui o nosso dump mandei e agora está me dando um erro aqui no create at não encontrou o create at, deixa eu ver onde deu esse erro também no repositor retorna um create at não encontrou esse cara aqui porque aqui no nosso estrutural, a gente definiu no nosso resource retorna um create at, beleza

**[08:57]** esse mesmo erro que deu aqui, vai dar aqui embaixo também porque no resource a gente pode organizar esse retorno, e assim tem que ser o primeiro aqui, vamos utilizar o single video aqui não é name, aqui é title vai ser o mesmo, passou, maravilha vamos rodar todos os testes aqui tudo bonitinho, e voilá, passou tudo certinho com isso agora a gente tem o nosso endpoint funcionando, ou seja, nossa API REST, você pode testar ela no postman, tem esse Thunderclient que também é muito bom para testar mas enfim, nosso teste é garantir o funcionamento desse carinha aqui esse é o nosso endpoint, nossa API REST de vídeos

---

← [Criando teste e2e da api rest de videos](../m17-videos/f339-m17-a15-criando-teste-e2e-da-api-rest-de-videos.md) · [Teste e2e do graphql de videos](../m17-videos/f339-m17-a17-teste-e2e-do-graphql-de-videos.md) →
