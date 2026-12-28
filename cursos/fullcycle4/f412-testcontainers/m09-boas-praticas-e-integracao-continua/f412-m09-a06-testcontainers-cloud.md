---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Testcontainers"
modulo: "Boas práticas e integração continua"
aula: 6
titulo: "Testcontainers Cloud"
duracao: "08:20"
status: transcrita
conteudo_id: 17147
video_id: "054be877-e3b3-420d-b64f-1e9a4f48c356"
temas: []
---

# Testcontainers Cloud

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Testcontainers](../f412-testcontainers.md) › [Boas práticas e integração continua](f412-m09-boas-praticas-e-integracao-continua.md)

← [Testcontainers Desktop com Dood](../m09-boas-praticas-e-integracao-continua/f412-m09-a05-testcontainers-desktop-com-dood.md) · [Integração contínua](../m09-boas-praticas-e-integracao-continua/f412-m09-a07-integracao-continua.md) →

## Transcrição

**[00:01]** Nesta aula, nós vamos trabalhar com o TestContainers Cloud, que é uma ferramenta que trabalha em conjunto com o TestContainers Desktop, mas que pode ser usada como um ambiente para rodar os seus testes como numa integração contínua. O que acontece é que muitas vezes alguns tipos de imagens ou ambientes que você está utilizando nos seus testes são muito pesados. Então os containers requerem uma configuração específica para que você tenha performance. Então, a ideia do teste containers cloud é fornecer uma máquina, um ambiente, para que você rode os containers de forma performática. Inclusive, até existe um modo turbo mode que faz essa aceleração. Esse teste containers cloud pode ser usado tanto no dia a dia, na sua máquina, enquanto você está desenvolvendo os seus testes, quanto nesse ambiente de integração contínua ou em outros ambientes.

**[01:01]** Nós teremos aqui nesse dashboard a visualização dessa máquina que está rodando e também várias métricas dos containers que estão sendo executados dentro desse ambiente. Veremos os containers, os erros, tempo de criação, tempo que esse container morreu, criando vários insights para o projeto. Como nós podemos utilizar esse testContainersCloud? Lembrando que eu estou com a minha conta... Até que não é a minha conta oficial. Ele dá aquele 50 Cloud Runtime Minutes. Vamos aqui para a parte do relógio. E aqui nós teremos a opção de Run with TestContainersCloud. Então, eu vou selecionar essa opção.

**[01:51]** E agora nós temos mais opções, como o modo Turbo Mode, que acelera mais ainda, dá mais performance. E o Run Health Check, que faz ali uma verificação se o ambiente está ok. Nós até podemos clicar nessa parte. Aí agora tá vendo que ele está verdinho aqui. Vou até dar um zoom para que você veja melhor. Então, nós estamos conectados. Ele mostra exatamente informações sobre esse ambiente que é... Na verdade, acho que não está dando pra vocês verem aqui. Eu vou tentar puxar um pouco mais. Então, aqui pra cá, nós temos informações sobre a máquina. Mais um pouco.

**[02:49]** porque a janela está um pouco pequena. Nós temos ali o workers, esse de baixo, data, agora sim, copy to clipboard, então nós podemos voltar para a tela principal e agora ao fazer a atualização ele não mostra ainda. Vamos rodar o teste. Vou pegar Um teste convencional, na verdade. Voltando pra pasta. Raiz. Vamos rodar. Teste do Postgres mesmo. Eu acho que eu não estou com o modo freeze ativo. Ah, não estou com o modo freeze. Então já... Ele vai mostrar uma mensagenzinha que agora os testes já estão rodando em cloud.

**[03:47]** Eu não consegui mudar de tela rapidamente aqui. Então, agora temos aqui o cloud envolvendo esse work, que é essa máquina que está sendo provida. Ele vai mostrar informações dos containers que estão sendo executados. Aqui nós temos a timeline para entender se está fazendo sentido ou não o tempo de criação, de destruição desse container. Mas nós conseguimos conectar com essa máquina através desse connect, com o connect terminal. Nós teremos acesso via SSH, podemos rodar aqui um docker ps, que não tem nada, ou um docker imgls, que prova que é justamente este ambiente.

**[04:38]** Ele está usando aqui o Poshpress, levantou o Hue, que tem o Hello World, que foi o health check que foi executado para ver se estava tudo ok. Inclusive, que agora tem até os outros ambientes que eu estava executando antes. Então, aqui eu tenho as sessões, o que está sendo executado, o número de containers. Todas essas informações são valiosas para que você possa otimizar até os seus testes, entender o que está acontecendo. Então, pode valer muito a pena fazer um upgrade. E aqui, obviamente, não é o merchan, mas é porque se você está numa empresa com vários desenvolvedores e começa a usar test containers, isso aqui pode mudar o jogo. E, no caso, para pagar esses... 108 dólares aqui por ano, que é o que ele está me cobrando, não é algo caro. No caso, ele está pedindo para poder colocar no Docker Pro, que acaba vindo essa parte de TestContainers, você acaba tendo uma série de benefícios além do próprio TestContainers Cloud. Então, ele é apenas um dos itens que você acaba adquirindo.

**[05:54]** Na nossa utilização, ele já diminuiu 6 minutos. À medida que você vai utilizando, ele vai reduzindo o tempo. Eu quero falar também sobre o modo TurboMode que nós não conseguimos utilizar com contas gratuitas, mas nós podemos ativá-lo. E a grande vantagem de utilizar esse TurboMode é justamente por conta de testes paralelos que você pode executar neste ambiente. Nós falamos muito sobre esse assunto. Imagine que nós possamos executar esses testes paralelos na nossa máquina ou no ambiente de CI, mas ter mais paralelismo na máquina que está rodando os containers. E é exatamente isso que o TurboMod vai fornecer. Então, eu vou voltar com o modo normal.

**[06:50]** E aqui na tela, novamente, eu vou deixar uma documentação para que você possa guardar como referência e ler mais depois que nós podemos passar algumas configurações para lidar com esse modo turbo, que é muito importante em situações mais complexas. Você pode estar rodando com tenhas como de cáfrica ou bancos de dados muito pesados Você precisa de um ambiente mais parrudo, precisa de paralelizar também a execução dos containers. Nós não vamos conseguir ficar rodando containers de forma indefinida numa máquina comum. Você precisa de recursos e performance para isso. Então esse ambiente é propício para esses contextos. As empresas tendem a adquirir o Containers Cloud e o modo turbo justamente para poder acelerar CIs que às vezes demoram 30 minutos, 1 hora.

**[07:57]** Mesmo usando, às vezes, TestContainers, a máquina que está ali acaba não suportando. Mesmo, às vezes, o TestContainers Cloud, você não tem um ganho de performance tão expressivo. Então, o modo turbo ajuda nesse sentido. Então, esse aqui é o panorama geral desta ferramenta que faz parte desse ecossistema dos TestContainers.

---

← [Testcontainers Desktop com Dood](../m09-boas-praticas-e-integracao-continua/f412-m09-a05-testcontainers-desktop-com-dood.md) · [Integração contínua](../m09-boas-praticas-e-integracao-continua/f412-m09-a07-integracao-continua.md) →
