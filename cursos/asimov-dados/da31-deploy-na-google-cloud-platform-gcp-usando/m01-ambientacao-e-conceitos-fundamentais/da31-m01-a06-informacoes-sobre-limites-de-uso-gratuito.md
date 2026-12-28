---
tipo: aula
curso: "Analista de Dados"
disciplina: "Deploy na Google Cloud Platform (GCP) usando Cloud Run (projeto)"
modulo: "Ambientação e conceitos fundamentais"
aula: 6
titulo: "Informações sobre limites de uso gratuito"
duracao: "06:13"
status: transcrita
conteudo_id: 1073
video_id: "6e9c5fbe-2616-44c6-b23c-be7492170606"
temas: []
---

# Informações sobre limites de uso gratuito

[Analista de Dados](../../00-analista-de-dados.md) › [Deploy na Google Cloud Platform (GCP) usando Cloud Run (projeto)](../da31-deploy-na-google-cloud-platform-gcp-usando.md) › [Ambientação e conceitos fundamentais](da31-m01-ambientacao-e-conceitos-fundamentais.md)

← [Acessando a Google Cloud Plataform (GCP)](../m01-ambientacao-e-conceitos-fundamentais/da31-m01-a05-acessando-a-google-cloud-plataform-gcp.md) · [Conceitos básicos de container e Docker](../m01-ambientacao-e-conceitos-fundamentais/da31-m01-a07-conceitos-basicos-de-container-e-docker.md) →

Material: <https://drive.google.com/file/d/1y1iGIKKeObPYjzcp0dl61a-HWUZhqb2c/view?usp=sharing>

## Transcrição

**[00:00]** Pessoal, nessa aula aqui eu quero trazer algumas informações para vocês sobre os limites de uso e questões de pagamento, questões de billing da Google Cloud. Então, eu vou vir aqui já com vocês, até na web, vou digitar aqui Google Free, provavelmente ele já mostra aqui para a gente, teste e nível gratuito, tá? Por que eu quero mostrar isso para vocês? Por que cada serviço da Google, eles tem um certo nível de teste gratuito. Então, já deixando claro para vocês, a gente vai conseguir fazer nosso deploy de forma gratuita, não vai precisar pagar nada, só que, obviamente, isso não vai ser algo que pode ser infinitamente gratuito, porque senão não existiria nenhuma forma de outras empresas conseguirem, não existiria forma da Google arcar algum lucro com essa funcionalidade, porque eles estão nos cedendo um computador deles, é literalmente isso, tá?

**[00:55]** A gente está rodando uma máquina nossa e está instanciada em alguma máquina física deles, tá? Então, eles tem um custo de energia, um custo de território, de aluguel de espaço, de ocupação. Então, naturalmente, eles precisam cobrar por serviços, só que, ainda assim, eles fornecem para a gente um pequeno teste, uma amostragem, que eu acredito que na maioria do caso de vocês já vai ser o suficiente, inclusive, é bem grande o nível de teste, vocês vão estar vendo aqui agora, eu vou estar mostrando para vocês, tá? Vocês podem ver aqui nessa página, cada tipo de serviço deles tem mostrando aqui, por exemplo, Compute Engine, que seria uma forma da gente subir uma máquina virtual. Eles dão direito a gente ter uma instância e dois micro por mês, ou seja, a gente pode ter uma VM nossa rodando lá infinitamente na Google, que eles não vão cobrar nada.

**[01:47]** Então, olha que interessante, aí se quiser ter mais de uma VM, aí sim, aí tem que pagar por isso, né? O Cloud Storage, a mesma coisa, a gente tem 5 GB por mês na classe Standard Storage, tá? Gratuito também. BigQuery também tem ali 1 TB de consulta por mês. Aqui no Cloud Run, o que é o Cloud Run? É o que a gente vai estar utilizando, né? Aí vocês podem ver aqui, 2 milhões de solicitações por mês, ou seja, a gente pode ter a nossa aplicação, o nosso site e ter 2 milhões de solicitações por mês de forma gratuita. Vindo aqui no meu Cloud Run, ele mostra aqui, 2 milhões de solicitações por mês, 360 mil GB segundos de uso de memória, 180 mil segundos de uso de vCPUs, tá?

