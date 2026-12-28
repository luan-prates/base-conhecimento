---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Docker na prática"
modulo: "Compose"
aula: 5
titulo: "Trabalhando com healthcheck"
duracao: "05:20"
status: transcrita
conteudo_id: 14648
video_id: "478e98b1-db2e-485a-a8b8-3bc265d6f6c7"
temas: []
---

# Trabalhando com healthcheck

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Docker na prática](../f402-docker-na-pratica.md) › [Compose](f402-m09-compose.md)

← [Dependências e builds específicos](../m09-compose/f402-m09-a04-dependencias-e-builds-especificos.md) · [Trabalhando com volumes](../m09-compose/f402-m09-a06-trabalhando-com-volumes.md) →

## Transcrição revisada pela plataforma

No vídeo anterior a gente estava falando sobre dependência entre containers e chegou um problema básico: a gente queria que a aplicação Node dependesse do Mongo, mas que o Mongo estivesse saudável. A grande sacada aqui é como eu vejo que ele está saudável, porque se eu fizer isso, consigo garantir que essas dependências tão funcionando.

A gente tem todo o esquema de health check quando trabalha com Docker – inclusive, na imagem Docker a gente já falou sobre isso. Mas o Docker Compose consegue trazer isso para a gente de uma forma bem simples, e eu vou mostrar para vocês. Basicamente, a ideia é a mesma: você roda um comando que retorna um erro ou indica que está tudo ok. Se ele retornar um erro, é porque o serviço não está saudável e a gente não vai conseguir subir a aplicação. Parâmetros de retry, intervalo, esse tipo de coisa acabam ficando exatamente iguais.

Então, vou colocar aqui healthcheck e, nessa parte, a gente tem os principais pontos importantes. O healthcheck vai rodar e, na parte de test, é exatamente onde a gente coloca o comando que quer executar. O interval é o período em que ele vai fazer isso, o retries é a quantidade de tentativas que ele vai fazer, o start period é o tempo que ele dá para começar a rodar essas checagens, e também tem o timeout – que pode demorar, por exemplo, 5 segundos para retornar.

Agora, vamos colocar aqui exit 0 e subir o container de novo. Vou dar um docker-compose up -d; ele vai subir e, na realidade, a gente está esperando o nosso querido Mongo subir e percebendo que ele está saudável. E por que ele está saudável? Porque o nosso healthcheck retorna uma saída com zero. Se eu colocar saída 1 e subir de novo esse container, ele vai parar a primeira minha Node App, para depois subir o Mongo, e, quando o Mongo subir, basicamente a aplicação vai ficar saudável.

Vamos aguardar um pouquinho. Observe que, já adianto o que vai acontecer: o nosso Mongo não vai subir porque o health check não vai passar. Toda vez que a gente retorna um erro 1, basicamente é para dizer que tem um erro acontecendo – é bem padrão isso em relação aos outputs. Então, ele está indicando que o Mongo tem um problema de unhealthy, ou seja, não está saudável como deveria.

Nesse caso, o que acontece é que a gente precisa passar um comando pro Mongo, e nesse comando ele faz a verificação. O Mongo tem um comando básico, que é um comando de admin – ele dá um ping no Mongo. Vamos ver se o meu copilot preenche aqui; se não preencher, a gente faz na mão. Mas é basicamente "cmd mongo" esse comando, porque tem esse aspas aqui antes. Basicamente, esse é o comando: não é "db stats", é "db.admin", aqui, "db.adminCommand (‘ping’)". Agora, tem uma pegadinha: o Mongo mudou essa chamada para "Mongo SH" também, senão você vai ter problemas no meio da história.

Então, vamos ver se ele sobe agora com esse comando do Mongo. Vamos aguardar uns segundos… agora observamos que o meu MongoDB está healthy. Assim, a gente pode colocar healthcheck em qualquer coisa, e a parte mais bacana é que você pode personalizar e definir qual é o parâmetro que indica se algo está funcionando ou não. No Mongo, isso acontece exatamente dessa forma.

Então, agora a gente aprendeu a trabalhar com HealthCheck utilizando o Docker Compose. No próximo vídeo, tem bastante coisa para ver ainda. Vamos nessa!

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente estava falando sobre dependência entre containers e a gente chegou num probleminha bem básico, né? Nós queríamos que a nossa aplicação Node dependesse do Mongo, mas que o Mongo estivesse saudável. E a grande sacada aqui é como que eu vejo que realmente ele tá saudável. Porque se eu fizer isso, aí eu consigo garantir, né, que essas minhas dependências, elas estão funcionando. Bom, nós temos todo o esquema de health check, né, quando a gente tá trabalhando com o Docker, inclusive na imagem Docker, a gente já falou sobre isso.

