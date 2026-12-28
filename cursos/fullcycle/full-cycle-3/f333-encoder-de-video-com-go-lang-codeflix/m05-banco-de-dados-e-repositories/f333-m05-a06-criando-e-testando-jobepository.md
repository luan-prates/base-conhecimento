---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Encoder de Vídeo com Go Lang - Codeflix"
modulo: "Banco de dados e repositories"
aula: 6
titulo: "Criando e testando jobepository"
duracao: "13:23"
status: transcrita
conteudo_id: 6210
video_id: "003f700a-140b-45be-818f-8e35c069f8fa"
temas: []
---

# Criando e testando jobepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Encoder de Vídeo com Go Lang - Codeflix](../f333-encoder-de-video-com-go-lang-codeflix.md) › [Banco de dados e repositories](f333-m05-banco-de-dados-e-repositories.md)

← [Testando vídeo repository](../m05-banco-de-dados-e-repositories/f333-m05-a05-testando-video-repository.md) · [Introdução ao serviço de vídeo](../m06-servico-de-video/f333-m06-a01-introducao-ao-servico-de-video.md) →

## Transcrição

**[00:00]** Olá, tudo bem? Agora a gente vai fazer o mesmo que a gente fez no vídeo anterior, tá? Que é criar o repositório de job, criar e implementar os métodos e também executar os testes para garantir que esse processo de persistência fique para trás e a gente possa avançar nesse processo. Legal? Então agora aqui na parte de repositório, eu vou criar aqui um JobRepository aqui pra gente. E vai ser tudo muito similar ao que a gente já fez, tá? Basicamente, eu vou precisar aqui criar um type chamado job repository esse camarada vai ser uma interface essa interface vai receber um job que vai ser um job aqui legal e vai retornar pra gente um job ou um erro.

**[01:08]** Aí a gente vai ter que ter um find, que é um id de string, e um job e um erro, caso ele não consiga e no caso do job a gente precisa fazer um update então eu vou colocar aqui job a domain.job e aqui eu vou colocar job virgula error caso eu não consiga fazer um update, legal? Agora que a gente fez isso, a gente tem que criar a nossa struct, legal?

**[01:55]** Então vamos lá, vamos criar a nossa struct. Então eu vou colocar type jobRepositoryDB, que eu tenho a na struct, legal? E aqui na minha struct eu sei que eu tenho que ter o goRM porque eu vou precisar do meu banco de dados. E agora a gente vai implementar os métodos que a gente estava querendo trabalhar. É isso aí, vamos lá e eu posso trabalhar de uma forma muito parecida que eu trabalhei aqui então vou copiar esse cara ninguém é de ferro então ao invés de colocar vídeo repositório eu posso colocar job repository db ao invés de colocar vídeo eu posso colocar job ao invés de colocar vídeo, eu posso colocar job.

**[02:46]** Ao invés de colocar vídeo, eu posso colocar job. Ao invés de colocar vídeo, eu posso colocar job. Né? Aí aqui, eu não preciso nem colocar a validação. Por quê? Porque eu sei que aqui no meu domínio, quando eu dei um new job, eu dei um prepare e criei esse cara aqui para mim. Então vamos lá no job repository e eu vou fazer o seguinte. Eu vou dar um error, create job. Se não tiver erro, ele vai retornar o job aqui pra mim maravilha? então tá feito o nosso processo de insert agora a gente tem que fazer o processo de find também, né?

**[03:35]** então eu vou aqui no video repository e eu sei que a gente tem um camarada muito parecido que é esse cara aqui, tá? então eu vou colocar aqui o video repository que é esse cara aqui, tá? Então eu vou colocar aqui, ó, o vídeo repositório DB, que é o find ID, que aqui é um job, que ele vai trabalhar, e eu sei que esse camarada aqui, né, no final das contas, ele também eu tenho que instanciar aqui, que é um job, aqui é um job, aqui é um job, então ele coloca um job, onde o id é igual a id, se o job for diferente de zero, ele retorna aqui o job, doesn't exist, e o job aqui, eu sei que eu poderia dar um find and replace, tá pessoal, porém, tá, porém, a, aqui é porém eu gosto de fazendo um pouquinho ao pouquinho pra garantir que eu não tô perdendo nenhum detalhe, legal?

**[04:40]** E nesse caso aqui a gente vai ter um outro método que a gente tem que implementar que é o update, legal é o update. Legal? O update, ele é bem simples também. Eu vou colocar repo, job repositório db, onde ele tem um update, onde recebe o job aqui pra gente. E ele retorna também o job ou um erro. Show de bola? E agora, olha que maneiro. Error, dois pontos, igual a repo.db.save, e aqui eu vou passar qual é o job.error. Legal? E agora eu vou verificar aqui, if error for diferente de new, ele vai retornar o job em branco, que vai retornar o erro, caso contrário, ele vai retornar o job e o erro em branco, aqui pra mim, beleza?