**[02:32]** 1 GB de saída de rede da América do Norte por mês. Então, aqui clicando em Saiba Mais, vocês podem ver também mais informações sobre isso, tá? Preços do Cloud Run, tabela de preços, então vamos ver aqui, serviço com CPU sempre alocada. Esse é o valor, tá? Isso além do nível gratuito, ou seja, passou do nível gratuito, eles vão começar a cobrar esses valores que estão aqui na tela pra vocês, tá? Então, o que eu quero mostrar aqui é que o serviço, ele é gratuito, a gente vai conseguir de forma gratuita. Se vocês quiserem ler melhor essa documentação, é só fazer esse caminho que eu fiz aqui procurando na internet, digita aí Google Free, vejam lá os níveis de teste gratuito e entre lá na opção do Cloud Run, que é a opção que a gente vai estar utilizando nesse projeto aqui.

**[03:17]** Mas o disclaimer que eu quero deixar dessa aula é que a gente vai ter uma boa quantidade de teste, uma boa banda, uma boa margem de utilização sem custo algum. Se a aplicação de vocês que estiver rodando começar a ter mais de 2 milhões de solicitações por mês, provavelmente é porque a aplicação de vocês vai estar escalando bastante, tá? Ela já vai estar sendo bem divulgada, então aí é normal que comece a ser feita alguma cobrança. Mas aí vocês podem fazer esse acompanhamento aqui pelo console, aqui pela Google Cloud Platform na aba de Billing, vocês vão ver ali o projeto que vai estar rodando, a máquina de vocês lá, o serviço, na verdade, que vai estar rodando, que no nosso caso aqui vai ser da Cloud Run, o serviço que vai estar rodando, o quanto ele vai estar consumindo, se ele vai estar consumindo ou não.

**[04:03]** Então tudo isso vocês conseguem ter acesso aqui por meio da Google Cloud, tá? E também, pessoal, quero também até falar para vocês assim, esses são os valores de teste hoje, tá? Estou gravando essa aula aqui em outubro de 2023, mas eventualmente, eu não sei se a Google daqui a um ano, daqui a um mês ou daqui a cinco anos, ela mude esses valores, pode ser que ela aumente ou pode ser que ela diminui essa quantidade de teste, esse limite de solicitações por mês. Então assim, assim que vocês tiverem um serviço rodando, um serviço que utiliza recursos de outra empresa, tenham a consideração, a responsabilidade de acompanhar esse serviço rodando. Não subam uma aplicação e deixem ela lá rodando infinitamente e esqueçam. Até porque isso é uma irresponsabilidade e não só por questão financeira, ah, vou estar perdendo dinheiro com isso, mas também com a própria empresa, a gente vai estar lá alocando um espaço que outra pessoa poderia estar alocando, a gente vai estar consumindo recurso que outras pessoas poderiam estar utilizando de uma forma indevida, de uma forma que não vai estar agregando nenhum valor, a gente vai ter só esquecido um site lá e nunca mais utilizado.

**[05:08]** Então assim, vocês tendo um serviço ali, de vez em quando dá uma acompanhada, entra lá no site, vê como é que está a questão dos pagamentos, dos bilings, vê se não aumentou nada. Não estou falando para a gente entrar diariamente ou semanalmente, mas sim, é importante ter esse acompanhamento porque sempre que a gente tem algum tipo de compromisso, algum projeto, algum serviço rodando, precisa existir esse acompanhamento. Por mais que seja um projeto independente, um projeto pessoal de vocês, é da responsabilidade do proprietário, da proprietária desse projeto, fazer esse acompanhamento. Então é importante a gente ter essa conscientização para manter sempre as coisas dentro do nosso controle e não, de repente, do nada, mudar as coisas lá e a gente não vê e aí começa a vir uma cobrança, vem um prejuízo, o que eu acho difícil que vai acontecer, mas é da nossa responsabilidade fazer o acompanhamento disso, tá?

**[05:54]** E, eventualmente, quando essas coisas acontecem, eles mandam e-mail, fazem postais, publicações, enfim. Só deixar essa informação para ninguém ser pego de surpresa, tá? Então era isso, essa aula é mais uma aula, um disclaimer de informações aí e aí na próxima aula a gente vai dar continuidade ao processo de deploy. Então até lá.

---

← [Acessando a Google Cloud Plataform (GCP)](../m01-ambientacao-e-conceitos-fundamentais/da31-m01-a05-acessando-a-google-cloud-plataform-gcp.md) · [Conceitos básicos de container e Docker](../m01-ambientacao-e-conceitos-fundamentais/da31-m01-a07-conceitos-basicos-de-container-e-docker.md) →
