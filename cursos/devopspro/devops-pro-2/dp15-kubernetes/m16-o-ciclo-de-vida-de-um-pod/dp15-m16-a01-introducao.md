---
tipo: aula
curso: "DevOps Pro 2.0"
disciplina: "Kubernetes"
modulo: "O Ciclo de Vida de um Pod"
aula: 1
titulo: "Introdução"
duracao: "02:07"
status: transcrita
conteudo_id: 123
video_id: "a35d7a07-abf8-4110-8f16-27fd2697db3a"
temas: []
---

# Introdução

[DevOps Pro 2.0](../../00-devops-pro-2.md) › [Kubernetes](../dp15-kubernetes.md) › [O Ciclo de Vida de um Pod](dp15-m16-o-ciclo-de-vida-de-um-pod.md)

← [Resource Quota](../m15-gerenciamento-de-recursos-da-sua/dp15-m15-a06-resource-quota.md) · [Signal SIGTERM e Signal SIGKILL](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a02-signal-sigterm-e-signal-sigkill.md) →

## Transcrição

**[00:00]** O pod possui um ciclo de vida dentro do Kubernetes. Ele é criado, cumpre o seu papel e depois é eliminado. E no meio dessa criação e eliminação, algumas coisas acontecem e o pod passa por alguns estágios. Então precisamos entender com detalhes cada um deles para sabermos o que fazer em cada situação. No primeiro momento em que ele é aceito no cross-kubernet para ser criado, o pod entra no estágio de Pending. Esse estágio dura até o download das imagens para a criação dos containers. Depois de ele estar criado no no-kubernet e os containers começam a iniciar o processo de inicialização, o pod entra em estágio running e assim que todos os containers estão rodando com sucesso o pod entra no estágio success e como nada são flores vão rolar problemas no meio do processo o pod pode entrar em estágio de fade onde algum container falhou ou em unknown e vai ser preciso ver o que que aconteceu porque ele não sabe identificar o que aconteceu com o pod.

**[01:06]** Mas não é só o pod que é controlado pelo Kubernetes. Junto com o pod, cada container também tem seu estado. O container em estado waiting significa que ele está em processo de inicialização. Pode estar baixando alguma imagem do registro ou aplicando algumas configurações. Junto com esse estado, você consegue ver o que ele está fazendo naquele momento. Quando o container está sendo executado de boa e não tem problema nenhum, ele está em modo running, estado running. Mas quando tem algum problema, ou até mesmo porque o pod está sendo encerrado, ele entra em estado terminated. Todos esses dados você consegue visualizar com o comando kubectl describe. Durante todo esse ciclo, existem alguns eventos que o Kubernetes possui para interagir com a aplicação. Assim, eu consigo garantir um start e stop mais alinhado para evitar downtime ou perda de processamento, ou até mesmo perda de qualquer outro recurso. Bora ver esses caras agora!

---

← [Resource Quota](../m15-gerenciamento-de-recursos-da-sua/dp15-m15-a06-resource-quota.md) · [Signal SIGTERM e Signal SIGKILL](../m16-o-ciclo-de-vida-de-um-pod/dp15-m16-a02-signal-sigterm-e-signal-sigkill.md) →
