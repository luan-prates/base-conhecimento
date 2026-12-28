---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Fundamentos da arquitetura de software"
modulo: "Resiliência"
aula: 4
titulo: "Rate limit"
duracao: "06:04"
status: transcrita
conteudo_id: 7490
video_id: "fb981642-86e4-40f2-82b3-526279c3521b"
temas: []
---

# Rate limit

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Fundamentos da arquitetura de software](../f315-fundamentos-da-arquitetura-de-software.md) › [Resiliência](f315-m05-resiliencia.md)

← [Health check](../m05-resiliencia/f315-m05-a03-health-check.md) · [Circuit breaker](../m05-resiliencia/f315-m05-a05-circuit-breaker.md) →

## Transcrição revisada pela plataforma

Agora, continuando com as nossas estratégias para proteger e ser protegido, quando estamos falando em resiliência nós precisamos falar sobre rate limiting. O que ele faz no final das contas? O rate limiting protege o seu sistema baseado no que ele foi projetado para suportar. Então, o que isso significa? Normalmente, quando você vai subir um sistema no ar é preciso ter uma ideia de quanto esse sistema irá aguentar de requisições. Se você não tem essa ideia, eu recomendo que tenha; se não sabe como ter, eu recomendo que faça um teste de stress. Veja quanto de orçamento a empresa está liberando em relação a quantidade de máquinas. O grande ponto é que você tem que saber o limite que o seu sistema aguenta, se não souber o limite que o seu sistema está aguentando, a coisa ficará um pouco complicada, porque você vai descobrir só na hora que der errado. E é por conta disso que podemos trabalhar com rate limit, mas o que o rate limit faz no final das contas? Você consegue proteger o sistema baseado naquilo que ele foi projetado. Portanto, se esse sistema consegue responder 100 requisições por segundo, essa é a regra que você vai trabalhar, esse é o número que você precisa trabalhar. Aí o que acontece? No rate limit você vai falar o seguinte: olha, esse meu sistema aguenta 100 requisições por segundo, se passar de 100 requisições por segundo eu já retorno a 500 e acabou. Então, perceba que ele vai conseguir entregar com qualidade ou um nível de qualidade mínima que você colocou, e falando: é até aqui que eu aguento, acima disso, vou começar a capotar e vou atrapalhar todo mundo. Assim, eu barro as requisições que venham acima desse limite para mim.

 

O grande ponto é que não é tão simples fazer isso, pois, se fizer de uma forma genérica, pode acontecer que você esteja atrapalhando os sistemas que são realmente importantes na sua empresa. Vamos imaginar o seguinte, você tem um cliente que vai utilizar uma API sua, esse seu cliente normalmente faz 50 requisições por segundo, ou seja, ele tem metade do que você normalmente consegue prover. O que acontece no meio dessa história? Você tem diversos outros sistemas que não têm tanta prioridade, são sistemas que se estiverem fora do ar, não traz um nível alto de criticidade para o seu negócio. E o que acontece? O Pedrinho, seu melhor amigo, está em outra squad, em um outro time, e o Pedrinho vai fazer uma consulta no seu sistema e esqueceu um loop ligado. O que ocorre? Esse sistema do Pedrinho, que não tem tanta importância, vai começar a fazer pelo menos 100 requisições no seu sistema, já aquele sistema do Zezinho que é muito importante não irá conseguir acessar. Por quê? Porque tem um rate limit permitindo somente 100 requisições por segundo, olha só que loucura. Então você está dando prioridade para um sistema que não é tão crítico para o negócio e está deixando de fora um sistema que tem um nível de criticidade muito alto. Portanto, você consegue gerar preferências quando está trabalhando com rate limit por cliente. Logo, eu posso falar o seguinte: olha só, esse sistema tem pelo menos 60 requisições por segundo que ele pode realizar e o Pedrinho que não tem tanta importância e outros, tem 40. E o que acontece? Por mais que os outros bombardeiem esse seu sistema, eles nunca vão conseguir passar do limite que afeta o sistema principal, que realmente precisa utilizar aquele seu sistema de uma forma prioritária. Então, com o rate limit é super importante não apenas colocar o limite, mas sim, colocar um limite programado por tipo de client, por preferência, por prioridade que deseja trabalhar. Assim, evita que partes e sistemas críticos não fiquem na mão quando eles dependem de você.

 

Da mesma forma vamos falar sobre algo super importante, que é o circuit breaker, e a gente vai ver isso no nosso próximo vídeo.

## Transcrição

