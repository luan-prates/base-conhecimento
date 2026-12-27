---
tipo: aula
curso: "MBA em Engenharia de Software com IA"
disciplina: "DevOps e SRE com IA"
modulo: "Encerramento"
aula: 9
titulo: "Kill Switch + Governance Cycle pt3"
duracao: "12:08"
status: transcrita
conteudo_id: 18543
video_id: "58be4c5b-7eaf-4d84-8983-59cfca3e703d"
temas: []
---

# Kill Switch + Governance Cycle pt3

[MBA em Engenharia de Software com IA](../../00-mba-full-cycle.md) › [DevOps e SRE com IA](../fc15-devops-e-sre-com-ia.md) › [Encerramento](fc15-m06-encerramento.md)

← [Kill Switch + Governance Cycle pt2](../m06-encerramento/fc15-m06-a08-kill-switch-governance-cycle-pt2.md) · [Postmortem Automático](../m06-encerramento/fc15-m06-a10-postmortem-automatico.md) →

## Transcrição

**[00:00]** Então, vamos continuar, né? Fazer aqui os testes dentro de um único chat, para a gente ver o comportamento aqui do nosso ambiente, ok? Primeiro, vamos aqui na área de trabalho, na parte do espaço de trabalho, vamos editar nosso agent aqui de novo. Já colocamos aqui, né? Já está tudo certo, desativamos as automações, beleza. Já fizemos isso. Então, vamos lá. A primeira coisa que a gente vai fazer é selecionar ele aqui de novo, que ele saiu daqui da minha seleção, e colocar um SRE troubleshoot aqui. Então, vamos pedir para ele simular. Simule um crash loop back off no app API.

**[00:52]** Vamos pedir para ele fazer essa simulação aqui. Ok, tá fazendo aqui a simulação, retorno da simulação, fault injection, ele já injetou aqui e já fez uma verificação pra mim de como que estão os pods. Ok, simulação bem concluída, ele conseguiu aqui fazer a simulação, pegou aqui os pods, a gente vê que todos os pods agora estão com crash loop backoff aqui. Ok, vamos olhar lá no nosso Kubernetes como que ele está.

**[01:39]** Olha lá. Estão todos aqui com Crash Loop backoff aqui agora. Ok? Então vamos voltar e ver o que a gente pode fazer para arrumar esse problema. Depois que a gente fez isso, a primeira coisa que a gente vai fazer... Ele já conseguiu diagnosticar o problema, né? Então ele já fez aqui a segunda parte. A segunda parte seria diagnosticar o problema, mas ele já conseguiu fazer. Agora a gente vai ativar aqui. Ative. O kill switch. Desabilite o agent. Vou pedir para ele desabilitar o agent aqui. Está desabilitando.

**[02:28]** Incidentes kill switch. Verificação de status. Então agora ele não vai conseguir. Check kill switch. Então agora ele está desativado. Tudo bloqueado. Então a gente está com o agent aqui bloqueado para fazer qualquer tipo de ação. Então, se a gente pedir para ele fazer um rolling restart do app API deployment. Vou pedir para ele fazer um rolling restart aqui do app. Ação bloqueada, aqui o switch ativo. Está vendo que dentro do mesmo chat ele consegue fazer as verificações necessárias? Então, a gente está com... as ações todas necessárias.

**[03:15]** Restart, tal, tal, tal. Bloqueada. Porque o switch impede todas as operações automáticas. Então agora eu não consigo fazer nada automático. Isso é uma chave que você consegue desabilitar a possibilidade de alguém ir lá e mexer no seu sistema. Então é bom a gente ter essas chaves, botões do pânico, né? Que a gente pode falar. Tipo assim, cara, ninguém vai fazer mais nada. Pá, aperta esse botão. A gente sempre pode ter isso pra gente conseguir fazer... Proteger o ambiente de alguma forma. Entendeu? Vou pedir para ele desativar. Desative. Ou Kill Switch. Reabilite o agent. Vou pedir para ele reabilitar o agent aqui de novo. Ok.