**[00:47]** Mas o Docker Compose, ele consegue trazer isso aqui também para a gente de uma forma bem simples, e eu vou mostrar aqui para vocês, tá? Basicamente, a ideia é a mesma. Você vai poder rodar um comando, e esse comando, ele vai poder retornar um erro, ou para ver se está tudo ok. Se ele retornar um erro, ou para ver se está tudo ok. Se ele retornar um erro é porque ele não está saudável, caso ele retorne o erro, ele não vai estar, e daí a gente não vai conseguir subir a nossa aplicação. Mas parâmetros de retry, intervalo, esse tipo de coisa, acabam ficando exatamente igual. Então eu vou colocar aqui health check, e aqui nós temos os principais pontos aqui importantes, tá? Então, o health check ele vai rodar, e essa parte aqui, test, é exatamente onde a gente coloca o comando que nós queremos trabalhar.

**[01:37]** O interval é o período que ele vai fazer isso, o retries é a quantidade de tentativas que ele vai trabalhar, o start period é o tempo, né, que ele dá pra começar a rodar essas checagens e também nós temos o outro camarada que é o timeout provavelmente, né, que a gente fala que, olha, pode demorar 5 segundos pra retornar aqui pra mim. Agora, vamos colocar aqui ext0 e vamos subir o nosso container aqui novamente. Então, vou dar um docker com o posap-d. Ele vai subir e aqui estamos esperando, na realidade, o nosso querido Mongo subir e perceba que ele está saudável aqui para mim.

**[02:23]** E o porquê que ele está saudável? Porque o nosso real check, ele fala aqui, ó, saída com zero, tá? Se eu colocar saída 1, vamos subir de novo esse cara, né? Ele vai parar a primeira minha Node App. Para daí ele subir o Mongo né, e depois que ele subir o Mongo basicamente a gente vai ter ali a aplicação saudável, né então vamos lá, vamos aguardar um pouquinho aqui pra gente se você perceber ó, né, eu já vou te adiantar o que que vai acontecer o nosso Mongo não vai subir porque o health check não vai passar Se você perceber, eu já vou te adiantar o que vai acontecer. O nosso Mongo não vai subir porque o health check não vai passar. Toda vez que a gente retorna um erro 1 ali, basicamente, é para dizer que tem um erro acontecendo.

**[03:17]** Então, é bem standard isso em relação a outputs. Então, ele está falando que o Mongo tem um problema de unhealthy. Ele não está saudável da forma como ele deveria estar. Então, aqui nesse caso, o que acontece? A gente precisa passar um comando aqui para o Mongo e nesse comando ele faz essa verificação. O Mongo tem um comando básico, tá? Que é um comando de admin, que ele dá um ping basicamente no Mongo. Vamos ver se o meu copilot ele preenche aqui, se ele não preencher a gente faz nele na mão tá, mas é basicamente cmd mongo esse cara aqui ah, porque tem esse aspas aqui pra gente antes ah, basicamente esse é o comando, não é db stats é db.admin aqui ó, db admin command ping, legal?

**[04:19]** agora tem uma pegadinha, tá? o Mongo ele mudou essa chamada é Mongo SH também, tá? senão você vai ter problemas aí no meio dessa história. Então vamos ver se esse cara sobe agora com esse comando aqui nosso do Mongo, tá? Então vamos lá. Vamos aguardar uns segundinhos e agora, ó, se você perceber, o meu MongoDB ele tá healthy. Então, se você perceber, né, nós podemos botar health check em qualquer coisa, né, e a parte mais bacana disso é que você realmente pode personalizar e dizer, né, o que está, né, qual que é o meu parâmetro, vamos dizer assim, pra saber se alguma coisa tá funcionando ou não. No Mongo, isso aí acontece exatamente dessa forma.

**[05:08]** Fechou? Então, agora, a gente aprendeu a trabalhar aqui com Health Check utilizando o Docker Compose. Então, próximo vídeo, a gente tem bastante coisa para ver ainda. Vamos nessa.

---

← [Dependências e builds específicos](../m09-compose/f402-m09-a04-dependencias-e-builds-especificos.md) · [Trabalhando com volumes](../m09-compose/f402-m09-a06-trabalhando-com-volumes.md) →
