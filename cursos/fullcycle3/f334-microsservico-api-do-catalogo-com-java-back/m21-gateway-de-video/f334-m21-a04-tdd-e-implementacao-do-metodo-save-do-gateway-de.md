---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com Java ( Back-end )"
modulo: "Gateway de video"
aula: 4
titulo: "TDD e implementação do método save do gateway de video"
duracao: "08:59"
status: transcrita
conteudo_id: 12675
video_id: "6b1c6ba5-4a14-47ee-b017-e783230b2b09"
temas: []
---

# TDD e implementação do método save do gateway de video

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com Java ( Back-end )](../f334-microsservico-api-do-catalogo-com-java-back.md) › [Gateway de video](f334-m21-gateway-de-video.md)

← [Criando a implementação do gateway de video](../m21-gateway-de-video/f334-m21-a03-criando-a-implementacao-do-gateway-de-video.md) · [TDD e implementação do método delete do gateway de video](../m21-gateway-de-video/f334-m21-a05-tdd-e-implementacao-do-metodo-delete-do-gateway.md) →

## Transcrição

**[00:00]** Olá pessoal tudo bem? Sejam todos muito bem vindos a mais uma aula e bom nessa aula a gente vai fazer o teste e se der tempo a implementação do método save do nosso Elasticsearch Gateway. Então bora lá igual a gente fez para ser mais produtivo igual fizemos para os demais, a gente vai fazer o seguinte vamos começar aqui criando um pacote novo nos testes, na verdade eu vou até utilizar a IDE para criar um teste aqui direto, então ela já criou para a gente o teste, e aqui eu vou pegar o create, ou até posso pegar a sua estrutura inicial e já trazer pra cá a diferença que a gente quer o vídeo elástico e search gateway então ele é o e aqui é o vídeo-repository vídeo-repository estendendo de abstract elasticsearch-test beleza, agora vamos lá e vamos pegar aqui o given-active bom, ele só tem dois cenários aqui de save.

**[01:29]** Então vamos trazer esse carinha aqui mesmo. Talvez até a gente consiga... Deixa eu ver se o teste de criar... Cadê? Vídeo. Save. Deixa eu ver se ele é mais útil pra gente vídeo gateway, ó talvez ele seja mais útil aqui pra gente então pera aí deixa eu pegar esse cara e vou substituir aqui beleza, given values input when call saved should persisted. Beleza, então estamos construindo aqui o input completo, datas, cast members, beleza. A gente vai tirar esse mock aqui. O input, na verdade, ele vai ser um vídeo.

**[02:21]** Vídeo with, né, tudo isso aqui. Diz vídeo gateway, save, beleza, a gente podeifica que é 0 a gente verifica depois que é 1 beleza verificamos a resposta o id e na verdade a gente vai utilizar o actual vídeo o actual output na verdade a gente vai utilizar o actual video opa, o actual output na verdade é o seguinte dis.videorepository.findbyid é... cadê? expectedid.get beleza, hum... cadê? o expectedid a gente tá construindo com esse cara, tá bom .get Beleza. Cadê o xpcd da rede?

**[03:25]** A gente tá construindo com esse cara. Tá bom. created-jet. A resposta, na verdade, é... actual-video... Ah tá. É esse cara aqui.toString. Vamos comparar ele com essa string. .get-value. .getValue .getName e o resto é isso mesmo e a gente pode até comparar a gente pode fazer até aquela comparação marota, então assert ao invés de comparar esses dois aqui a gente pode comparar que a resposta é o mesmo objeto que está entrando. Então, actual, assert equals actual output e vídeo.

**[04:12]** Cadê? Input, na verdade. Ou seja, a resposta que está saindo é o mesmo da entrada. E aí depois a gente verifica cada um dos dados persistidos aqui. Então, vamos lá. Vamos executar o nosso teste. Assim, dessa forma a gente garante que todos os dados estão sendo persistidos corretamente. Opa, alguma coisa falhou aqui. porque a gente tá com ele de pé aqui deixa eu dar um stop também beleza agora sim então vamos parar e vamos rodar de novo.

**[05:07]** Como o Elasticsearch estava rodando, ele não ia conseguir possivelmente executar. Opa, alguma coisa... Save... Ah, claro! É óbvio, né? A gente ainda não tem a implementação. Então já vamos fazer aqui a implementação. Vamos devolver o vídeo. diz.video-repository.save video-document.from-video beleza então agora passou paralelo a isso, vamos fazer um teste paralelo não, é em sequência vamos fazer um teste valid given minimal input when call save will persist, ou seja, vamos pegar o mínimo do mínimo pra enviar aqui pra ele, então eu vou até ir lá no nosso vídeo graphic que é o controller test, porque lá a gente fez justamente esse cara e o mínimo do mínimo era given input when call save era isso aqui E o mínimo do mínimo era... given input when call save...

**[06:46]** era isso aqui. Esse era o mínimo do mínimo. Então... launch... launched year.of... var... Deixa eu usar o mesmo nome aqui o mesmo nome e aqui ó, esse cara rating created jet é, tá usando tô usando o conceito dos dates aqui né então vamos seguir com o date, var, var, var, beleza, e aqui é date, date, tá bom, agora vamos executar esse teste, então a gente garante aqui com o mínimo necessário para funcionar.

**[07:47]** Em cima a gente está salvando como... Eu vou salvar aqui como true, na verdade. Beleza, o mínimo também passou. Então, é isso, né? Mudei para true. Vamos só por desencargo rodar os dois testes novo mas é isso inclusive até poderia ser um único teste só tá só com parametrais e test e csv input, esses caras não, teria que ser tudo, tudo isso aqui viria por parâmetro, e você consegue brincar com as várias variações, é possível também, na verdade fica bem elegante, mas tem esse trampinho de você gerar um CSV e fica tudo por vírgula, vírgula, vírgula como é bastante parâmetro pode deixar bem confuso que é cada coisa ali mas é uma opção então os testes passaram corretamente vejo vocês na próxima aula

---

← [Criando a implementação do gateway de video](../m21-gateway-de-video/f334-m21-a03-criando-a-implementacao-do-gateway-de-video.md) · [TDD e implementação do método delete do gateway de video](../m21-gateway-de-video/f334-m21-a05-tdd-e-implementacao-do-metodo-delete-do-gateway.md) →
