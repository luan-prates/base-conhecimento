---
tipo: aula
curso: "Analista de Dados"
disciplina: "ETL básico: acessando API de aeroporto com Python e Postman (projeto)"
modulo: "Explorando a API do Aeroporto de Amsterdam: Schiphol"
aula: 2
titulo: "Apresentação do Projeto"
duracao: "07:02"
status: transcrita
conteudo_id: 63784
video_id: "067f97e4-cd9e-46e4-beed-d42c459e21ec"
temas: []
---

# Apresentação do Projeto

[Analista de Dados](../../00-analista-de-dados.md) › [ETL básico: acessando API de aeroporto com Python e Postman (projeto)](../da17-etl-basico-acessando-api-de-aeroporto-com.md) › [Explorando a API do Aeroporto de Amsterdam: Schiphol](da17-m01-explorando-a-api-do-aeroporto-de.md)

← [Introdução](../m01-explorando-a-api-do-aeroporto-de/da17-m01-a01-introducao.md) · [Acesso a API e Identificando APP_ID e APP_KEY](../m01-explorando-a-api-do-aeroporto-de/da17-m01-a03-acesso-a-api-e-identificando-app-id-e-app-key.md) →

Material: <https://drive.google.com/file/d/1vdcCv42q-pzq2yWdyehLqfu3ljxE0VYt/view?usp=sharing>

## Transcrição

**[00:00]** Olá pessoal, bem-vindos a mais um projeto aqui na Asimov Academy. Esse projeto vai ser um projeto de ETL. Vocês lembram o que é ETL, né? Extract, Transform, Load. Então, é um projeto que nós vamos extrair dados de algum local, fazer algum tipo de transformação e depois salvá-los em arquivo ou banco de dados. E pra isso, eu escolhi um local muito específico pra nós carregarmos os dados e salvar esses dados, tá? Esse local específico é exatamente o aeroporto de Schiphol, em Amsterdã. Por que eu escolhi um aeroporto? Porque ele tinha três características que eram interessantes. A primeira é porque é gratuito o acesso à API do aeroporto.

**[00:46]** O segundo, tem um grande volume de dados. E terceiro, os dados são atualizados em tempo real. Isso é muito bom pra um projeto de GE de dados, pra você ver como é que os dados vão sendo atualizados e como você tem que atualizar a sua base de dados de acordo, tá? Então, vamos dar uma olhadinha aqui no tamanho do problema. Então, olhando aqui na tela, no Google Maps, você vai observar que essa aqui é a área em destaque, a área do aeroporto de Schiphol, em Amsterdã. Vamos dar uma olhada aqui em Satélite, rapidamente, o tamanho do nosso problema, o tamanho físico, né? Que se traduz em um tamanho lógico, né? Porque se você observar, pela quantidade de aviões aqui nos gates, nos portões, né, os portões de embarque e desembarque, você já pode imaginar que vai ter uma grande quantidade de dados, um grande volume de dados, é um aeroporto bem grande.

**[01:43]** Então, vamos olhar aqui o site do aeroporto. Então, o site do aeroporto, vou voltar aqui, é schiphol.nl E esse site aqui tem muitas informações sobre o aeroporto e tal, mas a maioria das informações que tem aqui, nós não estamos interessados agora, tá? Então, o que nos interessa mesmo é o centro do desenvolvedor. Então, aqui no lado direito superior do site, você vai rolar um pouquinho e procurar Developers Center. E aqui no Developers Center, ele vai explicar que as APIs aqui do aeroporto de Schiphol são utilizadas para várias coisas e tal, que você tem dados sobre os voos, dados sobre linhas aéreas e por aí vai, tá?

**[02:30]** Mas o que nos interessa é especificamente uma API. Então, vamos aqui em Discover Our APIs. E a API que nos interessa é a Flight API. Essa API, ela dá vários dados relativos aos voos. E ela é gratuita, tá? De acesso gratuito. Então, vamos olhar aqui o que ela nos providencia, o que nós podemos obter com essa API. Então, com essa API, nós conseguimos os destinos dos voos. No caso, se o voo está saindo de Schiphol para algum lugar, mas também conseguimos dados, tá? De algum lugar, saber qual algum lugar para o aeroporto de Schiphol. Conseguimos também dados das linhas aéreas que operam, né? No aeroporto.

