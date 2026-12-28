---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Videos"
aula: 14
titulo: "Criando teste de integração de videos"
duracao: "09:41"
status: transcrita
conteudo_id: 11695
video_id: "2efa9801-8e00-4640-94f4-6840e3b9dc1c"
temas: []
---

# Criando teste de integração de videos

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Videos](f339-m17-videos.md)

← [Criando o repositório de video](../m17-videos/f339-m17-a13-criando-o-repositorio-de-video.md) · [Criando teste e2e da api rest de videos](../m17-videos/f339-m17-a15-criando-teste-e2e-da-api-rest-de-videos.md) →

## Transcrição

**[00:00]** Agora que o repositório já está criado, o que a gente pode fazer? Agora nós podemos já fazer o nosso teste de integração. Porque é aquele clássico exemplo, a gente tem aqui agora todas as partes funcionando de forma individual corretamente, e agora é o momento de realmente juntar. Então pensando em uma bicicleta, a gente testou a roda, testou outra roda, testou o guidon, testou o quadro, testou o banco, e agora é o momento de realmente conectar todas as peças e ver se realmente elas funcionam corretamente juntas. Então vamos trabalhar nessa feature aqui. Esse é um teste de integração, porque agora ele pode bater no Elasticsearch, ele pode não bater. A gente tem aqui dentro de feature, onde está o nosso teste de integração, onde ficam os testes de integração, testes feature, e aqui nós temos nosso core, e já tem alguns testes prontos.

**[00:47]** Então o que eu vou fazer? Eu vou pegar qualquer um aqui, de categoria que é mais simples, e a gente vai ir trabalhando esse cara. Duplica esse cara, eu nomeio aqui pra vídeo, beleza, e dentro de vídeo temos application, use case. Então a gente vai testar os use case. Poderia testar outra coisa? Poderia, mas o use case em si, ele já vai dar uma perspectiva bem legal para os nossos testes. Por quê? Porque o use case ele bate em todas as camadas, que ele comunica com a infram diretamente através de inversão de dependência, ele também já comunica com o nosso domínio, porque o use case é basicamente o orquestro do domínio, esse é o grande ponto dele. É isso, então testando esse cara aqui, a gente vai ter uma boa base de testes aí.

**[01:37]** Vamos renombrar esses arquivos, get video use case, and find videos, aí já tem aquela questão da inversão de dependência, a gente já tem que resolver aqui, então onde está a nossa inversão de dependência? Ela está dentro do nosso app, serviço provider, como esse projeto aqui é bem simples, a gente acabou fazendo a inversão de dependência todos nesse próprio provider aqui, mas obviamente podia criar um provider específico só para fazer isso, sem problema algum. Todos a gente fez aqui com singleton, vou duplicar aqui, vou fazer um novo find, então aqui eu vou pegar a nossa interface de vídeo, repositor interface, e eu vou jogar esse cara aqui para dentro, ou seja, eu vou utilizar o nosso vídeo repositor, pronto, vai de feita.

**[02:32]** Esse portão certinho aqui, tudo ok, maravilha, e vamos trabalhar aqui então. Vamos começar aqui pelo nosso get video, que é mais simples, mais fácil até mesmo testar por ele. Primeira coisa que a gente faz, como padrão, vou encontrar aqui onde tem categoria, a gente coloca vídeo, lembrando que eu estou separando ele porque é meu case, onde tiver categoria a gente coloca vídeo, onde tiver categorias, não tem, então em paz, e vamos lá. Então o primeiro caso aqui, a gente está verificando quando não tem dados, ele vai instalar a nossa exception.

**[03:21]** Beleza, então vamos testar esse primeiro caso aqui, ver se vai funcionar, a gente coloca nosso stub, a gente já tem essa classe aqui do stub, ela é assert stub, facilita bastante para a gente. Vamos pular o ctrl j aqui, o primeiro caso passou, beleza, está instalando a exception quando não encontra um registro, por exemplo, eu estou tentando recuperar uma categoria que não existe, ele está instalando a exception para mim, que é essa daqui, get videos e case. Beleza? Então vamos pegar aqui o nosso dump de vídeos, esse, vou pegar aqui um ID válido, vou pegar esse último aqui mesmo, pode ser qualquer um, tanto faz.