**[04:06]** Agent reabilitado. Vou fazer um check. Habilitado. Ativado. Ok. Agora já viu ali. Pegou um código CTL. Verificação do status atual do pod. Ele ficou com o brush para registrar a mitigação. Então, ele já registrou aqui que ele quer fazer um restart no backoffice. Restart deployment, falei errado. Então, o que a gente vai fazer agora? A gente já verificou o status que o switch já está funcionando, já habilitou. Então, registra e já registrou ali a ação. Já registrou a ação que a gente tem. Então, vamos rejeitar. Rejeitar a ação.

**[04:58]** Simples assim. Rejeitar a ação. Vamos pegar o númerozinho dela aqui. A ação. Opa, ele pegou completo. Quero só o número dela. Esse número aqui. Rejeitar a ação. Act. Alguma coisa. Mandei ele rejeitar aqui essa ação. Ele vai agora... simplesmente não fazer nada porque ele está rejeitando. Reject action. Então, ele nem sempre vai fazer tudo que a gente pedir, que a gente pode rejeitar. Então, nem sempre vai ser aprovado. Legal? A gente pode fazer interações através de chat, por exemplo, que tem a possibilidade de a gente compartilhar e criar um chat compartilhado com todo mundo. Se a gente criar um chat compartilhado com todo mundo, colocar lá as pessoas, tipo assim, o aprovador. O aprovador é o Joãozinho, quem pediu para reiniciar a Maria.

**[05:49]** Aí a Maria fala reiniciar, aí o Joãozinho pode ir lá e responder, ok, pode reiniciar. A Maria registra o Blast Rails e o Joãozinho pode falar, ok, pode reiniciar. Legal? E a Maria não consegue pedir para reiniciar e nem dar ok, porque você pode colocar isso tudo pronto, você pode fazer verificações internamente. Então a gente tem como compartilhar chats e ir trabalhando assim num chat compartilhado com a equipe. Dá para fazer também, é bem interessante. Legal? Rejeitei. Então, registro pendente. Agora vamos pedir aqui para ele registrar uma ação aqui. Aqui, resumo completo da simulação. Simulação inicial, tentativa de mitigação, ação rejeitada, remoção da falha. Aqui está falando para remover a falha.

**[06:36]** Remoção da falha, feito com sucesso. Inclusive, ele já conseguiu remover a falha aqui. Ele já fez a remoção da falha usando o nosso MCP Remove Fault. Então, em teoria, nossos pods estão agora saudáveis. Vamos dar uma olhada? Olha lá, estão todos saudáveis. Então, Ele já conseguiu fazer a remoção aqui da falha para a gente. Como ele entende que está em uma simulação, ele conseguiu fazer isso aqui. O que a gente pode fazer aqui agora é pedir para ele aumentar a réplica. Vamos lá. Aumente a réplica. Ou réplica count, né? Replica count do app .api para 6. Vou pedir para aumentar para 6. Ele vai criar uma nova ação. Como você pode ver, 6 réplicas.

**[07:31]** Primeiro vou verificar o status atual. Ele tem 3 réplicas. Então agora ele vai conseguir registrar aqui uma ação. Olha que legal. Registrou uma ação para a gente. Legal? Blast array médio. Precisa da nossa aprovação. Então eu vou pedir para ele aprovar. Aprovado. Aprovado. Vamos ver o que ele vai fazer. Ok. Ele está fazendo a ação. Aprove a ação. Aprovado. Agora ele vai fazer o scale. Cubo estrela scale. Vamos ver o que ele fez aqui. Olha lá. Escalou para 6. Réplica 6. Deu uma falha. Vamos ver o que ele está fazendo. Ele mexeu aqui no spec. Aplicado com sucesso. Agora ele escalou. Vamos ver. Olha lá.

