---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Clean Architecture"
modulo: "Presenters"
aula: 2
titulo: "Criando Presenter para listagem de customer"
duracao: "06:01"
status: transcrita
conteudo_id: 8276
video_id: "29a4cb40-22ee-4d5a-b8f5-08180a81473a"
temas: []
---

# Criando Presenter para listagem de customer

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Clean Architecture](../f322-clean-architecture.md) › [Presenters](f322-m07-presenters.md)

← [Entendendo Presenters](../m07-presenters/f322-m07-a01-entendendo-presenters.md) · [Presenter na prática](../m07-presenters/f322-m07-a03-presenter-na-pratica.md) →

## Transcrição revisada pela plataforma

Agora, nós vamos colocar a mão na massa, somente para lembrarmos o que eu quero fazer, nesse momento, somente para via de exemplo, para que nós possamos entender um pouco essa ideia, quero que essa minha api rest possa retornar tanto o JSON quanto o XML. Então, nesse caso, o resultado do JSON eu já tenho meio pronto. Vamos dizer que eu estou aceitando que o mesmo formato de saída do JSON é o mesmo formato do dto, mas, no caso do XML não, eu preciso retornar um XML de alguma forma. Por conta disso, o que nós vamos fazer agora aqui é criar um presenter que retorna essa informação via XML para a gente. Portanto, vamos fazer o seguinte: eu vou, primeira coisa, instalar esse npm i js to XML e também tem o npm i -D @ types/jstoxml para nos ajudar com os tipos, caso a gente precise fazer alguma tipagem. Agora, o que eu vou fazer? Estou aqui dentro da pasta API, então, eu vou criar uma pasta chamada de presenter e dentro dessa minha pasta, eu vou criar o meu presenter e vou chamar assim: customer.presenter.ts. Lembrando que essa é a listagem de um customer, então, poderia até criar um método específico para listagem, não para trazer apenas um registro, por exemplo. Mas, eu acho que deu para você entender a ideia principal do que eu estou falando.

 

Então, o que nós vamos fazer agora com esse presenter? Primeira coisa, eu vou dar um import chamando ele de to XML, import to XML e agora, vou dar um export default class customer presenter, e vou criar um static to XML, ele quase acertou, mas não acertou. Por quê? Porque eu vou receber um data e aqui eu quero retornar o meu dto, eu quero retornar uma lista desse tipo. Ele acertou, mas não acertou. E agora, o que eu vou fazer? Esse meu dto vai ser um output list customer dto, vamos colocar esse output customer list dto aqui e esse aqui vai retornar uma string no final das contas. Agora, eu vou precisar configurar algumas coisas aqui para me ajudar. Eu vou configurar const XML options para configurar a saída do XML, que é header true, o indent, o new line e o allowEmpty. Agora eu vou fazer o seguinte: const, não vou nem dar const, vou fazer o seguinte: return e esse return eu vou dar um to XML, lembrando que o meu to XML, nesse meu caso, vai me ajudar a retornar esse tipo de coisa, que é a minha função ali para mim. Portanto, eu vou dar o meu to XML, mas aqui, vou retornar o que eu estou querendo. Então, a primeira coisa que eu vou querer, eu vou colocar aqui customers, porque eu quero mostrar que tenho uma lista de customers e agora eu vou ter vários customers dentro dessa minha lista. Ele já está me sugerindo para fazer um map, para eu colocar todos os dados dos meus customers, customer id, name, aí tem o address, number, zip code, a city, o que mais que ele tem que fechar. Assim, com isso, eu já estou conseguindo trazer esse tipo de resultado que estou querendo trazer. Porque agora, quando eu chamar o meu customer presenter, eu vou conseguir executar o método to XML que é esse aqui, para retornar no formato XML.

 

No nosso próximo vídeo, nós vamos fazer essa saída dar certo, mas não só fazer a saída dar certo, vamos voltar nos nossos testes end to end para realmente garantir que ele está cuspindo XML no formato que queremos. Maravilha! Então é isso aí! Um grande abraço e até o nosso próximo vídeo.

## Transcrição

**[00:00]** Bom, pessoal, agora a gente vai colocar a nossa mão na massa, tá? Somente para a gente lembrar o que eu quero fazer. Eu quero, nesse momento, somente para via de exemplo, para que nós possamos entender um pouco essa ideia, o seguinte, eu quero que essa minha API REST, ela possa retornar tanto o JSON quanto o XML. Então nesse caso, o resultado do JSON, eu já tenho que ir meio pronto. Vamos dizer que eu estou aceitando que o mesmo formato de saída do JSON é o mesmo formato do DTO, mas no caso do XML não, eu preciso retornar um XML de alguma forma. Então por conta disso, o que nós vamos fazer agora aqui, meu povo?

