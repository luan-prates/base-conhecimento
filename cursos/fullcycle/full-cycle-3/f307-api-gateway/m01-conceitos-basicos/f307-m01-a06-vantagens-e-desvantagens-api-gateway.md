---
tipo: aula
curso: "Full Cycle 3.0"
disciplina: "API Gateway"
modulo: "Conceitos Básicos"
aula: 6
titulo: "Vantagens e desvantagens API Gateway"
duracao: "08:19"
status: transcrita
conteudo_id: 8256
video_id: "f5844274-e34a-464d-9543-7ffe57b5c6ef"
temas: []
---

# Vantagens e desvantagens API Gateway

[Full Cycle 3.0](../../00-full-cycle-3.md) › [API Gateway](../f307-api-gateway.md) › [Conceitos Básicos](f307-m01-conceitos-basicos.md)

← [Papel API Gateway](../m01-conceitos-basicos/f307-m01-a05-papel-api-gateway.md) · [Como escolher API Gateway](../m01-conceitos-basicos/f307-m01-a07-como-escolher-api-gateway.md) →

## Transcrição

**[00:00]** Bom pessoal, a gente viu um pouco sobre como o Gator, o API Gator, pode te ajudar no marketing do serviço. Então, é um passo importante para a gente saber as necessidades de utilização do API Gator, mas agora é importante também, da mesma maneira, é importante a gente entender um pouco das vantagens e algumas desvantagens na utilização de um API Gator, para você poder entender melhor se vale a pena ou não adotar esse tipo de ferramenta na sua companhia. Só relembrando como funciona majoritariamente o API Gator, o fluxo, aqui a gente tem os clientes, ou seja, qualquer tipo de cliente da sua API. Você passa por um API, aqui é importante lembrar do fluxo, de inquérito, como isso chega no seu serviço, os clientes, depois você tem ferramentas do API Gator, que você aplica algumas configurações para que funcione em segurança, log, enfim, algumas coisas que a gente vai falar também daqui a pouco, e aqui tem o seu serviço, o seu back-end.

**[01:05]** Então, só para lembrar que o API Gator vai ficar sempre centrado entre o cliente e seu back-end. Isso é muito importante porque a gente vai trabalhar em cima para entender as vantagens e desvantagens. A primeira vantagem, como a gente viu anteriormente, todo request passa por ele, antes de chegar no back-end, então você já ganha algumas padronizações de algumas features ortogonais, ou seja, aquelas features que o seu back-end não deveria muito se preocupar em fazer, como por exemplo o log em segurança. Ou seja, não importa a linguagem que é codificada no seu back-end, log em segurança, você consegue ter no seu API Gator de maneira centralizada e de maneira igual entre todos os serviços, não dependendo da linguagem.

**[01:59]** Essa é uma característica bastante importante, que leva ao segundo passo, que ajuda na governança de rede da companhia, ou seja, se toda a entrada passa pelo API Gator, é o ponto de governança que eu posso aplicar alguns padrões de segurança, padrão de log, enfim, tudo passa por ele, então ajuda muito a eu aplicar alguns padrões nele. Uma parte importante é que é um ponto único de entrada na rede, por exemplo, quando você pensa isso de maneira mais simplificada, a gente pensa em um DNS, por exemplo, minhacompanhia.apigator.com, todo mundo chega nele e ele distribui para os serviços. Isso em geral facilita muito o gerenciamento, porque você sabe que todo cliente, antes de chegar na sua rede, passa por ele, então eu posso colocar regras ali, enfim, coisas que bloqueiem ou concedam acesso àquele cliente.

**[02:57]** Então, ser um ponto único de entrada é importante porque você consegue centralizar isso e isso não vai estar distribuído entre os serviços, vai estar lá dentro do API Gator. E é uma ferramenta essencial para a adoção de uma estratégia de API, por quê? Porque é ali que você aplica governança, é ali que você aplica padrões de segurança, é ali que você coloca métricas e quando você pensa em uma estratégia de API a longo prazo, você quer ver se a API está sendo rentável, você precisa de métrica, você precisa também de seu API ter alguns padrões de segurança aplicados. Então, é bem importante que a ferramenta do API Gator possibilita tudo isso. E sem isso, você não consegue avançar uma estratégia de API.

