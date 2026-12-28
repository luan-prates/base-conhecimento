---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Usecase atualizar video encoded"
aula: 2
titulo: "Criar teste unitário do use case de atualizar video encoded"
duracao: "08:58"
status: transcrita
conteudo_id: 9443
video_id: "a0f2c0fa-8aa1-4504-96e4-99e7fe085d30"
temas: []
---

# Criar teste unitário do use case de atualizar video encoded

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Usecase atualizar video encoded](f338-m36-usecase-atualizar-video-encoded.md)

← [Boas-vindas ao módulo de caso de uso de atualizar vídeo encoded](../m36-usecase-atualizar-video-encoded/f338-m36-a01-boas-vindas-ao-modulo-de-caso-de-uso-de-atualizar.md) · [Spies no teste unitário](../m36-usecase-atualizar-video-encoded/f338-m36-a03-spies-no-teste-unitario.md) →

## Transcrição

**[00:00]** Então vamos lá. A primeira coisa que a gente vai fazer agora é justamente criar o nosso teste unitário para testar esse use case. Esse use case é diferente dos outros, então a gente teve muito o conceito de CRUD, agora ele tem uma intenção bem definida, que é exatamente o que? A gente vai receber lá o vídeo, o path, que vai ser o URL, o string ali do vídeo que foi encodado, que tá lá no Google Drive, e a gente vai armazenar isso no nosso banco de dados, essa informação é extremamente importante para o catálogo de vídeos. Então vamos fazer isso. Posso criar meu teste manual, posso criar a partir do nosso artisan, tanto faz, vou criar aqui a partir do artisan, projota, PHP, artisan, make, response, teste. Onde estão ficando nossos testes unitários? Estão ficando dentro de testes, obviamente dentro de unit, use case, dentro de use case, dentro de subdividendo de vídeo, então vídeo, dentro de vídeo. Eles ficam jogados aqui dentro. Então o nosso teste para a questão de vídeo aqui, que no caso vai ser atualizar o path do vídeo, qual que pode ser o nome desse nosso use case? Qual que é a intenção? A gente vai atualizar o path do vídeo, então posso chamar por exemplo até mesmo esse nome. Você quiser um nome mais criativo, manda bala. Um change, como aqui, ou update path video. Change, encoded, path. Nunca esqueça o sufixo teste. Esse nosso use case foi criado com sucesso. Ele

**[01:41]** está atualizando. De novo. Deixa eu ver se eu criei certo. Faltou passar o menos menos em unit. Se eu deletar esse arquivo, padrão, quando eu criar de novo, passo menos em unit. A gente já que é um teste unitário. Deve ter colocado unit test conforme a gente fez os outros. Para ficar mais fácil, vou renomear o próprio arquivo. Unit test. Perfeito. Com esse teste aqui, primeiro o que a gente vai fazer é criar o objeto da nossa classe. Case recebe new. Nosso use case vai chamar change encoded path. Deve ter colocado também use case. Mas está ok. Change encoded path video. É exatamente o que é. Vou renomear aqui também de novo. Decisões assim. Perfeito. Já vamos definir o namespace dele. Qual vai ser o namespace? Vou deixar ele dentro de search. No caso a gente está chamando de corte. Use

**[03:25]** case video. Dentro de video a gente está subdividindo. Para ficar com as indenções, vamos chamar de change path com o nome de change encoded path video. Beleza. Nela aqui, o que nós vamos precisar? Vamos injetar apenas, no caso, a interface do repositório de video. Poderia ter uma interface específica, mas como a gente já tem lá aquele método sobre a nossa interface de vídeo. Aqui a nossa interface de vídeo. Dentro de source, dentro de domain. Nós temos aqui o nosso repositório. Temos aqui a nossa interface do vídeo. Ele já tem esse update media. E eu só preciso disso. Se eu precisasse de algo específico, aí a gente poderia trabalhar com a segregação de interface. Poderia ter uma interface específica para fazer apenas, ou seja, para atender apenas esse use case. Para não ter um simples arquivo com interface. Porque, no caso, esse método dessa interface seria específico deste nosso use case. Entende essa dinâmica? Seria específico apenas deste modo de manipular nosso agregado.

**[04:33]** No caso, o agregado de vídeo. Beleza. Então, eu vou injetar this app. Eu estou fazendo exatamente como a gente fez os outros. No caso aqui, o delete, por exemplo. A gente injetou através do case. Se eu estou confundindo, a gente mockou o repositório. E é assim que tem que ser mesmo. Porque, se eu injetar aqui o próprio repositório, eu vou estar testando o comportamento do repositório e já não é um teste unitário mais. É um teste de integração. No teste de integração, sim, eu posso injetá-lo aqui. Só que eu tenho que mockar o nosso repositório. Só para parar o erro aqui, o que é que eu vou fazer? Eu vou vir aqui e criar esse nosso use case. Vem aqui dentro de first, core, use case, dentro de vídeos. A gente fez agora o nosso changePath. E o arquivo changeEncodedPathVideo. Vou inserir ele aqui.

**[05:44]** E botão teste. Pronto. Eu acho que não vai ter erro mais. O nome changePath eu não gostei, porque a gente não está alterando o path. A gente tem que ver no nosso teste também, atualizar o path. Core, use case, vídeo, changeEncodedPathVideo.

**[06:51]** Aqui ainda não está reconhecendo. Deixa eu fechar e abrir de novo. Daqui a pouco a gente vai ver o que está acontecendo. Agora eu vou injetar aqui o nosso repositório. Deixa eu já mockar ele então. MockRepositório. Vou pegar aqui o nosso mockery. No mockery eu vou passar um std class, justamente como a gente já fez antes, um std class. E eu vou fazer o nosso std class, que é a nossa class anônima, e implementar a nossa interface do repositório de vídeo. Então, vídeo, repositório, interface. Daqui a pouco a gente mocka os comportamentos, que é um ponto bem importante. Injeta o nosso mock aqui. Já estou definindo o comportamento, já defini também qual vai ser o nome do parâmetro. Aqui tem que ser um repositório.

**[07:50]** E aqui no construtor, eu já injeto de cara o repositório. Então, testcat. Vou abrir aqui o nosso test, que a gente segue exatamente como a gente está mandando aqui. Vídeo, repositório, interface. Isso se chama repositor. Perfeito. O nosso useCase está exatamente como o teste está mandando. O teste de testes.py, para a gente verificar se está fazendo a chamada dos métricos corretos, se está passando os parâmetros corretos. E, por hora, é isso. Daqui a pouco eu vejo porque não está dando certo aqui. Só para não ficar tão longo, eu vou pausar essa aula aqui. Já está com tempo grande e a gente continua esse processo aqui na próxima aula.

---

← [Boas-vindas ao módulo de caso de uso de atualizar vídeo encoded](../m36-usecase-atualizar-video-encoded/f338-m36-a01-boas-vindas-ao-modulo-de-caso-de-uso-de-atualizar.md) · [Spies no teste unitário](../m36-usecase-atualizar-video-encoded/f338-m36-a03-spies-no-teste-unitario.md) →
