---
tipo: aula
curso: "Full Cycle 4.0"
disciplina: "Api Gateway"
modulo: "Smart Routing e segurança"
aula: 3
titulo: "Deletando componentes"
duracao: "05:11"
status: transcrita
conteudo_id: 16248
video_id: "106d02c8-e0d5-4132-939d-0774b1621ccb"
temas: []
---

# Deletando componentes

[Full Cycle 4.0](../../00-full-cycle-4.md) › [Api Gateway](../f408-api-gateway.md) › [Smart Routing e segurança](f408-m04-smart-routing-e-seguranca.md)

← [Demonstração Smart Routing](../m04-smart-routing-e-seguranca/f408-m04-a02-demonstracao-smart-routing.md) · [Introdução a segurança](../m04-smart-routing-e-seguranca/f408-m04-a04-introducao-a-seguranca.md) →

## Transcrição

**[00:00]** Bom, a região de São Paulo já terminou a sua criação. Antes da gente verificar como ficou a topologia nas duas regiões, eu vou fazer mais um passo aqui, que é preparar o provisionamento do Route 53. Então, agora, o próximo passo do provisionamento é a gente recuperar o DNS do routing robin do ALB, né? Routing robin da região dos Estados Unidos, da região do Brasil, né? E aí, a gente vai definir um hostname para poder configurar o nosso a nossa rota de DNS, né? Então, vou fazer o primeiro passo aqui.

**[00:55]** Então, vamos recuperar aqui os endereços dos dois ambientes. Então, tem o S-IST1 e S-A-ist1, perfeito? E aí, para esse laboratório, você já deveria ter aqui pré-configurado uma public hosted zone para esse laboratório aqui. Então, vou pegar minha public hosted zone aqui, que já está configurada. pegar minha public hosted zone aqui que já está configurada vou deixar ela aqui uma comentada e vou pegar esse export aqui aonde eu vou colar ele aqui e vou colar copiar e colar a definição desse host ótimo próximo passo vou provisionar um segundo script que está também junto com o material que é a configuração do Route53 que é um serviço global da Amazon embora eu esteja especificando a região aqui foi mais por hábito do que por necessidade, tá?

**[02:08]** Então, vamos configurar aqui o Route 53. Ótimo, tá provisionando. Então, aqui eu vou pular para a região norte da Virgínia, mas primeiro eu vou em CloudFormation. Aqui está em South America, só para conferir. Então, vamos lá em EC2, só os componentes principais, as duas instâncias e o load balancer. as duas instâncias e o load balancer. Vou ir para a região da Norte da Virgínia, mesma coisa, load balancer, instâncias e agora eu vou lá no Route 53 porque eu acredito que já esteja já aprovisionado. Se eu vier aqui primeiramente vamos ver que as duas stacks estão criadas, R53 de Route 53, a de West também tá ok Rows and Zones e aqui tá as configurações geolocation Brasil Estados Unidos e a região default, ou seja, isso aqui é um fallback e a configuração com peso e agora a gente consegue testar as rotas, então primeiramente eu vou testar a parte com peso,

**[03:51]** o roteamento com base em peso. Maravilha, está mais ou menos igual ali. E eu vou testar o roteamento com base em geolocalização. Nesse aqui é esperado, porque ele roteia a gente sempre para São Paulo. E aqui ele sempre está mandando para SAist1, fazendo o roteamento Robin-Robin entre os dois nós. Bom, acho que era isso que eu tinha para mostrar da parte de configuração. Agora vamos lembrar aqui de destruir as duas stacks, ou melhor, as três, né?

**[04:38]** Vamos submeter o comando de deleção. Lembre-se de voltar aqui em CloudFormation e verificar se está em delete as duas no norte da Virgínia e também entrar em São Paulo e verificar se está deletando tudo certinho. Não esqueça de verificar a deleção integral para que você não tenha incorrência de custos além do necessário. Tá bom? Obrigado. Até.

---

← [Demonstração Smart Routing](../m04-smart-routing-e-seguranca/f408-m04-a02-demonstracao-smart-routing.md) · [Introdução a segurança](../m04-smart-routing-e-seguranca/f408-m04-a04-introducao-a-seguranca.md) →