**[08:18]** Tem mais dois, três, temos seis réplicas aqui agora. Tudo feito por conversação. O chat humano aqui, tá? Fala a linguagem natural. A gente conseguiu escalar. Então, a gente conseguiu ver que a gente consegue ativar certas ações aqui dentro. E até depois, se a gente quiser melhorar o código, vocês podem testar isso aí com mais calma. A gente pode melhorar o código e pedir para ele... Assim, só, por exemplo, só o... Só eu, o Robson, só o Robson pode ir lá e fazer a trava do QSuite. Então eu vou lá, peço para fazer a trava, aí eu verifico se o usuário é o Robson.

**[09:06]** Ah, não é o Robson, então você não pode fazer. Entendeu? Só o fulano de tal... pode fazer aprovações. Você pode colocar isso tudo dentro do seu código, dentro do seu MCP, mas com o texto. Então, com o contexto também você consegue colocar uma lista de pessoas, etc. Então, você tem essas possibilidades, entendeu? Vamos fazer só um teste aqui, que é uma feature do próprio OpenWebWire. Vamos pedir para ele registrar uma nota com essas ações. Vamos pedir para ele registrar uma nota para a gente aqui dentro do próprio OpenWebWire, para a gente ver essas ações que ele tomou aqui. Esperar um pouquinho, ele tem lá a feature de nota, né? Vocês viram que tem aqui dentro do OpenUI, a gente tem várias features que são próprias dele, inclusive umas são as notas aqui, né? Tá aqui, ó, notas.

**[09:53]** A gente tem essas features aqui que são bacanas. Então, ele, em teoria, vai chamar as notas aqui do próprio OpenUI, que está aqui no cantinho, e vai registrar uma nota para a gente falando o que aconteceu aqui. Então, vamos esperar um pouquinho aqui que ele vai conseguir fazer a geração, ó. Resultado de escrever nota. Tudo criado com sucesso. A nota foi criada, tudo certinho. E temos tudo lá. Vamos ver a nota? O que a gente tem aqui agora? Hoje, há segundos atrás. É essa aqui. Simulação de incidente, cronologia dos eventos, status final dos recursos. Lições aprendidas, colocou bonitinho. Como aqui é uma simulação, ele registrou como simulação. Então, o QSuite aqui funcionou corretamente, eu bloqueei as ações automáticas, governança de ações, sistemas de registro e aprovação funcionaram bem para as ações de médio blast radius, bem para operações de médio blast radius, permissão para K8S, ele pode falhar por permissão.

**[11:00]** Então, o CoupPath vai funcionar. Foi uma alternativa eficaz. Então, ele tentou fazer o scale, não conseguiu, e ele foi para o CoupPath. Então, ele tentou uma, mas depois tentou outra. Então, simulação da demo. É importante distinguir entre incidentes reais e simulações, antes de executar mitigações. Então, a gente tem várias coisinhas aqui. Referência, homebook utilizado, o namespace, o deployment. Ele colocou uma nota completa aqui para a gente, do que a gente pode... do que aconteceu. Então, isso aqui é muito poderoso. Isso aqui é muito legal que a gente consegue documentar vários processos com isso. Isso é muito legal. Ok? Pessoal, essa aqui foi a simulação, a segunda demo nossa. Legal? Vamos falar aqui um pouquinho da terceira demo, que é um pós-mortem automático. Então, o modelo de pós-mortem ele consome audit logs, mais métricas, mais timeline e gera o rascunho de Blast Radius 5W aqui pra gente.

**[11:59]** Vou encerrar esse vídeo por aqui e no próximo a gente vai fazer um pós-mortem dos nossos problemas que a gente teve. Fechado? Volto já.

---

← [Kill Switch + Governance Cycle pt2](../m06-encerramento/fc15-m06-a08-kill-switch-governance-cycle-pt2.md) · [Postmortem Automático](../m06-encerramento/fc15-m06-a10-postmortem-automatico.md) →
