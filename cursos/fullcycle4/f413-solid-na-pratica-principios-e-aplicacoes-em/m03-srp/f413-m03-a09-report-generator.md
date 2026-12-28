---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "SOLID na prática - Princípios e aplicações em design de software"
modulo: "SRP"
aula: 9
titulo: "Report generator"
duracao: "07:09"
status: transcrita
conteudo_id: 15420
video_id: "a330c646-5fdc-4cec-beba-f2eae9977458"
temas: []
---

# Report generator

[Full Cycle 4.0](../../00-full-cycle-4.md) › [SOLID na prática - Princípios e aplicações em design de software](../f413-solid-na-pratica-principios-e-aplicacoes-em.md) › [SRP](f413-m03-srp.md)

← [Quebrando SRP em pequenas nuances](../m03-srp/f413-m03-a08-quebrando-srp-em-pequenas-nuances.md) · [Checkout Service componentizado](../m03-srp/f413-m03-a10-checkout-service-componentizado.md) →

## Transcrição

**[00:00]** Bom pessoal, agora a gente vai para mais um exemplo aí de código quebrando o Single Responsibility Principle, ok? Esse tipo de código é muito comum, eu não sei se você já fez algo parecido, mas é extremamente claro o quanto que isso pode gerar de problemas no seu código ao longo do tempo, tá? Então o negócio é o seguinte, a gente tem aqui um processador de arquivos, né? tá? Então, o negócio é o seguinte, a gente tem aqui um processador de arquivos, né, que no final das contas vai ler um arquivo CSV, né, vai simular algum dado e depois vai gerar um relatório aí pra gente com JSON, tá? Agora, qual que é o grande problema aqui? Se você perceber, tá, esse file processor, o que ele vai fazer? Ele vai receber o caminho, né, o arquivo que ele vai fazer? Ele vai receber o caminho, o arquivo aqui, e vai fazer a leitura, vai colocar os dados e exportar.

**[00:48]** Isso realmente faz sentido estar dentro de um processo. Ok? Então, assim, partindo por esse lado, esse processo, ele é claro. Por outro lado, se você perceber, a gente tem aqui algumas responsabilidades que podem gerar problemas para modularizar essa aplicação. Por exemplo, normalmente eu quero um relatório. Então, nesse caso, eu estou gerando um relatório aí em JSON, tá? Mas, novamente, às vezes, quem vai pedir esse relatório é uma área da empresa. Eventualmente, você vai ter outras áreas precisando de relatórios diferentes. E aí, nesse caso, nós já temos um acoplamento extremamente forte aqui dessa forma também.

**[01:34]** Então, se você começa a perceber, tudo, toda a ação que acaba gerando uma consequência que, no final das contas, vai poder fazer com que outras áreas do sistema façam com que essa classe se comporte de formas diferentes, provavelmente estão violando o single responsibility. Então nesse caso aqui eu trouxe uma solução que de forma geral é bem simples, mas que resolve esse problema. E aí novamente a gente começa a entrar numa seara de que vamos pensar por simplicidade a gente tem aqui um código de 10 linhas, vamos ver esse código que eu trouxe, batendo o olho eu tenho 33 linhas pra meio que fazer quase que a mesma coisa, qual que é a diferença aqui?

**[02:25]** É que os dados de entrada que vão ser processados, eles são já modularizados. Então, nesse caso, eu criei um reader utilizando um padrão de CSV. Se amanhã aqui entrar um padrão de doc, um padrão PDF, não interessa qual é o padrão que eu vou ter que fazer a leitura de um arquivo, nesse momento eu já tenho uma modularidade muito maior. E o outro ponto também é o formato de saída, que nesse caso é um JSON exporter. Porém, o que acontece? Se em algum momento eu precisar mudar o formato dos dados desse relatório, eu também vou poder trabalhar. Então, assim, uma dica que eu queria já trazer aqui pra vocês é o seguinte, sempre tentem identificar o que está entrando na sua aplicação e o que está saindo da sua aplicação. Nesse caso, está entrando um arquivo pra eu fazer a leitura desse arquivo.

**[03:26]** Na saída, a gente está pegando um outro arquivo, um outro formato para retornar. Então, a ideia é sempre a seguinte. Será que o que eu estou trazendo de dados, eu posso mudar esse formato? E o que eu estou trazendo, devolvendo de dados, esse formato? E o que eu estou trazendo, né? Devolvendo de dados, esse formato, ele pode ser mudado também? Então, muitas vezes, a gente tem essa necessidade e a gente começa a mexer isso somente quando nós temos outras demandas que vão afetar esse arquivo. Por exemplo, agora um monte de gente vai perguntar para mim, eu quero gerar isso em XML. Então, daqui a pouco a gente começa com aquela história, né? Type, string. Agora, se o type for XML, e assim as coisas vão virando uma bola de neve, pessoal.

**[04:17]** Então, sempre também pensem, o que está entrando e o que está saindo da minha aplicação, do meu componente, da minha classe, do meu método. Se esse formato pode mudar, provavelmente a grande sacada aí é que você pode trabalhar no comportamento dele, modularizar isso e evitar que essa classe fique o tempo todo, no final das contas, fazendo IFs, mexendo em condições, para que ela possa crescer ao longo do tempo, sem ter uma modificação nela mesma. Inclusive, há um outro princípio que a gente vai falar logo, logo, que é o Open Close Principle. Mas, de qualquer forma, se você olhar aqui, a gente consegue ver esse padrão. Então eu tenho um leitor de CSV, eu tenho um exportador, aqui nesse caso de JSON, e aqui eu tenho realmente a minha classe, onde eu tenho o Report Service, que eu recebo um Reader, que é o meu File Reader, eu tenho um Exporter, e aí eu faço o Data pra ler meu arquivo e o exporter para eu exportar. E aqui tem a utilização, né?

**[05:29]** Onde eu crio o meu report, passo os meus, opa, passo o meu leitor, passo o meu exportador e agora aqui eu consigo gerar o meu resultado final que eu estou querendo trabalhar. Então, pense sempre como que você consegue modularizar. E antes de mais nada, eu quero deixar claro aqui, né? A gente vai ver esse princípio logo no final, né? Que é o Dependency Inversion, mas se você olhar esse Report Service, tanto esse cara quanto esse cara, eles deveriam ser, obviamente, uma interface para que eu consiga, no final das contas, modularizar esse tipo. Então, somente para deixar claro e pontuado que normalmente, normalmente não, o tipo que a gente vai injetar aqui, ele tem que ter um padrão.

**[06:21]** Então, nesse caso, nós teríamos uma interface para reader e uma interface para exporter, algo do tipo que a gente poderia colocar uma interface file reader, onde eu vou ter aqui no final das contas o meu método read, né? Então, no final das contas, esse cara, ele vai ter o meu read e aqui no final das contas, eu vou ter o meu file reader e depois eu posso ter o meu Exporter. E aí, nesse caso, eu faço o Extends aqui desse cara. Beleza? Mas somente para deixar cada vez mais claro aí para vocês, pessoal, como é fácil a gente quebrar esse princípio, sendo seduzidos, inclusive, para 10 linhas de código aqui nesse caso. Mas isso aqui tem uma baita diferença.

**[07:06]** Fechou? Então, vamos nessa.

---

← [Quebrando SRP em pequenas nuances](../m03-srp/f413-m03-a08-quebrando-srp-em-pequenas-nuances.md) · [Checkout Service componentizado](../m03-srp/f413-m03-a10-checkout-service-componentizado.md) →
