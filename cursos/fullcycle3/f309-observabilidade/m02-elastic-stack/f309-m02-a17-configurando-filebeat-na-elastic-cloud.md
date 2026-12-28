---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Observabilidade"
modulo: "Elastic Stack"
aula: 17
titulo: "Configurando Filebeat na Elastic Cloud"
duracao: "06:50"
status: transcrita
conteudo_id: 7168
video_id: "2bd63b2f-a43f-4e4b-a82a-74c6204af512"
temas: []
---

# Configurando Filebeat na Elastic Cloud

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Observabilidade](../f309-observabilidade.md) › [Elastic Stack](f309-m02-elastic-stack.md)

← [Fazendo deploy na Elastic Cloud](../m02-elastic-stack/f309-m02-a16-fazendo-deploy-na-elastic-cloud.md) · [Integrando serviços na Elastic Cloud](../m02-elastic-stack/f309-m02-a18-integrando-servicos-na-elastic-cloud.md) →

## Transcrição

**[00:00]** Olá pessoal, tudo bem? No vídeo anterior a gente iniciou a criação do nosso deployment lá no site da Elastic e agora o que a gente vai fazer? O deployment foi feito e a gente vai ver como que a gente consegue trabalhar com esse cara aqui. Tem uma coisa muito bacana que eles usam para facilitar a nossa vida e isso vai nos ajudar bastante. Bom, se você olhar aqui, ele gera pra mim, deixa eu aumentar a fonte aqui para ficar mais fácil aqui para todo mundo ver, mas ele gera pra mim o endpoint do Kibana, do APM, ele criou até do Flick, que é uma forma, um tipo de um Firebit, mas a gente não vai usar esse cara aqui, está em super ultra beta inclusive, mas o que a gente vai fazer aqui é abrir o Kibana.

**[00:51]** Então vamos ver se o Kibana já está pronto para a gente trabalhar e isso aqui vai ser uma grande sacada, uma grande chave para nos ajudar com tudo isso que está acontecendo. Então, o que eu vou fazer? Eu vou abrir o Kibana aqui para mim. Ah pessoal, lembrando, depois em relação a preços, a custos, a tudo mais, tem todas essas informações aqui. Quando você dá um edit, ele mostra a conta, quanto vai pagar, quanto por hora e tudo mais. E aqui ele já me trouxe autenticado. Olha só que maneira. E eu tenho aqui a parte de observability. Então ele mostra aqui, aquela mesmo esquema que a gente fez, deixa o get started e aqui, por exemplo, eu posso querer trabalhar com logs. Eu vou falar, ah, eu quero trabalhar, por exemplo, com o nginx logs. Então como é que eu vou fazer para trabalhar? Eu clico no nginx e aqui ele vai mostrar, lembra aquele caminho que a gente fez para fazer o nosso processo de instalação com o nginx? Que é copiar a imagem, baixar, mas agora tem uma diferença.

**[02:06]** Deixa eu aumentar aqui. Mas agora tem uma diferença, a gente tem uma parada aqui chamado de Cloud ID. E isso vai nos ajudar pra caramba. Você vai entender o que a gente vai fazer agora, galera. Preste bem atenção. Eu vou chegar aqui no meu Visual Studio Code, e no meu file bit, lembra que a gente tinha aqui host, username, password e tudo mais? O que é que eu vou fazer? Eu vou voltar tudo da forma como estava antes e o porquê que ele está falando, porque eu estou falando isso? Porque essa parte aqui, ele vai simplesmente ignorar. E ele vai ignorar o porquê que ele vai ignorar esse cara. Porque tem uma parada aqui chamado Cloud ID e Cloud Auth. E aqui ele já traz esse camarada, inclusive, pronto aqui pra mim. Eu vou dar um copy, eu vou colar esse cara aqui e a senha, eu vou usar aquela senha que eu criei aquela hora, que eles deram ali pra mim.

**[03:27]** Ok? Então com esse Cloud ID, com esse Cloud Auth, eu não preciso mais ficar setando endpoint. E o porquê que eu não preciso? Porque com essas duas chaves, ele já faz toda a conexão automaticamente pra gente lá naquele sistema, lá com aquelas credenciais no nosso Elastic, que está no ar. Legal? Então esse Cloud ID, esse Cloud Auth, ele vai ajudar a nossa vida pra caramba aqui. Então o que eu vou fazer? Eu vou rodar um ''build'' pra ele recriar aqui o nosso Nginx. Vamos aguardar um tempinho. Agora eu vou dar um ''docker logs nginx'' e ele está começando a subir o ''dashboard'' no Kibana. Agora, adivinhem qual Kibana ele está subindo esse ''dashboard''. Vamos ver se a gente consegue achar alguma coisa aqui.

**[04:36]** Ele está dando um ''setup'' aqui pra gente. Depois a gente vai checar se o dado está vindo aqui ainda, tá? Mas a gente tem que aguardar. Aqui ó, ''checkdata''. Não tem nada vindo ainda, mas vamos aguardar. Novamente, aqueles minutinhos, não tem muito como a gente fugir. Não tem muito como fugir nessa parada. Vamos lá. Enquanto ele vai fazendo isso aqui, eu acredito que já deu pra você pegar a ideia de como que a coisa funciona. Basicamente, você faz o ''deployment'', só copia e cola as credenciais e você está pronto pra botar tudo pra rodar. Então isso aí é uma das coisas que eu mais gosto quando estou trabalhando com a Elastic Cloud, porque na Elastic Cloud eu tenho todas essas facilidades. Então quando eu estou aqui, eu tenho essas opções. Enquanto ele está carregando os nossos ''dashboards'', eu vou clicar aqui ó, pra editar o nosso ''deployment''. E olha só que maneiro aqui como ele fez o nosso processo do nosso ''deployment''. Eu posso colocar aqui um ''alt-scale'', inclusive se estiver começando a subir discos, se a máquina não está mais aguentando, ele já cria mais máquinas, mais discos aqui pra você.

**[05:58]** Aqui eu escolho quantas zonas eu quero rodar, porque ele quer fazer alta disponibilidade, mas se eu quiser economizar, eu posso botar em uma zona. Lembrando, sempre quando eu colocar duas zonas, a gente vai duplicando a nossa estrutura, ou seja, a gente vai gastando o dobro. Então aqui ó, eu posso incluir algumas coisas que são bem interessantes. ''Code Data Tier''. O que é isso no final das contas? Quando o dado está muito antigo, ele vai virando ''code'', e aí a gente não precisa trabalhar com tanta coisa nesse formato aqui. Vamos ver se esse cara aqui já subiu. Enquanto isso, a gente vai sempre dando uma olhada. Aparentemente está ok a configuração, então eu vou fazer o seguinte no nosso próximo vídeo, a gente vê como tudo isso ficou. Bora lá!

---

← [Fazendo deploy na Elastic Cloud](../m02-elastic-stack/f309-m02-a16-fazendo-deploy-na-elastic-cloud.md) · [Integrando serviços na Elastic Cloud](../m02-elastic-stack/f309-m02-a18-integrando-servicos-na-elastic-cloud.md) →
