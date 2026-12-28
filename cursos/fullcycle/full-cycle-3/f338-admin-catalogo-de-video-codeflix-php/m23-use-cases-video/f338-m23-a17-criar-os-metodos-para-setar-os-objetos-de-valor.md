---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Admin catalogo de vídeo - Codeflix - PHP"
modulo: "Use cases vídeo"
aula: 17
titulo: "Criar os métodos para setar os objetos de valor na entidade de vídeo"
duracao: "04:32"
status: transcrita
conteudo_id: 8574
video_id: "d4409b9d-bef2-4aea-a126-7da5d95e836a"
temas: []
---

# Criar os métodos para setar os objetos de valor na entidade de vídeo

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Admin catalogo de vídeo - Codeflix - PHP](../f338-admin-catalogo-de-video-codeflix-php.md) › [Use cases vídeo](f338-m23-use-cases-video.md)

← [Finalizar o dto de saída de vídeo com null safe](../m23-use-cases-video/f338-m23-a16-finalizar-o-dto-de-saida-de-video-com-null-safe.md) · [Atualizar o objeto de valor de media na entidade de vídeo](../m23-use-cases-video/f338-m23-a18-atualizar-o-objeto-de-valor-de-media-na-entidade.md) →

## Transcrição

**[00:00]** um ponto de reflexão que a gente tem que pensar agora que é o seguinte a gente tem o nosso processo da criação da entidade de vídeo então perceba, a gente faz a criação da entidade de vídeo, eu tenho esse método aqui separadinho que depois a gente vai pensar no refletor para ele e cria a entidade com os valores básicos que precisa para criar essa entidade, ou seja o que eu preciso inicialmente para criar essa entidade? o título, a descrição, o ano, a duração, open e por aí vai beleza, então eu preciso dessas informações básicas para criar essa entidade para criar o básico da entidade mas essa entidade, à medida que a gente vai trabalhando nela ela vai sofrendo mudações, por exemplo eu criei uma entidade com essas informações aí depois eu fui lá e fiz o upload de um vídeo então neste momento eu preciso atualizar essa entidade nossa para ter as informações desse vídeo aí se eu for lá e faço o upload da imagem, ou seja eu recebi um detrol de entrada que vai ter imagem também eu fiz o upload da imagem, aí eu vou lá e atualizo com o path exatamente onde foi feito o upload dessa imagem porque eu não posso simplesmente pegar aquele path temporário que a gente recebe ali a imagem, do vídeo, enfim e simplesmente criar a entidade com essa informação, não faz sentido então para isso, eu posso ter essa estratégia de justamente mudar essa entidade de forma que eu possa incrementar nesses valores ali o que eu vou mudar nessa entidade?

**[01:13]** eu fabrico a nossa entidade de vídeo com ela aberta aqui, nossa entidade de vídeo e é exatamente nela que a gente tem que pensar o seguinte essa estratégia hoje a gente já tem aqui os métodos aqui embaixo, que retorna o ThumbFile, que retorna o ThumbHalf retorna o ThumbBannerFile o vídeo, o TriggerFile o vídeo e assim por diante pensando que essa entidade vai ser construída à medida que a gente for tendo essas operações ou seja, inserir o vídeo no storage neste momento eu tenho um path, aí eu vou então criar ou seja, eu vou setar o vídeo file ou seja, essa informação aqui a partir dessa informação, então veja que ela é criada sequencialmente então já pensa no path que a gente vai utilizar para a construção justamente dessa entidade mas já pensando nesse padrão que a gente vai precisar aplicar mais adiante eu já vou então criar os métodos que vai me permitir setar esses valores porque, como eu não tenho esses valores já diretamente assim no momento que eu crio a nossa entidade ou seja, eu não tenho esse path onde foi armazenado o arquivo logo eu não recebo esse valor aqui no construtor então veja que a gente não recebe ele até posso receber no momento que eu for editar, que eu já fiz essa informação mas no momento que eu for criar a gente cria essa entidade de forma sequencial, ou seja, eu crio a informação depois a outra e assim por diante então pensando já nesse passo que a gente vai precisar mais adiante eu vou buscar criar o nosso set para esses casos aqui também vou criar um set, vou criar em cima até aqui em baixo para ficar certinho então nós temos o get file que eu chamei só de vídeo file então vou ter agora o nosso set vídeo file, ele não vai retornar nada vai ser um retorno void e como vai ser um retorno void o que eu vou receber aqui?

**[02:51]** eu vou receber um mídia que é justamente um vídeo file e aqui eu seto no vídeo file que é uma mídia, o vídeo apenas isso então tem essa lógica para o nosso set vídeo file, temos que ter essa mesma lógica para o nosso set trail file eu vou receber a mídia e aqui eu vou colocar o trailer file e o mesmo fazer para os demais informações também para o very object image então aqui eu vou ter o nosso set banner file aqui eu vou receber agora um video image chamado de banner file perfeito e essa mesma lógica que eu botei para os outros também eu vou receber agora o nosso set thumb half e por último o nosso thumb file set thumb file e então com isso a gente já tem o nosso set para definir também esse nosso objeto de valor, a nossa entidade de vídeo isso só porque essa entidade ela é construída de forma passo a passo ela não é construída toda de uma vez a não ser quando você está editando que você já tem todas essas informações já persistidas no banco e depois você converte essas informações para a entidade, mas nesse caso aqui sim a gente vai construir a nossa entidade passo a passo e para isso a gente utilizar um padrão bem interessante, então é isso aí e bora para a nossa próxima aula

---

← [Finalizar o dto de saída de vídeo com null safe](../m23-use-cases-video/f338-m23-a16-finalizar-o-dto-de-saida-de-video-com-null-safe.md) · [Atualizar o objeto de valor de media na entidade de vídeo](../m23-use-cases-video/f338-m23-a18-atualizar-o-objeto-de-valor-de-media-na-entidade.md) →
