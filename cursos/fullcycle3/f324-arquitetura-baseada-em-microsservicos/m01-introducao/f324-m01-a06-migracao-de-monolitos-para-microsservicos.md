---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Arquitetura baseada em microsserviços"
modulo: "Introdução"
aula: 6
titulo: "Migração de monolitos para microsserviços"
duracao: "14:46"
status: transcrita
conteudo_id: 9020
video_id: "fd1b92d5-4b94-4bb3-b438-b8579c52ecc8"
temas: []
---

# Migração de monolitos para microsserviços

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Arquitetura baseada em microsserviços](../f324-arquitetura-baseada-em-microsservicos.md) › [Introdução](f324-m01-introducao.md)

← [Quando utilizar sistemas monolíticos](../m01-introducao/f324-m01-a05-quando-utilizar-sistemas-monoliticos.md) · [Mind map](../m02-material/f324-m02-a01-mind-map.md) →

## Transcrição

**[00:00]** Bom pessoal, agora muita gente pode estar pensando o seguinte, poxa vida, eu pelo que eu vi aqui, eu acho que vale a pena eu começar a trabalhar com micro serviços, eu tenho maturidade, eu quero separar os contextos e tudo mais e tudo mais, né? Como que eu inicio o meu processo de migração de monolitos para micro serviços? Bom pessoal, essa é uma pergunta muito clara, por isso que eu já vou colocar logo no inicio alguns pontos que você tem que pensar, obviamente a coisa é muito mais complexa do que eu vou colocar aqui, mas eu quero deixar claro nos pontos que você tem que se ligar quando você vai fazer isso.

**[00:46]** Então vamos lá, eu vou colocar aqui, migração de monolitos para micro serviços, acho que esse aí é o nosso querido ponto, vamos lá, migração de monolitos para micro serviços. Outro checkpoint que você tem que fazer, separação de contextos, e aqui nesse caso aqui eu sempre vou recomendar que você pensar e entender um pouco melhor sobre Domain Driven Design, uma vez que você consegue entender melhor os contextos do seu sistema, você vai perceber que você vai tender a quebrar esses micro serviços baseados nesses contextos.

**[01:59]** Galera, obviamente a coisa não é tão simples assim, existem contextos, subdomínios muito grandes, e aí baseado nisso você tem ali, um subdomínio às vezes pode gerar vários micro serviços, mas a dica que eu dou aqui para você é, evite ter uma, como que eu posso dizer, evite o excesso de granularidade. Tem gente que na hora que vai começar a fazer a migração de um sistema monolito para um micro serviço, já quer criar aqueles micro serviços, tem gente que chama de nano serviços, e aí que a coisa começa a ficar mais complicada, porque tente fazer isso de uma forma mais tranquila, você não precisa quebrar nesses sistemas muito pequenininhos, vai devagar, vai separando esse cara aí, da forma mais tranquila, legal?

**[03:17]** Outra coisa, um ponto importantíssimo, verifique dependências, se um micro serviço depender claramente de um do outro, normalmente você vai ter algo pior, no pior dos mundos, a gente vai ter algo chamado de monolito distribuído, o que isso significa galera? Você vai ter o pior dos mundos, porque você vai ter toda a complexidade de uma arquitetura baseada em micro serviços, mas você vai perder todos os ganhos que um sistema monolítico vai dar, então acaba não tendo sentido, tome muito cuidado para você não cair nessa pegadinha, às vezes você está na história de um monolito distribuído e você se enrolou bastante, legal?

**[04:25]** Outra coisa aqui que é muito importante galera, pense, planeje, planeje o processo de migração dos bancos de dados, por que eu estou dizendo planeje? Porque o negócio é o seguinte, quando você tem um sistema monolítico e você vai migrar esse cara para micro serviços, normalmente o sistema monolítico ele vai ter um banco de dados principal, e quando você vai trabalhar com micro serviços, isso não acontece, cada micro serviço tem o seu próprio banco de dados, mas fazer essa migração de cara é muito complexo, a parte do banco de dados, a parte de migrar esses dados realmente é muito complexo, então nesse caso aqui, o que eu recomendo para você?

**[05:29]** Faça isso de forma com que você possa migrar o mesmo micro serviço, você utiliza o mesmo banco de dados, você vê esse micro serviço funcionando, aí você vai conseguir ter uma clareza maior de quais são as tabelas, os dados que esse cara mais utiliza, e daí você faz a migração do banco de dados, ou seja, fazer a migração para uma arquitetura baseada em micro serviços é um processo, não é uma coisa que no dia 1 é monolítico, no dia 2 é totalmente micro serviços, não, você vai sair do zero aos pouquinhos até chegar no 100%, então não é porque hoje você está dividindo banco de dados que você simplesmente não está trabalhando com micro serviços, desde que você tenha um planejamento em que esses dados vão ser migrados, beleza?

**[06:24]** Então assim, isso aí é um ponto extremamente, mas assim, extremamente importante mesmo. Outra coisa que você tem que se preparar para conseguir fazer uma migração, como que eu posso assim dizer, um pouco mais tranquila, você precisa, no final das contas, uma vez que você tem essa separação dos dados, você vai começar a pensar em eventos, tá? Por que eu estou dizendo em eventos?

