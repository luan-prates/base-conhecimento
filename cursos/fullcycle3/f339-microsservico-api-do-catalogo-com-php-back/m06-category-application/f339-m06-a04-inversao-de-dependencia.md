---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Microsserviço: API do Catálogo com PHP ( Back-end )"
modulo: "Category Application"
aula: 4
titulo: "Inversão de dependência"
duracao: "04:30"
status: transcrita
conteudo_id: 10879
video_id: "d59af521-fe19-4480-9d38-8868f3e6c759"
temas: []
---

# Inversão de dependência

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Microsserviço: API do Catálogo com PHP ( Back-end )](../f339-microsservico-api-do-catalogo-com-php-back.md) › [Category Application](f339-m06-category-application.md)

← [Criar use case com tdd](../m06-category-application/f339-m06-a03-criar-use-case-com-tdd.md) · [Criar mock do repositório de categoria](../m06-category-application/f339-m06-a05-criar-mock-do-repositorio-de-categoria.md) →

## Transcrição

**[00:00]** Então, na nossa última aula a gente identificou um problema bem grande aqui, que é justamente como a gente vai lidar com esse repositório, como eu disse, ele vai ser uma interface do meu domínio. E o que essa interface define? Ela define exatamente como eu vou retornar meus agregados. Então, hoje a gente tem um único agregado, que é de categoria. Então o que a gente vai fazer? Como ela é respectiva a camada de domínio, a gente vai entrar em categoria, a gente vem aqui no nosso domênio, aí nós temos as nossas entidades, aqui dentro de domínio eu posso criar um novo folder, um novo diretório, chamado repositor, em repositor a gente vai criar a interface que vai dizer exatamente como que eu vou retornar esse carinha daqui. Vamos criar aqui a nossa interface, chamar ele de categoria, repositor, eu vou colocar o sufixo interface, acho que fica mais dinâmico, particularmente eu gosto disso, vamos definir o namespace desse cara, como a interface eu não preciso testar ela nem nada, vou colocar o namespace, o namespace é core, domain, no caso repositor, então interface, vou pegar aqui o nome do arquivo, categoria repositor interface, e o que que eu preciso para lidar com esse domínio?

**[01:20]** Esse domínio, como ele é apenas de leitura, então está bem fácil, então eu vou ter aqui um método, public function, para retornar a única categoria, pode chamar de find1, é importante não colocar find1 em categoria, porque se eu fizesse isso, seguindo o princípio aqui do clean code, isso aqui estaria errado, porque eu teria já, como esse método já está dentro dessa classe, não faz sentido duplicar esse nome, então find1, o que que eu vou receber como parâmetro, vou receber um string, sendo o id da categoria, pode chamar de categoria id, mas lembra que não faz sentido, eu vou receber aqui o id, e o que que eu vou retornar? Eu vou retornar justamente, a nossa entidade, então quando eu utilizar o método find1, é para retornar a nossa entidade, então eu estou dizendo exatamente como é para retornar a nossa agregada, a gente vai ter um outro também chamado findall, eu vou utilizá-lo depois.

**[02:14]** Nesse findall eu posso receber aqui um filter, um opcional, então deixo ele como opcional, dessa forma aqui, poderia deixar um valor de full, aí fica do critério, e o PHP infelizmente não me permite falar que eu vou receber um array de categorias, isso aqui não é possível, eu até posso trabalhar depois com notations para validar e tudo mais, mas infelizmente o PHP ainda não tem esse recurso, podia falar assim, é um array de categorias, seria maravilhoso se tivesse isso, mas não tem, então, aqui, por hora eu vou deixar simplesmente que vai retornar um array, aí eu posso até adicionar um comentário aqui, por enquanto, para falar que retorna um array de categorias, ou poderia falar que é um array de std, eu poderia até retornar aqui uma interface, porque aí eu obrigaria ainda mais, enfim, vou retornar aqui um array de, até agora, perfeito?

**[03:19]** Então agora a gente tem a nossa interface, e com essa interface eu consigo aplicar agora o conceito de inversão de dependência, então com essa interface em mão, eu posso vir aqui no nosso construtor, e já está ela, então, até agora, repositor interface, perfeito? Então aqui está tudo certo, a gente tem que trabalhar aqui nesse teste, então vamos trabalhar nesse teste aqui, aí nesse teste, agora como que eu faço? Eu poderia criar, como eu disse, um repositório em memória, que implementa essa interface, que faria certo, até mesmo para o nosso teste que está bem coerente com o nosso usekeys, ele tem que ser, seria uma dinâmica, ou eu posso criar um mock, ou seja, eu vou mockar essa interface, sem exatamente saber quem vai implementar essa interface, para mim não importa como a camada de infra vai lidar com isso, o que importa para mim é que ela implementou essa interface e deva ser usada exatamente como eu preciso, é isso que me importa, então na próxima aula a gente cria justamente esse mock do nosso repositório, e vai verificar também se ele retornou, ou seja, se chamou os métodos corretos e tudo mais, então é isso aí, e bora para a nossa próxima aula.

---

← [Criar use case com tdd](../m06-category-application/f339-m06-a03-criar-use-case-com-tdd.md) · [Criar mock do repositório de categoria](../m06-category-application/f339-m06-a05-criar-mock-do-repositorio-de-categoria.md) →