**[05:43]** Agora tem umas coisas interessantes que eu queria passar pra você, tá? Tanto no vídeo, tá? Quanto no job, a gente tem um ponto importante. Se eu chegar agora aqui no vídeo, você vai perceber que eu tenho jobs aqui. E se você for no job, você vai perceber que eu tenho o vídeo aqui. Se eu for buscar aqui no banco de dados, no vídeo repository, por exemplo, e fizer o find, ele só vai trazer o registro principal, mas ele não vai trazer o job relacionado. Então, o que eu posso fazer dentro desse processo para ajudar? Eu consigo fazer algo que a gente chama de preload. Então, o que acontece na hora que ele for buscar ele vai buscar e ainda vai carregar os jobs ali do vídeo por exemplo quando eu der um DB ao invés de eu ir no first primeiro aqui eu posso colocar preload eu falo qual é a coluna que eu quero carregar eu falo que eu quero trabalhar os trazer os jobs então para cada vídeo que ele achar ele vai trazer os jogos referente ao vídeo e da mesma forma aqui é no repositório tá a toda hora que eu não find aqui eu posso fazer ele fazer o preload também e trazer qualquer um vídeo que eu estava querendo então Então eu vou colocar aqui, ó, db.preload.first e aqui eu vou querer saber a minha coluna que é o vídeo.

**[07:13]** Legal? Então basicamente com isso eu já tenho que trazer, saber que essas informações estão vindo aqui também. Beleza? Agora eu vou fazer o teste. Eu não vou deixar de testar o meu job então vou colocar job repository test aqui eu vou colocar meu teste e agora como eu tenho meu teste gente vai fazer o seguinte. Func. Test. Job repository insert. Não gosto desse underline aqui. Me sinto mega mal. Tá? E aqui eu vou fazer o seguinte. Como eu preciso de um vídeo, eu vou copiar esse vídeo aqui.

**[08:02]** Pau. Legal? E agora o vídeo precisa ser inserido também né, vamos lá, vídeo repository test, deixa eu botar esse camarada aqui, tá? Então vou inserir o vídeo aqui pra mim, e agora eu vou trabalhar com o job então vou colocar job,error dois pontos igual a domain.newjob onde o output path eu vou colocar output path eu vou colocar o status sei lá pending eu vou colocar o vídeo, qual é o vídeo que eu quero inserir. E agora aqui eu vou dar um require.new e eu vou falar que o erro tem que ser em branco.

**[08:59]** Show de bola? Porque se o erro for em branco agora aqui para mim, eu não tive nenhum problema para criar o meu job. Agora, o que acontece? Eu vou criar meu repo job, meu repositório job. Então, eu vou colocar a job repository db, onde eu recebo esse banco de dados aqui nessa conexão e agora eu vou colocar repo job.insert eu vou passar o meu job aqui dentro e agora eu vou fazer aquele esquema do find tá vou colocar jota erro dois pontos a repo job.find onde eu tenho o j.id pera um pouquinho mais j.id job.id é isso e agora eu vou fazer o seguinte require not empty o j.id não pode ser em branco require new pro erro require equal o j.id, tem que ser igual ao job.id.

**[10:30]** E aqui eu quero garantir que o vídeo veio automaticamente no preload. O j.video.id veio igual ao vídeos.id que eu criei aqui. Se eu fizer isso, eu acho que eu estou começando a ficar bem. Então vamos rodar os testes para ver se está funcionando. Beleza, rodou. Meus testes pass passaram vamos rodar agora o teste aqui também do update da parada eu vou duplicar eu vou duplicar esse teste aqui eu vou mudar esse camarada aqui pra update depois se você quiser eu vou pedir pra você refatorar esse camarada aqui, esses nossos testes job, error, tal tal, criei meu job fiz a atualização do meu job, inseri meu job agora eu vou mudar o status do meu job, tá?

**[11:37]** então eu vou fazer o seguinte, job.status, agora eu vou colocar complete legal? e agora eu vou colocar complete. Legal? E agora eu vou chegar aqui, repo.repojob.update, e eu vou colocar o meu job aqui dentro. E agora eu vou buscar o meu job, vou garantir que ele não esteja em branco eu não tenha erro legal eu não preciso mais verificar o vídeo eu vou colocar aqui o job.status pra dizer que ele atualizou lá no banco de dados porque no banco o status tá pending e aqui eu mudei o status pra complete, quando eu rodo o update ambos devem estar como pending, legal?

**[12:35]** então vamos ver se o nosso update tá funcionando perfeito, então terminamos mais um processo agora aqui, que é a parte de banco de dados, tá, pessoal? Agora a gente já consegue guardar no banco de dados, salvar, fazer a busca, atualizar, pro que a gente tá... pro que a gente tá precisando durante o nosso processo, legal? E daqui a pouco pouco a gente já vai começar a parte mais hardcore tá que a parte mais pesada mesmo quer trabalhar com todo aquele processo do vídeo a gente vai trabalhar com crédito então bora lá

---

← [Testando vídeo repository](../m05-banco-de-dados-e-repositories/f333-m05-a05-testando-video-repository.md) · [Introdução ao serviço de vídeo](../m06-servico-de-video/f333-m06-a01-introducao-ao-servico-de-video.md) →
