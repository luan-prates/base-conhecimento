---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "REST e Níveis de Maturidade na prática"
modulo: "Níveis de Maturidade de Richardson"
aula: 3
titulo: "Level 1 - Resources"
duracao: "02:47"
status: transcrita
conteudo_id: 14750
video_id: "f1c88b1d-c079-413b-95ba-fad9aa75584d"
temas: []
---

# Level 1 - Resources

[Full Cycle 4.0](../../00-full-cycle-4.md) › [REST e Níveis de Maturidade na prática](../f406-rest-e-niveis-de-maturidade-na-pratica.md) › [Níveis de Maturidade de Richardson](f406-m04-niveis-de-maturidade-de-richardson.md)

← [Level 0 - The Swamp of Pox](../m04-niveis-de-maturidade-de-richardson/f406-m04-a02-level-0-the-swamp-of-pox.md) · [Level 2 - HTTP Verbs](../m04-niveis-de-maturidade-de-richardson/f406-m04-a04-level-2-http-verbs.md) →

## Transcrição

**[00:00]** Salve, das beleza? Continua nossa saga aqui no nosso curso de REST. Vamos falar agora sobre o nível 1 e ele é fácil de você guardar. Na verdade, eu não quero aquela coisa que você decore, não precisa decorar esses níveis. Você vai aprendendo eles de forma bem fácil, não é complicado de você entender. O nível 0, qual que é a coisa mais básica que a gente tem que fazer em uma API REST? É ter as URIs com um padrão definido. É isso. Nível zero é resources, que são as operações que nós estamos expondo, os recursos. E o Richardson diz, inclusive aqui na apresentação dele, que é engraçado porque em 2008 nós tínhamos um outro cenário de tecnologia e aí ele critica aqui serviços da Amazon e outros serviços, dizendo que eles na verdade não utilizam REST, eles são apenas aí um web service RPC, porque mesmo a Amazon nessa época, poxa, ou nessa época, poxa, ela expunha ali tudo concentrado no endpoint só, como a gente viu na aula anterior, ou não tinha uma variação.

**[01:13]** Então, era muito complicado de você saber o que tinha que ser passado, mesmo se você tivesse uma boa documentação. Então, quando eu tenho muitas URIs, acaba sendo melhor, as pessoas gostam disso, é mais fácil de entender o que está acontecendo eu sei que cada operação vai estar colocada de forma separada no seu devido recurso e olhando aqui para a nossa API, nós temos já preparado essa organização dos recursos. Eu tenho um recurso de Customer, mas eu não deveria ter isso aqui. E aí depois vai acabar exigindo, obviamente, que a gente trabalhe com outros verbos, mas aí já chegaria lá no nível 2.

**[02:04]** Mas a nossa... Por isso que eu falei que a API está estendendo a mãozinha ali para o nível 1, porque é o que a gente vai encontrar mais hoje. Aquele cenário que ele está falando ali era 2008. O REST foi muito difundido. Todo mundo sabe mais ou menos o que é um resource, porque você vê muitas APIs, você pega uma API de alguma empresa, uma API de pagamento, você acaba vendo esse padrão e você acaba se espelhando nisso. Então, meio que por osmose, você acaba fazendo de forma correta, mas no caso é justamente a gente criar as múltiplas URIs, não concentrar tudo num lugar só e ter um padrão, mas a gente vai melhorar isso aqui depois. Show de bola, pessoal. Então, vamos seguir a nossa saga

---

← [Level 0 - The Swamp of Pox](../m04-niveis-de-maturidade-de-richardson/f406-m04-a02-level-0-the-swamp-of-pox.md) · [Level 2 - HTTP Verbs](../m04-niveis-de-maturidade-de-richardson/f406-m04-a04-level-2-http-verbs.md) →