**[04:08]** Vamos trabalhar com este ID, eu quero que ele retorne aqui os dados, a gente tem isso lá naquilo outro que a gente fez, vamos pegar aquele outro teste lá, que a gente tem esse aqui, retorna aqui, que fica mais fácil, e dentro de nosso unit test, tem muitos testes aqui, dentro de core, dentro de vídeo, infra, tem esse aqui, eu copiei aqui, esse after, fica mais fácil para a gente, eu copiei aqui, faço um replace, beleza, mais fácil, beleza, e agora aqui a gente faz o match das operações, dos resultados, tudo padrão, bem simples mesmo, agora é só verificar que ele realmente está retornando aquilo que a gente espera, para verificar se nenhuma camada violou esses dados que está retornando, já está no nosso video titles, description, PCdesk, e aqui a gente pode validar as outras operações também, até esse teste aqui, a gente tem que, esse match aqui, que eu chamo de response, que é o response do use case, beleza, deixa eu ver se aqui passa, não passou, esse waiting aqui eu não importei ele, na realidade, aqui já é o response do use case, se eu olhar

**[05:48]** o nosso use case, ele me retorna um output, vídeo DTO, esse cara aqui, e ele retorna isso como string, certo, então o que ele me retorna? ele me retorna esse waiting, retorna o próprio valor, e é isso que eu espero, o meu waiting aqui, pode até ser um string, mas aqui eu posso fazer um toB mesmo, e verificar se o valor que está retornando é, no caso por exemplo, um L, bem importante esse teste aqui, fiz, passou, então esse cara aqui funcionou certinho, maravilha, então agora vamos para o nosso outro caso de uso aqui, que é esse daqui, aqui em categoria em si, a gente acabou fazendo aqui, criando uma classe anônima para criar o nosso stub, sem ter utilizado aquela stub lá, o que eu vou fazer? vou pegar de outro módulo, esse aqui, do nosso findgenres, vai ficar até mais enxugo, tá vendo? vou pegar aqui, findgenres, e aqui onde tem o nosso findvideos, dá um replace, e a gente trabalha com esse cara aqui, e aqui a gente faz agora o nosso replace, onde tiver general, ctrl H, e coloca vídeo, onde tiver general, não tem, beleza, vamos ver aqui, temos o

**[07:39]** nosso stub, certinho, aí o nosso response, esses dados aqui, vem do elástico search, esse elástico dele, a gente tem que trabalhar nesse carinha aqui, porque ele é bem complexo, tem bastante coisas, é simplesmente verificar os itens, o total de retorno, enfim, agora a gente tem que trabalhar nesse cara aqui, esse provedor de dados, esse dataset, um dataset que vai ser bem complexo, beleza, então vamos trabalhar nesse cara aqui, então no primeiro caso, ele retorna um item, vou copiar aqui os valores, aqui eu espero que retorne um item, estou passando aqui um item para ele retornar, essa id aqui, eu posso pegar aqui, vou colocar uma id ali em cima, utilizar aqui, reutilizaria, enfim, beleza, tem esse caso que retorna um item, tem esse outro que retorna dois itens, posso pegar a mesma id, não tem problema, mas eu vou mudar aqui a id, se eu pegar a id de algum outro, vou pegar esse id do de cima, por exemplo, é importante ter uma id válida, senão vai estar um exception, no segundo caso aqui, eu passo essa outra id, videotitle2, 2025, beleza, então a gente

**[09:20]** tem basicamente três testes, um que retorna nada, um que retorna um registro e um que retorna dois registros, hora da verdade, então roda aqui e passou, e agora o que a gente pode fazer? Roda todos os testes e vamos ver se continua passando, para ver se o nosso teste de integração funciona certinho, e funcionou, é isso aí, e bora continuar.

---

← [Criando o repositório de video](../m17-videos/f339-m17-a13-criando-o-repositorio-de-video.md) · [Criando teste e2e da api rest de videos](../m17-videos/f339-m17-a15-criando-teste-e2e-da-api-rest-de-videos.md) →