**[03:43]** Sem governança, sem padrões de segurança, sem padrão de log, sem controle de quem pode acessar sua API, o API Gator vai trabalhar com isso. Então, é uma ferramenta essencial. Por outro lado, não só existem só vantagens, a gente vai ter alguns ônibus disso. O primeiro é que, em geral, isso adiciona a adoção de uma ferramenta de API Gator, que adiciona um pouco de complexidade na sua arquitetura.

**[04:30]** Porque é uma ferramenta que, em geral, vai ter alguma empresa que oferece aquilo como um serviço, mas você precisa entender pormenores. Você precisa entender como aplicar rate limit, por exemplo, controle de acesso. Você vai precisar entender desses elementos, dessas configurações desse API Gator. Isso vai variar de vendedor. Então, se você ficar variando muito de API Gator, você vai ter que saber muitas coisas específicas de API Gator. E por ser um elemento único de entrada, ele precisa estar muito bem configurado. Então, eu sugiro que você entenda os detalhes da ferramenta que você escolher como API Gator. Então, é bem importante esse ponto de você entender detalhes desse tipo de ferramenta.

**[05:19]** E, claro, uma ferramenta mais não vai adicionar complexidade à sua arquitetura. Outro ponto importante é que ele precisa ter um cuidado extra. Porque ponto único de entrada também significa ponto único de falha. Então, você vai ter que trabalhar muito na disponibilidade dele. Se você estiver usando o Kubernetes, isso vai ficar um pouco mais simplificado. Se você não estiver usando, você vai ter que tomar algumas precauções para que esse elemento não caia em um eventual, por exemplo, aumento de requesta da sua aplicação. É importante que ele se mantenha estável, que ele scale, que ele consiga fazer estrategicamente call down, diminuir o número de distâncias, subir o número de distâncias, variando conforme o número de requestas.

**[06:09]** E também, sempre, usar pelo menos três distâncias para você garantir a disponibilidade. A gente está falando de alta disponibilidade aqui. Pelo menos três distâncias para garantir um pouco de disponibilidade. E essa ferramenta precisa ser trabalhada no quesito disponibilidade. Uma outra ferramenta, uma outra preocupação ou precaução, é que você precisa de uma estratégia de manutenção barra atualização entre as suas ferramentas. A gente sabe que os ataques cada dia evoluem mais, então algumas vulnerabilidades são encontradas durante a avaliação desses ataques e a ferramenta, e são lançados patches para corrigir essas vulnerabilidades.

**[06:59]** E você precisa ter uma estratégia bem desenhada para que quando sai uma vulnerabilidade na sua ferramenta que você escolheu de API, você consiga fazer a atualização dela de maneira tranquila, de maneira que não seja tão dolorosa. Então, é uma ferramenta que você precisa ter esse cuidado para a manutenção e a atualização e você tem que ficar um pouco esperto e manter sempre isso atualizado, porque na maioria das vezes as vulnerabilidades são relacionadas à segurança. Então, a gente não quer que a nossa API fique fora do ar porque encontraram alguma brecha de segurança e violaram o nosso servidor. Então, esses três principais pontos de desvantagem, a complexidade, a disponibilidade e uma ferramenta que vai demandar manutenção e atualização, eu diria que são preocupantes, mas que se bem direcionadas é um pouco fácil de você trabalhar com isso.

**[07:55]** Então, como a gente falou, tudo tem vantagens e desvantagens. Um API Gateway não é diferente. E no próximo vídeo a gente vai ver um pouco como a gente pode escolher um API Gateway e de que ponto a gente deve estar pensando para a gente escolher o melhor API Gateway para a nossa arquitetura atual e trabalhar nele de uma maneira eficaz. Então, até lá pessoal.

---

← [Papel API Gateway](../m01-conceitos-basicos/f307-m01-a05-papel-api-gateway.md) · [Como escolher API Gateway](../m01-conceitos-basicos/f307-m01-a07-como-escolher-api-gateway.md) →
