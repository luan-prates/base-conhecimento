---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Store Catalog"
aula: 9
titulo: "Implementando FindAll no ProductRepository"
duracao: "08:11"
status: transcrita
conteudo_id: 8621
video_id: "9f89c7d4-a601-4080-9ac9-0b42e7d04ebe"
temas: []
---

# Implementando FindAll no ProductRepository

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Store Catalog](f323-m05-store-catalog.md)

← [Criando testes para ProductRepository](../m05-store-catalog/f323-m05-a08-criando-testes-para-productrepository.md) · [Testando UseCase FindProduct](../m05-store-catalog/f323-m05-a10-testando-usecase-findproduct.md) →

## Transcrição

**[00:00]** Bom pessoal, agora que nós já temos a ideia do teste, de como que a gente quer, eu vou criar o meu repository aqui, então vou chamar aqui de product.repository.ts, legal? E esse nosso product.repository.ts é um cara bem simples, export default class product repository, implements product gateway, que é esse gateway aqui, legal? E esse nosso gateway, vamos fazer ele importar os métodos que a gente precisa, a gente precisa de um find e um find all, por enquanto o find vai ficar sem implementação, a gente está interessado é no find all, legal?

**[00:58]** O find all, no final das contas, ele vai retornar esse product entity aqui, somente para não gerar nenhuma confusão com o product, ou poderia colocar retornar product, dessa forma, mas daí ele pode confundir, então vamos deixar product entity mesmo, o nome que ele colocou. Bom, primeira coisa que a gente tem que fazer aqui no find all, ele vai ser um async, e a gente vai fazer uma busca no final das contas, que vai ser o seguinte, vamos pensar, eu vou ter que ter um products, onde realmente ele vai chamar o model para fazer o find all, então vou colocar assim, const products é igual a await product model ponto find all, é esse cara aqui que a gente precisa agora, legal?

**[02:02]** E agora, o que está acontecendo, eu vou ter que fazer um map para ele sair gerando entidades de product para a gente, para que nós possamos retornar o resultado, legal? Então eu vou fazer o seguinte, eu vou dar um return products ponto map, e agora ele vai retornar dessa forma aqui para mim, será que é isso? Não necessariamente, return, espera um pouquinho, o copilot não me ajudou galera, então vamos lá, vamos resolver essa parada de novo, eu vou ter um return products ponto map product, até então aqui está ok, depois disso eu vou criar um novo product, new product, que é esse cara aqui, tendo que esse new product, ele vai ter um product com um id, e esse id é o nosso new id aqui, esse id é esse cara aqui, e depois a gente vai ter name products ponto name, description description, sales price é igual a sales price, aqui para a gente, perfeito, e depois nós vamos ter esse cara aqui, vamos ver o que esse cara está reclamando aqui gente, vamos ver, return products, new product aqui para mim, vamos

**[03:49]** ver, eu estou retornando um product entity, que é esse cara aqui, é rolo aqui das importações galera, eu vou colocar aqui só product, tirar esse product entity aqui, já começa a ficar melhor, vou colocar esse product como product aqui também, para ele não reclamar comigo, e vamos ver o que está rolando, terminou, hum, eu acho que está faltando mais um cara aqui talvez, galera eu vou ser bem honesto aqui com vocês, eu vou ser bem honesto, eu odeio quando essas coisas acontecem, ele vai retornar um promise de product, que é uma lista de product, essa lista de product está aqui, e esse cara está aqui, vamos ver, e esse cara está aqui, então vamos lá, product, abro esse cara, ah, esse cara não

**[05:40]** existe aqui, e esse cara não existe aqui, e esse cara não existe aqui, é isso aí meu povo, prontinho, demorou mas foi, então estamos aqui com o nosso product, então a gente está retornando um array de product aqui pra gente, e com esses product, em tese esse camarada vai funcionar, então vamos aqui no nosso teste, vamos importar esse cara aqui, e vamos ver se esse cara passa, tem que passar, vamos lá, npm test, espero que não tenha um erro de sintaxe, aquilo que a gente fez, opa falhou, e ele está falando que o ID desse cara ele espera que seja 1, então vamos ver porque que ele está esperando 1, e esse cara não veio o valor que deveria vir, a gente retornou o ID bonitinho pra ele, e esse ID é id.id galera, porque é um velho object, lembra, então vamos ver se vai rolar, deu pau no 2, porque o 2 é a mesma coisa, vamos aqui, agora tem que funcionar meu povo, show

**[07:29]** de bola, tomamos um coro galera, tem que assumir pra vocês, mas foi, mas funcionou, toda vez que tem esses maps com produtos que gera e que tem velho object dentro acaba ficando meio complexo, tem hora que dá vontade de meter um for no meio dessa história, mas foi que foi galera, então a gente já tem esse nosso cara aqui funcionando, próximo vídeo o que a gente vai ter que fazer é criar outro use case que é o find, não é o find all, então a gente vai trabalhar em cima desse outro use case, maravilha, um grande abraço, tudo de bom e até o nosso próximo vídeo.

---

← [Criando testes para ProductRepository](../m05-store-catalog/f323-m05-a08-criando-testes-para-productrepository.md) · [Testando UseCase FindProduct](../m05-store-catalog/f323-m05-a10-testando-usecase-findproduct.md) →
