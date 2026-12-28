---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Cache"
aula: 9
titulo: "Entendendo na prática os caches e as revalidações condicionais"
duracao: "07:38"
status: transcrita
conteudo_id: 14869
video_id: "32696d78-5fa4-4669-ba0c-9eddf305766e"
temas: []
---

# Entendendo na prática os caches e as revalidações condicionais

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Cache](f406-m08-cache.md)

← [Conditional cache - Etag](../m08-cache/f406-m08-a08-conditional-cache-etag.md) · [No-cache e No-store](../m08-cache/f406-m08-a10-no-cache-e-no-store.md) →

## Transcrição

**[00:00]** E aí, talvez, beleza? Continuamos a saga aqui no nosso curso de REST. Agora, nós podemos fazer aqui um teste muito bacana em relação a essa questão de cache, envolvendo também os caches condicionais, né? Nós vimos ali aqueles dois do Last Modified e do eTag. Nós vamos ver que agora a comunicação, ela é bem mais complexa do que a gente imagina. A gente vai começar fazendo um teste aqui utilizando a API zeradinha. A primeira coisa que eu vou fazer aqui nela é criar duas categorias. Vou criar três porque eu acho que eu já tinha feito o nginx ter um cache lá com duas. Ou eu vou criar mais. Ele vai gerando ali a e-tag. o Nginx tem um cache lá com duas. Ou eu vou criar mais.

**[00:47]** Ele vai gerando ali a a e-tag, né? Beleza. Então, eu tenho um browser e ele até tem a versão stale ali, obsoleta. Ele vai fazer a chamada, porque já venceu. Também tem um outro browser que também tem a versão stale, ele vai acabar fazendo a chamada também. Então nós vamos fazer quatro chamadas, duas em cada um, é o primeiro teste, e nós vamos ver quantas chamadas bateram no NGINX, quantas chamadas bateram na nossa API, bateram na nossa API. Lembrando que a nossa API tem aqueles logs, né? Então, a gente sabe aqui a parte do post, o que vai acontecer. Eu tenho sempre a request e a response. Inclusive, eu tenho que depois tirar essa barra aqui. Lembrar de tirar essa barra. Vamos lá. Então, vamos fazer aqui uma chamada, outra chamada. Depois, uma chamada, outra chamada, depois uma chamada, outra chamada. Então temos as nossas quatro chamadas. Voltando para o primeiro browser ele vai fazer a primeira chamada, ele saiu, demorou 60 milissegundos para poder pegar o resultado, depois ele pegou o próprio cache local. O outro browser vai ter o mesmo comportamento.

**[02:06]** Ele saiu, pegou os dados, demorou inclusive até mais menos, né? E guardou ali em cache. Vamos ver quantas chamadas a nossa API recebeu. Estava até marcadinho, ela recebeu apenas uma chamada. Uma só, para poder pegar essas informações. Quantas chamadas o Nginx recebeu? O Nginx recebeu duas chamadas, está aqui e essa aqui. O que aconteceu? O Nginx pegou a primeira chamada vai ter ali os dados bonitinhos, devolveu lá para o browser, aí depois fez a outra lá, já estava em cache local.

**[03:02]** o outro browser fez a chamada, mas aí o Nginx já tinha guardado isso em cache. E o cache dura 20 segundos. Então, o próprio Nginx já devolveu o que está em cache. E, pessoal, pegando o caso do Nginx, isso é muito rápido, tá? Isso é muito rápido. A gente vê exatamente a diferença de tempo, né, que demorou aqui apenas 3 milissegundos, enquanto no outro demorou aqui apenas 3 milissegundos, enquanto no outro demorou 60, 20 vezes mais rápido. Então, nós já tivemos aqui essa dinâmica de como as coisas são feitas. Tem um monte de servidores, você pode ter uma infraestrutura complexa, e é muito mais rápido esses servidores retornarem a resposta do que a sua aplicação retornar a resposta, tá? É muito mais rápido e, assim, o Nginx, você vai precisar aí, em termos de memória, uns 10 megas pra ele poder rodar. Coisa absurda, ele consegue servir milhares de requests, né? Então, por isso que ter uma estrutura desse tipo é importante. Agora, vamos fazer outro teste.

**[04:08]** Eu vou fazer mais uma chamada. Já passou 20 segundos. O nosso dado já está stale, já está obsoleto. Então vamos ver o que aconteceu. Agora ele fez a chamada. Nós pegamos aqui os dados e aí o que vai acontecer agora? Nós temos um 304 sendo retornado aqui pelo Nginx e vamos ver se a nossa API fez alguma coisa ela está retornando 304 também. É porque o meu dado está obsoleto, vai me forçar a fazer uma chamada, ela vai bater lá no Node e o Node vai falar que ela não modificou. Então o Node não retornou nada, o que faz com que também o Nginx replique o 304 para o browser e o browser apenas pega isso. Então, fazendo aqui a chamada novamente e fazendo aqui novamente, o que vai começar a acontecer também?

**[05:14]** Além de a gente revalidar no próprio node, nós podemos validar esse e-tag direto no Nginx, por exemplo. Aqui nós temos as duas chamadas que foram feitas, né? Vamos pegar aqui novamente e fazer rapidamente aqui. Um. Dois. Certo? 1, 2, certo? Então, está vendo que aqui eu só tenho 3 chamadas, apesar de eu ter feito 4 no total? Exatamente porque a última que o Google Chrome fez, o Nginx viu que estava válido, porque a partir que eu tenho um cache local, da informação, no caso aqui do Chrome, na hora que ele faz o envio, ele vai fazer o envio do if non-met, para poder fazer a comparação da e-tag.

**[06:20]** Então, o próprio Nginx também faz essa comparação evitando que a nossa API seja acessada. Então, ver como que é complexo, mas como que isso muda totalmente a cara de atender essas solicitações. Isso aqui também é pilar do REST, pilar da web como um todo. Então, espero que isso tenha ficado claro. A partir que eu tenha uma versão desse cache e o meu intermediário ainda está com uma versão válida, ele até pode às vezes querer revalidar lá no node, mas enquanto ele está com a versão válida ali, ele só retorna se o eTag ou o lastModified continua igual.

**[07:08]** Agora, quando está obsoleto, também nós podemos ter um comportamento que ele continua ainda retornando a versão obsoleta, enquanto ele está revalidando também. Aí, isso eu não vou passar aqui no curso, mas dê uma olhadinha no stale while revalidate, tá? Também. Que, assim, a gente tem outras decisões mais complexas em volta disso. Show de bola, pessoal. Então vamos seguir nossa saga. É isso aí. E até a próxima.

---

← [Conditional cache - Etag](../m08-cache/f406-m08-a08-conditional-cache-etag.md) · [No-cache e No-store](../m08-cache/f406-m08-a10-no-cache-e-no-store.md) →