**[07:13]** Porque muitas vezes, e a ideia principal é quando você trabalha com micro serviços, é trabalhar com comunicação assíncrona, ou seja, quando você consegue definir claramente quais são os eventos que acontecem quando você está utilizando o seu sistema monolítico, você consegue fazer com que esses eventos sejam disparados para que esse sistema baseado em micro serviços possa utilizá-lo normalmente. Esses eventos vão gerar dados e esses dados vão ser processados por esse micro serviço. Um outro ponto importante é que nesse ponto, quando a gente está trabalhando com eventos, você vai começar a perceber também que você não tenha medo de duplicação de dados.

**[08:17]** A gente fala para a gente separar micro serviços de sistemas monolíticos, etc, e eles têm que ter bancos de dados separados, mas aí você fica pensando, puxa vida, aqui tem nome, e ali também tem nome, e é o mesmo nome do cara. Como é que isso vai funcionar? Como que essa história vai funcionar? Então é a partir disso que você vai perceber que você vai começar a ter mais duplicação dos dados. Eu vou até inverter aqui a ordem para ficar um pouco mais claro. Por que eu estou dizendo isso? Porque você também vai ter que começar a pensar em, deixa eu botar esse cara aqui, consistência eventual.

**[09:03]** O que que isso significa? Que eventualmente os dados da sua aplicação não vão estar consistentes. Quando a gente trabalha no mesmo banco de dados, no mesmo sistema, a gente não tem eventos, a gente não tem chamadas assíncronas, o que que acontece? Você mudou o nome, está mudado, todo lugar que esse nome for utilizado vai ser o mesmo. Mas quando você está trabalhando com micro serviços, esse nome vai estar espalhado em diversos bancos de dados. Vou imaginar que você está no Facebook e você mudou o nome do seu perfil, mas lá nas discussões, lá nos grupos, o seu nome ainda está no nome antigo. Por quê?

**[09:48]** Porque não deu tempo de refletir no banco de dados essa informação. E às vezes isso é extremamente complexo, eventualmente isso pode inviabilizar um negócio. Vou dar um exemplo, imagina que você está alugando um quarto de hotel, e naquele momento que você está alugando o quarto do hotel, o que que acontece no final das contas? Alguém alugou, mas no catálogo dos hotéis que estão aparecendo, está constando ainda que o quarto está disponível, porque os dados estavam ainda com uma consistência não muito bacana, a consistência ainda não estava correta, da onde o dado foi alterado para os outros.

**[10:41]** Normalmente, quando você está pensando nisso, é bem complexo, então você vai ter que lidar muito com essa situação de consistência eventual. Galera, esses pontos aí são extremamente importantes. Agora, tem um ponto, tudo isso aqui que a gente pensou foi conceito, foi de código, foram coisas assim, mas tem uma coisa que é um pouco mais clara, novamente. CI, barra CD, barra testes, barra ambientes. O que eu estou querendo dizer com isso, meu povo? Eu estou dizendo que você vai ter que ter maturidade.

**[11:29]** Se hoje em dia você não está conseguindo nem trabalhar, fazer esses processos todos com o seu sistema monolítico, você não vai conseguir trabalhar com micro-serviços. Então, o que você vai fazer? Deixe essa parte muito redonda para que você consiga rapidamente criar, destruir, fazer esses processos com seus micro-serviços e coisas desse tipo. E a minha última dica de ouro, essa dica eu acho que vale muito a pena você seguir, é a seguinte. Comece pelas beiradas.

**[12:20]** O que isso significa? Você não vai pegar o seu principal área do seu sistema e vai migrar essa parada para o micro-serviços. É muito arriscado, você concorda comigo? Então o que você vai fazer? Você vai começar pelas beiradas. Pegue sistemas periféricos, sistemas ou partes do negócio que não têm tanto impacto no dia a dia. Obviamente tudo é importante, mas tem alguns domínios, vamos dizer, domínios auxiliares ali, que você pode começar a fazer essa mudança. Então comece pelas beiradas. Isso é extremamente importante, porque você vai ter a experiência de fazer a migração de um cara.

**[13:09]** Está tudo ok, funcionando, estou aprendendo, e aí você vai conseguindo trabalhar. E, obviamente, isso vai gerar a necessidade de fazer o padrão, que é o Strangle Pattern, padrão de estrangulamento. O que é isso, no final das contas? Você vai pegando as principais partes dos micro-serviços e vai migrando, até que vai chegando uma hora que você vai ter aquele sistema monolítico, ele não vai ser mais 100% utilizado, porque você começa a desabilitar partes desse cara. Então fica ligado, dá uma olhada nisso aí, de como que essa parada funciona.

**[13:58]** Mas comece pelas beiradas, pegue prática, não vá com tudo, não vá com tanta sede ao pote. Galera, novamente, tudo isso que eu falei é um mundo, separação de contexto, granularidade, definir essa granularidade é complexo, verificar dependências, banco de dados, nada disso que eu coloquei aqui é fácil, são pontos que você tem que levar em conta na hora de você pensar numa possível migração. Eu já falei isso logo de cara, logo nesse começo do módulo, porque eu sei que tem gente com uma baita vontade de fazer essa migração agora, então pelo menos você já tem uma checklist aí pra você. Bacana?

**[14:43]** Um grande abraço e até o nosso próximo vídeo.

---

← [Quando utilizar sistemas monolíticos](../m01-introducao/f324-m01-a05-quando-utilizar-sistemas-monoliticos.md) · [Mind map](../m02-material/f324-m02-a01-mind-map.md) →
