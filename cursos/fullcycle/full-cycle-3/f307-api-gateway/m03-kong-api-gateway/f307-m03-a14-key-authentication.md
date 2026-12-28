---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway"
modulo: "Kong API Gateway"
aula: 14
titulo: "Key authentication"
duracao: "06:27"
status: transcrita
conteudo_id: 8399
video_id: "681c269b-82bb-4892-9bdd-9a7bed3dfcdc"
temas: []
---

# Key authentication

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway](../f307-api-gateway.md) › [Kong API Gateway](f307-m03-kong-api-gateway.md)

← [Basic auth](../m03-kong-api-gateway/f307-m03-a13-basic-auth.md) · [Características não funcionais](../m04-decisoes-na-escolha-do-api-gateway/f307-m04-a01-caracteristicas-nao-funcionais.md) →

## Transcrição

**[00:00]** Bom, pessoal, voltando aqui às nossas configurações de plugins utilizando consumidores, a gente viu um pouco sobre o Basic Authentication, agora a gente vai usar um modelo também bastante conhecido chamado de Key Authentication. Na verdade, o Key Authentication, quando a gente fala desse modelo, é com que o cliente envia alguma chave de autenticação. Em geral, essa chave de autenticação fica no header, no API Key, eu acho que é muito comum você ver em algumas APIs, por exemplo, se você quiser chamar essa API, utiliza essa chave xipikeyx. Então esse modelo de segurança, basicamente, é com que você informa uma chave e o cliente consiga falar se essa chave está apta ou não para chamar a minha aplicação.

**[00:56]** Em geral, esse tipo de chave é utilizada por serviços, por exemplo, eu tenho uma API de apostas, eu criei lá, vamos dar uma olhada aqui no meu consumidor, eu criei o meu app de apostas lá e ele tem uma credencial de chave API Key aqui, está cadastrado aqui. Então, perceba que aqui já não é o usuário final da aplicação, é o usuário serviço, como que ele pode fazer a autenticação para o usuário e para o serviço, nesse caso aqui é de serviço. Então vamos lá fazer a configuração dessa chave, agora se a gente olhar, deixa eu pegar o serviço aqui, vamos ver os plugins, eu removi o plugin de Basic Authentication, eu vou adicionar o novo plugin de KeyAuth, beleza, então eu quero aqui a chave API Key, não quero identificar o consumidor, não quero esconder a chave, eu quero aqui esconder, não esconder na verdade aqui, e essa chave ela só vai vir no header, ela poderia vir no query ou no body, mas eu quero que ela venha no header, então eu venho aqui, adicionei o plugin e beleza, tecnicamente eu tenho uma proteção da minha API por chave, vamos ver se isso é verdade, eu estou aqui tomando um autorizer, porque eu não enviei a chave, eu não tenho mais o modelo de Basic Authentication, mas eu tenho o modelo de chave, e como eu não enviei a chave, eu não tenho acesso a esse endpoint simples assim.

**[02:35]** Vamos lá, eu vou marcar, lembra que API Key, se a gente olhar aqui no meu plugin, eu coloquei aqui a API Key, então como a gente vai identificar o valor desse header, ver se tem no banco de dados dele uma chave, e como eu cheguei nesse valor aqui, porque lembra, eu criei meu app de apostas e criei uma credencial para ele aqui de API Key, se a gente olhar aqui, Y6, que é essa chave, eu poderia ter outra chave, vocês podem depois daqui a pouco criar uma nova chave, então vamos ver lá se está funcionando, opa, funcionou, eu consegui fazer a chamada da minha API usando uma API Key, se eu trocar ou colocar um valor qualquer aqui, eu vou tomar um autorizer, porque de novo, eu não tenho acesso, porque isso daqui não está no banco de dados do Kong, ele não consegue identificar como um consumidor, se não é um consumidor, eu coloquei o modelo de autenticação Key, não é um consumidor, não é para acessar minha API, então ele está trabalhando certinho, vamos aqui criar uma nova, um novo consumidor, por exemplo, a gente decidiu que a gente vai ter um outro app de, por exemplo, de Randle, apostas aleatórias, vamos fazer uma, apostas aleatórias, um novo app, ele também, ele vai ser um, a gente colocou como app, até aí, vamos dar uma olhada, app, isso, beleza, vocês podem ver, meus usuários de apostas aleatórias, a minha

**[04:20]** app de apostas aleatórias, ela não tem nenhuma Key, então eu não vou conseguir chamar aquela aplicação, uma outra app não tem, e vamos criar uma Key para ela, vamos criar aqui, a gente pega aqui, a nova Key da outra app, vamos ver se vai funcionar, então, está funcionando, eu estou conseguindo chamar a minha API usando uma outra app, que é a app de apostas aleatórias, e eu também tenho um consumer da app de apostas, que é outra credencial, se a gente for olhar, vou chamar aqui, e tudo está dando certo, e eu fiz o controle de chaves para a minha API.

**[05:08]** Pessoal, vale a pena lembrar que esse também é um modelo primário de segurança, eu recomendo sempre usar o Altium ou o OpenID Connect, que é um modelo mais adequado, que utiliza tokens, e que não tem algum segredo, ou por exemplo, o Password, ou aqui, nesse caso aqui, então eu recomendo usar o Altium, mas esse é um modelo de novo, se eu não tenho nenhuma segurança na minha API, esse pode ser um modelo primário para você começar a trabalhar com segurança na sua API, aqui voltado para clientes, serviços da sua API. Veja como é simples, a gente fez configuração de usuário, no vídeo anterior a gente fez uma configuração de base, que é alta, bastante simples, agora a gente fez uma configuração de key, bastante simples, e veja como a gente adicionou segurança à nossa API, sem colocar nenhum código no nosso serviço, a gente trabalhou isso 100% na camada do API Gauge.

**[06:08]** Então pessoal, é isso que a gente tinha para falar sobre segurança, utilizando TIGs, espero ver vocês na próxima aula, que a gente vai falar um pouco de como aplicar o HitLimit, usando agora a ideia de consumidores. Então, até lá.

---

← [Basic auth](../m03-kong-api-gateway/f307-m03-a13-basic-auth.md) · [Características não funcionais](../m04-decisoes-na-escolha-do-api-gateway/f307-m04-a01-caracteristicas-nao-funcionais.md) →
