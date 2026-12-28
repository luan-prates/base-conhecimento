---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "Introdução a OpenTelemetry"
modulo: "Open Telemetry"
aula: 4
titulo: "Revisitando observabilidade"
duracao: "06:52"
status: transcrita
conteudo_id: 9809
video_id: "fa42ef4c-a20e-47a6-9487-9fc97398a9db"
temas: []
---

# Revisitando observabilidade

[Full Cycle 3.0](../../00-full-cycle-3.md) › [Introdução a OpenTelemetry](../f310-introducao-a-opentelemetry.md) › [Open Telemetry](f310-m01-open-telemetry.md)

← [Agenda](../m01-open-telemetry/f310-m01-a03-agenda.md) · [Centralização e customização de telemetria](../m01-open-telemetry/f310-m01-a05-centralizacao-e-customizacao-de-telemetria.md) →

## Transcrição

**[00:00]** Bom, pessoal, nesse vídeo eu quero falar um pouco sobre o contexto que a gente está vivendo em relação a esse mundo que a cada dia mais precisa de dados para garantir que as nossas aplicações são resilientes, para garantir que nós possamos pegar erro, que a gente possa ter auditoria, que a gente consiga acessar em tempo real métricas de resources e também métricas de negócio e também ao mesmo tempo que nós possamos ter tracing, ou seja, ter rastreabilidade em nossas aplicações. Então, como que funciona, como que é o contexto hoje aqui, pessoal? A grande pegada é que nos dias de hoje não tem como a gente não falar mais sobre observabilidade. Observabilidade é um dos pontos mais importantes e eu vou dizer uma coisa, tá, pessoal? Às vezes o custo, tô falando o custo inclusive de grana, pra você ter uma observabilidade decente no seu sistema, às vezes pode custar, sei lá, dois quintos, sei lá, do custo total da sua aplicação, pra você ver como que isso é importante.

**[01:14]** É a mesma coisa que você gasta, por exemplo, para construir um avião e o custo para desenvolver o painel do avião para você garantir que você está indo na direção correta. Então, quando a gente está falando sobre observabilidade, invariavelmente nós estamos falando sobre logs, ou seja, o que são logs no final das contas, galera? Muita gente pensa, ah, log é o registro, log é isso. Log, pessoal, é passado. São eventos que aconteceram no passado que vão nos ajudar a entender e resolver problemas para o futuro, legal? Então, se eu acessei um site, eu tenho um log de acesso desse site, porque eu já acessei. Então, o log vai nos ajudar sempre e a gente tem que saber também que log é caro. A gente precisa de storage, a gente precisa de mecanismo que consiga trabalhar com a ingestão de logs de uma forma bem rápida para também, para que a gente não tenha problema de performance na nossa aplicação.

**[02:20]** Outro ponto importantíssimo quando nós estamos falando sobre observabilidade, nós precisamos ter métricas. E quando a gente fala métrica, na cabeça de desenvolvedor ela é bem danadinha. Quando a gente está falando em métricas, a gente já pensa CPU, memória, a quantidade de pods, a quantidade de containers, será que o nosso pod está escalando com HPA, será que a gente vai aguentar aquela quantidade, a gente vai conseguir escalar. Então, normalmente, quando a gente pensa em métricas, a gente pensa nesses dados. Mas, quando a gente está falando em métricas, nós também estamos falando em métricas de negócio. Quantas vendas por hora, quantos checkouts abandonados que a gente acaba deixando, por exemplo, no nosso e-commerce, quantos cartões de crédito que não passaram, quantas visitas no nosso catálogo, quantas visitas naquele produto que, para a gente, é extremamente importante a gente medir. Então, tudo isso a gente fala como métrica. E, normalmente, nós desenvolvedores a gente esquece esse lado.

**[03:34]** Então, se a gente conseguir pegar esses dados, essas métricas, eu não tenho dúvidas que o Cleveland, a parte de gerência, inclusive, das nossas aplicações, vão conseguir ter muito mais informações para tomar decisão na empresa. Então, métricas é algo extremamente importante e as métricas de negócio, muitas vezes, mais importantes ainda. Legal? E, por último, galera, e por último, para revisar aqui os nossos conceitos de observabilidade, nós temos algo que a gente chama de tracing. E o tracing é nada mais, nada menos, do que a rastreabilidade. Imagina que eu tenho cinco micro serviços e o usuário recebe um erro 500 na tela. Qual desses micro serviços, quais desses micro serviços erraram? Deu erro? Aonde que estourou o erro? Qual foi o grande problema para a gente ter aquele erro 500 ali na nossa frente? Então, é nesse momento que, através do tracing ou através da rastreabilidade, a gente tem a condição de pegar uma request e ver essa request sendo passada de micro serviço para micro serviço, até a gente saber onde está o problema. Galera, num mundo onde cada dia mais a gente trabalha de forma distribuída, não tem mais como nós não termos essas informações. Vamos imaginar que eu olhei toda aquela parte de rastreabilidade e vi que o problema deu no micro serviço 3.

**[05:19]** Agora, qual foi o problema que aconteceu no micro serviço 3 que deu erro aqui? Aí a gente vai cair para onde? Para logs. E a gente vai tentar ver os logs naquele momento. E a gente viu que o time out que ele deu ali para acessar o banco de dados foi muito alto. E daí a gente fala, nossa, será que o problema está com o banco? Então o que eu faço? Eu vou olhar as minhas métricas de banco de dados para ver se naquele momento o meu banco de dados ele estava conseguindo responder a todas as chamadas. Você consegue entender a importância desses três pilares em conjuntos para que a gente consiga entender os maiores problemas e como encontrar soluções para que esses problemas que bateram na nossa cara, estourou um erro que entra na cara do usuário, não aconteça mais? Então, se você tiver esses três elementos, eu não tenho dúvidas, que vai facilitar a sua vida. E aquele ponto importante, se você teve um erro uma vez, você vai fazer de tudo para que esse erro não se repita. Beleza? Então no próximo vídeo a gente vai seguir ainda nessa parte de contexto para que a gente possa continuar falando e automaticamente, por consequência, caindo nesse nosso assunto principal que é a parte de Open Telemetry. Então, vamos lá!

---

← [Agenda](../m01-open-telemetry/f310-m01-a03-agenda.md) · [Centralização e customização de telemetria](../m01-open-telemetry/f310-m01-a05-centralizacao-e-customizacao-de-telemetria.md) →
