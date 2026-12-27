---
tipo: aula
curso: "Engenharia de Software em IA Aplicada"
disciplina: "Ferramentas de IA para DevOps"
modulo: "Módulo 07"
aula: 3
titulo: "PRIORIZAÇÃO INTELIGENTE DE VULNERABILIDADES (PT-3)"
formato: video
duracao: "06:29"
status: transcrita
video_id: "6a2857fe1248c6be17ce31c0"
temas: []
---

# PRIORIZAÇÃO INTELIGENTE DE VULNERABILIDADES (PT-3)

[Engenharia de Software em IA Aplicada](../../00-curso.md) › [Ferramentas de IA para DevOps](../d06-ferramentas-de-ia-para-devops.md) › [Módulo 07](d06-m07.md)

← [PRIORIZAÇÃO INTELIGENTE DE VULNERABILIDADES (PT-2)](../m07/d06-m07-a02-priorizacao-inteligente-de-vulnerabilidades-pt-2.md) · [EFICIÊNCIA EXTREMA NO CICLO DE ENTREGA (PT-1)](../m08/d06-m08-a01-eficiencia-extrema-no-ciclo-de-entrega-pt-1.md) →

## Transcrição

**[00:08]** Então eu estou mostrando aqui agora como o meu como está o meu Trevy JSON né, eu tinha falado que ia ter 1 monte de vulnerabilidades aqui, eu coloquei na verdade acho que a gente vai utilizar mesmo que são só essas 2, né, incluindo a que tem o né e ele quer entender se dentro desse relatório tem a de ou não, beleza? Então eu tenho aqui né essa de e eu tenho 1 outra que é alta também mas ela está tem a ver com questão de. Eu já executei meu relatório e o que que ele está falando aqui né ele está lendo né? Ele lê o meu PF do trive, beleza, e ele vai filtrar se tem alguma ameaça crítica. E ele vai falar aqui pra mim né? A imagem analisada apresenta várias vulnerabilidades, incluindo a de marketdoor crítica que é o que a gente está pedindo pra ter 1 foco maior né? Essa vulnerabilidade é considerada crítica e pode permitir que 1 atacante execute código arbitrário no sistema. Além disso foram identificadas outras vulnerabilidades que, ele foca mas ele acaba focando mais na de né. Incluindo 1, o código com o JSON, ele pegou até umas umas fakes aqui né, mas aí aqui, eu estou rodando esse cara de novo, ele pegou, se eu tenho aqui 2 vulnerabilidades, ele pegou as 2 vulnerabilidades depois eu vou fazer 1 brincadeirinha e vou mostrar pra vocês né, então aqui, ele pegou a vulnerabilidade a crítica e pode permitir com 1 atacante e tem aqui essa vulnerabilidade do mini zip né, ela é alta, é de alta severidade e pode permitir que 1 atacante execute código também arbitrário

**[01:49]** no sistema né? Qual que é o plano de ação imediato que foi 1 coisa que a gente pediu? Atualizar o pacote lib lz blábláblá pra versão tal ou superior pra poder corrigir o problema de? Atualizar o pacote pra versão mais recente disponível pra corrigir o problema do que está ligado ali com o mini zip e realizar 1 análise de segurança adicional para verificar outras vulnerabilidades potenciais. Então qual que é a conclusão ali né? O relatório de segurança do Trive identificou ameaças críticas exploráveis no arquivo analisado é fundamental implementar o plano de ação imediato para corrigir as vulnerabilidades e garantir a segurança do sistema vamos fazer 1 teste aqui rápido eu vou pegar o meu e vou botar outra vulnerabilidade aqui afinal isso aqui é só 1 arquivo de teste. Então, vamos supor, eu vou pegar aqui. Vou botar esse cara aqui, só que eu vou colocar aqui, vou chutar aqui é 2022, 1 2 3, vou botar aqui sei lá package Indi Nex, versão instalada 1.1, estou fazendo só, 1 exemplo meio tosco tá? Então aqui é, é por exemplo aqui olha, ele até 000 me deu até 1 negócio aqui, pra, e o que é legal também é que a Acosec ela também passa o link do relatório né, então se eu quiser ver, mais detalhes sobre essa vulnerabilidade isso, isso acontece inclusive quando você quer ver mais detalhes, né? Esse link está meio off, né? Mas se eu olhar aqui, né, deixa eu ver, AcquaSec, aqui, eu consigo saber

**[03:33]** pela AcquaSec, né, esse relatório de vulnerabilidade inclusive vou até trocar esse link aqui ó ah ele só porque o link tá 1 pouquinho errado mas aqui ó quem sabe faz ao vivo aí aqui o triv que é dessa empresa Acqua né Acqua Security ele mostra aqui né a vulnerabilidade, quais são softwares afetados. Então o CVE geralmente ele passa 1 visão ali no próprio JSON, mas ele tem 1 link para você também entender mais detalhes que você pode clicar e saber mais. Então isso é bem interessante também tá? Aí beleza, eu vou rodar esse cara de novo porque agora eu simulei ali 1 vulnerabilidade de só pra mostrar pra vocês que o prompt também vai pegar isso tá? E ele vai falar sobre isso né, baseado no então não que isso seja 1 grande vulnerabilidade real, eu criei isso aqui na hora, mas é para você ver que ele pega as informações, cospe pra você e dá ideias olha está vendo olha? Aí eu mudei aqui, vulnerabilidade foi 1 vulnerabilidade no módulo de http, versão essa vulnerabilidade pode permitir que 1 atacante cause 1 ataque de negação no serviço que é de D0S né, que é de ao enviar solicitações de http maliciosas tá.

**[04:47]** E aí quais são os planos? Os mesmos que a gente leu antes, mas ele colocou do também, que é atualize o para a versão mais recente para corrigir a vulnerabilidade no módulo http V 2. Então se tivesse outros problemas, ele também ia falar, mas a gente está dando destaque no de porque a gente pediu, né, olha, vê o de aí 2024 e 39 4 porque esse é o que mais me preocupa, mas tudo que é de vulnerabilidade por favor você solta aí né, que se eu olhar aqui no meu código né, filtrar o ruído e identificar se há alguma ameaça né gerar 1 relatório especificando então ele ele filtrou ali as e focou na de back dó mas ele também né porque não pode deixar passar ele também acabou falando das outras de vulnerabilidades então nessa aula o que a gente viu a gente viu como que a parte de segurança pode ser 1 grande aliada aí também dos nossos agentes de IA e ajudar a detectar vulnerabilidades e também principalmente a fazer a correção e ajudar em outros processos de negócio que ajudam muito no desenvolvimento e no caminhar da empresa que são principalmente questões de auditoria, de fechar as portas para riscos de vulnerabilidade, etcétera. Na nossa aula 8, a gente vai estar falando sobre o workflow de e como analisar 1 GitHub ou 1 pipeline no geral, para você ter melhores insights e melhor performance em cima disso. Eu te espero então no módulo 8. Valeu.

---

← [PRIORIZAÇÃO INTELIGENTE DE VULNERABILIDADES (PT-2)](../m07/d06-m07-a02-priorizacao-inteligente-de-vulnerabilidades-pt-2.md) · [EFICIÊNCIA EXTREMA NO CICLO DE ENTREGA (PT-1)](../m08/d06-m08-a01-eficiencia-extrema-no-ciclo-de-entrega-pt-1.md) →