**[00:46]** Nós vamos criar um Presenter que retorna essa informação via XML para a gente, legal? Então vamos fazer o seguinte, tá? Eu vou, primeira coisa, instalar esse cara, npm i json2js2xml, esse cara aqui para mim, legal? E também tenho npm i menos d arroba types barra js2xml para nos ajudar aqui com os tipos caso a gente precise fazer alguma tipagem, legal? Agora o que eu vou fazer? Eu estou aqui dentro da pasta API, então eu vou criar uma pasta aqui, chamada de Presenter, Presenters aqui para mim, tá?

**[01:32]** E dentro dessa minha pasta aqui, eu vou criar o meu querido Presenter, tá? Eu vou chamar assim, ó, Customer, opa, opa, vamos lá, Customer.Presenter.ts, lembrando que essa é a listagem de um Customer, né? Então eu poderia até criar método específico para listagem, não para trazer apenas um registro, por exemplo, mas eu acho que deu para você pegar a ideia principal do que eu estou falando. Então, o que nós vamos fazer agora aqui com esse Presenter, galera? Primeira coisa, eu vou dar um import aqui para mim, chamando aqui esse cara de 2xml, aqui ó, que maravilha, meu Copilot me ajudando, tá?

**[02:25]** Import 2xml aqui para mim. E agora eu vou fazer o seguinte, eu vou dar um export, default, class, Customer.Presenter, olha só, e agora aqui eu vou criar um static, tá, 2xml, mas aqui ele quase acertou, mas não acertou, tá? Por quê? Porque eu vou receber um data, e aqui eu quero retornar para mim o meu DTO, tá? Cadê meu DTO, bonitão? Esse DTO aqui, quero retornar uma lista desse tipo, ele acertou, mas não acertou, né? E agora, o que eu vou fazer então? Esse meu DTO vai ser um output, tá?

**[03:12]** ListCustomerDTO aqui para mim, tá? Então vamos colocar esse cara aqui, output, CustomerListDTO aqui para mim. E esse cara aqui vai retornar o quê? Uma string no final das contas, legal? Agora, o que eu vou precisar fazer, galera? Eu vou precisar configurar algumas coisinhas aqui para mim, para me ajudar. O que que é a primeira coisa? Eu vou configurar um cara aqui, const xml options, para configurar a saída do meu xml, que é header true, o indent, o newline e o allowempt aqui para mim, legal? E agora, o que que eu vou fazer? Eu vou colocar o seguinte, eu vou fazer o seguinte, eu vou colocar aqui o meu...

**[04:06]** Eu vou fazer o seguinte, const... Não vou nem dar const, eu vou fazer o seguinte, return, tá? E esse meu return, eu vou dar um true xml aqui para mim. Lembrando que o meu true xml, nesse meu caso, ele vai me ajudar a retornar esse tipo de cara, que é a minha função ali para mim. Então o que que eu vou fazer? Eu vou dar o meu true xml, mas aqui eu vou retornar o cara que eu estou querendo. Então a primeira coisa que eu vou querer, eu vou colocar aqui em customers, dois pontos, porque eu quero mostrar que eu tenho uma lista de customers. E agora eu vou ter vários customers dentro dessa minha lista, legal? Então aqui, o que que ele já está fazendo? Ele já está me sugerindo para eu fazer um map, para eu colocar todos os dados dos meus customers.

**[04:57]** Então vamos lá, customer id, o name, aí tem o address, o number, o zip code, a city, aqui para mim, o que mais que ele tem que fechar, e aqui para mim. Maravilha, galera. Então com isso aqui, eu já estou conseguindo trazer esse tipo de resultado que eu estou querendo trazer, por quê? Porque agora, quando eu chamar o meu customer presenter, eu vou conseguir executar o método true xml, que é esse cara aqui, para quê? Para eu retornar o cara no formato xml. No nosso próximo vídeo, o que que a gente vai fazer? Nós vamos fazer essa saída dar certo, mas não só fazer essa saída dar certo, a gente vai voltá-la nos nossos testes end-to-end, para realmente garantir que ele está cuspindo o xml no formato que a gente quer.

**[05:55]** Maravilha? Então é isso aí, galera. Um grande abraço e até o nosso próximo vídeo.

---

← [Entendendo Presenters](../m07-presenters/f322-m07-a01-entendendo-presenters.md) · [Presenter na prática](../m07-presenters/f322-m07-a03-presenter-na-pratica.md) →