**[00:00]** Olá pessoal, tudo bem? Agora, continuando com as nossas estratégias para proteger e ser protegido quando a gente está falando em resiliência, nós vamos falar sobre Rate Limiting, legal? O que esse camarada faz no final das contas? Vamos lá! O Rate Limiting vai fazer o seguinte, ele vai proteger o seu sistema baseado no que ele foi projetado para suportar. Então, o que isso significa? Normalmente, quando você vai subir um sistema no ar, você vai ter uma ideia de quanto esse sistema vai aguentar de requisições. E se você não tem essa ideia, eu recomendo que você tenha.

**[00:48]** E se você não sabe como ter, eu recomendo que você faça um teste de stress, veja quanto de orçamento que a empresa está liberando para você em relação a quantidade de máquinas. O grande ponto é que você tem que saber o limite que o seu sistema aguenta. Se você não souber o limite que o seu sistema está aguentando, a coisa vai ficar um pouco complicada, porque se você não sabe o limite, você vai saber só na hora que o negócio dá ruim. E é por conta disso que a gente pode trabalhar com o Rate Limiting. O que o Rate Limiting faz no final das contas? Você consegue proteger o sistema baseado naquilo que ele foi projetado. Então, se esse sistema consegue responder 100 requisições por segundo, essa é a regra que você vai trabalhar.

**[01:39]** É esse número que você vai trabalhar. Aí o que acontece? No Rate Limiting, você vai falar o seguinte, olha, esse meu sistema aguenta 100 requisições por segundo. Se passar de 100 requisições por segundo, eu já retorno, sei lá, 500. E acabou. Então perceba que ele vai conseguir entregar com qualidade, ou o nível de qualidade mínima que você colocou. E falando, é até aqui que eu aguento. Acima disso, eu vou começar a capotar e eu vou atrapalhar todo mundo. Então eu barro as requisições que venham acima desse limite pra mim. O grande ponto é que não é tão simples fazer isso.

**[02:25]** Porque o que acontece? Se você faz isso de uma forma genérica, pode acontecer que você esteja atrapalhando sistemas que são realmente importantes na sua empresa. Vamos imaginar o seguinte, tá? Vamos imaginar o seguinte. Vamos imaginar que você tem um cliente que vai utilizar uma API sua. Esse seu cliente, ele normalmente faz 50 requisições por segundo. Ou seja, ele tem metade do que você normalmente consegue prover. Legal? E aí o que acontece aí no meio dessa história?

**[03:10]** Aí você tem diversos outros sistemas que nem tem tanta prioridade ali. São sisteminhas periféricos. São sistemas ali que não fazem... Se eles estiverem fora do ar, não traz um nível alto de criticidade pro seu negócio. E aí o que acontece? O Pedrinho, seu amigo, seu melhor amigo, tá numa outra squad lá num outro time e o Pedrinho vai fazer uma consulta no seu sistema e ele esqueceu um loop ligado. Aí o que acontece? Esse sistema do Pedrinho, que nem tem tanta importância, ele vai começar a fazer 100 requisições. Pelo menos 100 requisições no seu sistema.

**[03:56]** E aquele sistema do Zezinho, que é muito importante, não vai conseguir acessar. Por quê? Porque tem um rate limit permitindo somente 100 requisições por segundo. Olha só que loucura, galera. Então você tá dando prioridade pra um sistema que nem tem tanta... Não é nem tão crítico pro negócio e você tá deixando de fora um sistema que tem um nível de criticidade muito alto. Então por conta disso, você consegue gerar preferências, quando você tá trabalhando com rate limit, por clientes. Então eu posso falar o seguinte, olha só. O negócio é o seguinte. Esse cara aqui, ele tem pelo menos 60 requisições por segundo que ele pode realizar.

**[04:51]** 60 requisições por segundo. E o Pedrinho lá, que não tem tanta importância, e outros caras tem 40. Então o que acontece? Por mais que os outros caras bombardeiem esse seu sistema, eles nunca vão conseguir passar do limite que vai afetar o sistema principal que realmente precisa utilizar aquele seu sistema de uma forma prioritária. Então você, com o rate limit, é super importante não apenas colocar rate limit, mas sim colocar o quê? Um limite programado por tipo de client.

**[05:38]** Por preferência, por prioridade que você quer trabalhar. Legal? Assim você evita que partes de sistemas críticos não fiquem na mão quando eles dependem de você. Legal? Da mesma forma, a gente vai falar sobre um outro camarada super importante, que é o Circuit Breaker. E a gente vai ver isso no nosso próximo vídeo.

---

← [Health check](../m05-resiliencia/f315-m05-a03-health-check.md) · [Circuit breaker](../m05-resiliencia/f315-m05-a05-circuit-breaker.md) →
