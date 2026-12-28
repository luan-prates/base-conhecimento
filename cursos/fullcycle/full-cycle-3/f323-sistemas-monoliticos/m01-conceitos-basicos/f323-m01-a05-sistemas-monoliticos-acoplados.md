---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Sistemas monolíticos"
modulo: "Conceitos básicos"
aula: 5
titulo: "Sistemas monolíticos acoplados"
duracao: "07:49"
status: transcrita
conteudo_id: 8372
video_id: "1a3fe160-d154-496f-9ac8-7a467ce3d77e"
temas: []
---

# Sistemas monolíticos acoplados

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Sistemas monolíticos](../f323-sistemas-monoliticos.md) › [Conceitos básicos](f323-m01-conceitos-basicos.md)

← [Tipos de monolitos](../m01-conceitos-basicos/f323-m01-a04-tipos-de-monolitos.md) · [Sistemas monolíticos modulares](../m01-conceitos-basicos/f323-m01-a06-sistemas-monoliticos-modulares.md) →

## Transcrição

**[00:00]** Bom pessoal, no vídeo anterior a gente falou sobre os tipos de monolitos e os monolitos single process, basicamente o cara que é de alto acoplamento, o modular e o modular com banco de dados segregado. Vamos falar sobre esse algo, esse camarada aqui, mas antes da gente pensar, vamos refletir aqui comigo. Vamos pensar em um sistema que ao longo prazo as coisas vão mudando, as coisas vão aparecendo. Na perspectiva de uma entidade chamada user, vamos imaginar que você cria lá o seu user.class, o seu user.java que você vai criar, o seu user.go, não interessa qual a linguagem de programação.

**[00:53]** Vamos pensar o seguinte, eu tenho o meu user aqui pra mim, esse meu user ele vai ter relacionamentos com tanta coisa que vai acontecer no meu sistema, olha só que interessante, eu vou ter meus dados pessoais, ou seja, os dados do user, os endereços cadastrados no user, os cartões de crédito desse user, os tickets de suporte que esse user foi abrindo pra mim conforme ele foi tendo problemas, as compras que esse cara realizou, carrinho abandonado, antes do cara realizar a compra ele acessou o carrinho, deixou o carrinho pra depois, as devoluções de algo que ele pediu, financiamento que ele fez pra realizar uma compra, as indicações que ele fez pra gente, pra outros usuários poderem contratar, reclamações que esse cara fez, entrou lá no 0800, no sistema lá do site e preencheu uma reclamação lá no ombudsman e etc.

**[01:54]** Olha só que interessante, esse user ainda assim, a gente precisa mandar e-mail marketing pra ele, a gente cria uma campanha pra ele participar, ele pode favoritar agora os produtos dele que ele acha interessante, ele pode participar de uma lista de casamento, sabe quando você tá num e-commerce e fala, olha participe da minha lista de casamento e dá um presente pra mim, ele pode ser tanto participante quanto ele pode ter a sua própria lista de casamento, aí eu quero obviamente auditar cada vez mais meu sistema, então eu quero guardar o histórico de login desse usuário, eu quero ter a lista de preferência de e-mails desse cara, eu quero as avaliações de produto desse cara, esse cara vai ter um CRM pra gente conseguir gerenciar as relações com ele, vão ter as propostas, às vezes o cara vai querer comprar casa pela internet basicamente, com tantos itens que às vezes a gente quer dar um desconto, então a gente pode mandar uma proposta mais personalizada pra ele e daí de repente a gente tem algum produto que é um leilão no nosso site que a gente tem que dar lance e a gente tem também uma política de pontos.

**[03:10]** Galera, se você olhar bem pra isso, olha quanta coisa a gente tem atrelado ao nosso user, se você é uma pessoa que adora pensar em banco de dados e adora pensar em ORM, você já deve estar imaginando ali né, aquela entidade user com as many endereços, as one dados pessoais, as many cartão de crédito, as many ticket de suporte, as many compras né. Então olha só como é que esse negócio vai ficando gigante, eu não sei você, mas eu já desenvolvi sistemas que a minha entidade ela era tão grande, mas tão grande porque tinha tanta coisa ali no meu sistema, e não é culpa minha, porque o sistema ele é grande mesmo galera, a gente tem sistemas muito mais muito mais muito maiores do que eu acabei de mostrar, mas olha só que interessante, cada um desses itens que eu fui falando pra vocês são coisas que o sistema já não nasceu com todos esses itens, primeiro eu criei uma lojinha, aí eu tenho os dados pessoais, o cara cadastra o endereço, bota o cartão de crédito, fez as suas compras ali, depois começou a ter reclamação, vamos botar um sistema de ticket pro cara abrir, vamos melhorar, vamos botar financiamento, agora a gente percebeu que a gente tem que vender mais, vamos botar um sistema que envia e-mail pro cara.

**[04:45]** Então olha só, as coisas elas vão crescendo dessa forma, o sistema ele não nasceu desse jeito, os itens foram entrando, mas o grande ponto é que conforme você for adicionando todas essas coisas no sistema, não interessa, por melhor que você seja um ótimo arquiteto de software, vamos dizer assim, meu, ainda tudo que você queira fazer, ainda assim, tudo isso tem relação com o famoso nosso user, e quando você começa a perceber tá tudo grudado e a gente não escapa disso, e é isso aí que acaba acontecendo com a gente, quando a gente tá trabalhando com sistemas monolíticos, muita gente acaba falando entre aspas mal, porque realmente fica caótico você gerenciar, já pensou você gerenciar uma entidade ali com 50 atributos, com um trilhão de relações, realmente é caótico, e a coisa não nasceu caótica, ela ficou caótica e vai piorando até que chega um momento que você fala, vamos quebrar pra microserviços, é isso que acontece com muita gente e eu acho que talvez já possa ter acontecido contigo, a nossa ideia é, como que eu posso evitar esse tipo de coisa, então quais são os principais problemas, não existe contexto, tudo faz parte de tudo, a gente tem as entidades que elas tem um relacionamento com tudo, a nossa entidade de user se relaciona com tudo, não há divisão, tudo faz parte de tudo

**[06:32]** e é tudo grudado com tudo, legal? E quando a gente começa a ter esse tipo de situação, a gente começa a ter efeitos colaterais que realmente não são nem um pouco desejáveis, eu não sei se você em algum momento já passou por alguma situação que você mexeu num lugar do sistema e deu pau na outra, eu arrumei o carrinho de compras que o usuário ia comprar e deu pau no ticket de suporte, porque que isso acontece? Porque tudo está extremamente grudado, legal? Então o que a gente precisa fazer, evitar isso, agora Wesley, falar é fácil, é realmente fácil, depois que o sistema deu ruim, depois que tem milhares de horas de desenvolvimento te olhar e meter o pau no trabalho dos outros, isso é fácil, o duro é, como resolver esse tipo de problema para evitar que o seu sistema chegue exatamente nesse ponto, e é por conta disso que no próximo vídeo a gente vai entender algumas abordagens que você vai ver que vai começar a fazer um pouquinho mais de sentido, beleza?

**[07:47]** Então vamos nessa!

---

← [Tipos de monolitos](../m01-conceitos-basicos/f323-m01-a04-tipos-de-monolitos.md) · [Sistemas monolíticos modulares](../m01-conceitos-basicos/f323-m01-a06-sistemas-monoliticos-modulares.md) →