**[03:18]** Também os tipos de aeronaves por aerolinha, né? E também dados elementares de voo e status de voo. É que seria mais ou menos esses dados de voo. Você consegue saber que portão está sendo embarque ou desembarque, se tem bagagem na esteira, que esteira, se o voo está atrasado, que horas é esperado ele chegar, que horas ele chegou, que horas ele saiu. E por aí vai. Você tem dados que vão sendo alimentados por essa API em tempo real. Então, isso é muito legal para você ter um projeto de escala profissional. Algo que você vai ver em produção. Inclusive, eles incentivam aqui no aeroporto de Schiphol que você desenvolva suas próprias aplicações usando as APIs deles.

**[04:05]** Bom, então quais ferramentas nós vamos utilizar durante o curso? Então, basicamente, nós vamos utilizar Python e uma ferramenta de engenharia de dados chamada Postman. Então, vou colocar aqui no site do Postman, aqui postman.com. Então, Postman é uma ferramenta em que você pode navegar em uma API sem saber programar. Então, a nossa abordagem vai ser bem diferente da abordagem normal, que é pegar uma API e você acerta direto com o Python. Não é uma boa ideia fazer isso em um ambiente profissional. Você primeiro tem que estudar a API. Então, é melhor que tenha uma ferramenta que possibilite você estudar a API sem ter que escrever código.

**[04:50]** Onde você tem uma melhor visualização dos dados retornados, dos tipos de dados, de mensagens de erro e por aí vai. Então, a ferramenta ideal para isso é o Postman. Tem outras ferramentas também parecidas com ela, mas a mais profissional hoje é o Postman. É uma ferramenta gratuita, mas ela tem também um plano pago. Qual a diferença do plano gratuito para o pago? Basicamente, é volume. Você trabalhar com um grande número de pessoas em grupo, aí você pode precisar da ferramenta paga. Na maioria dos projetos, eu não vejo a necessidade de pagar. Então, no nosso caso aqui, no aeroporto, na API do aeroporto de Esquipul, nós não vamos precisar pagar isso daqui. Então, é uma ferramenta que você consegue organizar toda a sua API num espaço de trabalho e você consegue compartilhar também com outras pessoas.

**[05:41]** Então, se forem dois desenvolvedores, eles conseguem compartilhar usando cada uma a sua conta dentro do Postman e eles conseguem verificar o que cada um está fazendo. Você consegue salvar, por exemplo, dados retornados. Você consegue verificar o status, o código de status HTTP para determinar se houve algum erro, se houve um 404 ou um redirecionamento ou algo do tipo. Também você consegue executar pequenos scripts em JavaScript para verificar situações de teste. Mas a gente não vai chegar tão fundo assim no Postman, tá certo? Então, basicamente, o que a gente vai ver no nosso projeto? Uma API de aeroporto que vai ter um grande volume de dados, que vai ser modificada em tempo real e nós vamos seguir o projeto com o Postman primeiro, aí que nós vamos explorar bem a API, entender bem como ela funciona, para depois pular para o código Python, que é a maneira correta de se fazer.

**[06:42]** Porque aí você não corre o risco de escrever código redundante ou ficar perdido no volume de dados retornado pela API, tá certo? Então, na próxima aula, nós vamos entender como criar nossa conta no aeroporto de Skipool e como obter as chaves necessárias para acessar a API. Então, até a próxima aula!

---

← [Introdução](../m01-explorando-a-api-do-aeroporto-de/da17-m01-a01-introducao.md) · [Acesso a API e Identificando APP_ID e APP_KEY](../m01-explorando-a-api-do-aeroporto-de/da17-m01-a03-acesso-a-api-e-identificando-app-id-e-app-key.md) →
